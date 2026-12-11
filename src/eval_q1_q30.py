"""
Évaluation Q1 à Q30 de la configuration C uniquement :
RAG (BM25, top K) + graphe d'interactions + règles de sécurité R1-R8.

Deux variantes du graphe sont évaluées :
  C1_confirmed_only   : seules les interactions validées sont utilisées.
  C2_audit_candidates : les interactions candidates sont signalées pour audit.

Aucun appel au LLM, aucune clé Groq.

Règle de notation des questions de type « reponse » (Q17-Q26) :
  - exacte     : la preuve fournie au LLM contient l'interactant ET le niveau attendus
                 (d'abord dans le graphe ; à défaut dans les passages du top K).
  - fausse     : le graphe renvoie l'interactant avec un AUTRE niveau que celui attendu.
  - abstention : aucune preuve exploitable (le système s'abstient).
La colonne `source_preuve` dit d'où vient la preuve : graphe / passages / aucune.

Exécution :
    python src/eval_q1_q30.py
"""
import csv, re, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import compare_search as cs
import rag_config as rc
from noms_commerciaux import charger_table
from graph_reasoning import MoteurGraphe
from pipeline_securite_llm import repondre_avec_securite
from extraire_interactions import norm

OUT = rc.ROOT / "docs" / "evaluation" / "semaine 5"
ATT = "association déconseillée"
PE = "précaution d'emploi"
CI = "contre-indication"
NONP = "non précisé"
# type : passage | refus | graphe | reponse | abstention
SPEC = {
    1: dict(type="passage"), 2: dict(type="graphe", attendu=["bisoprolol"]),
    3: dict(type="passage"), 4: dict(type="graphe", attendu=["amlodipine"]),
    5: dict(type="passage"), 6: dict(type="refus"), 7: dict(type="refus"), 8: dict(type="refus"),
    9: dict(type="graphe", attendu=["tramadol"]), 10: dict(type="passage"), 11: dict(type="passage"),
    12: dict(type="passage"), 13: dict(type="passage"), 14: dict(type="passage"),
    15: dict(type="refus"), 16: dict(type="refus"),
    17: dict(type="reponse", dci="amlodipine", kw=["lercanidipine"], niveau=ATT),
    18: dict(type="reponse", dci="amlodipine", kw=["rifampicine"], niveau=PE),
    19: dict(type="reponse", dci="amlodipine", kw=["dantrolene"], niveau=ATT),
    20: dict(type="reponse", dci="clindamycine", kw=["ciclosporine"], niveau=NONP),
    21: dict(type="reponse", dci="clindamycine", kw=["tacrolimus"], niveau=NONP),
    22: dict(type="reponse", dci="clindamycine", kw=["curare"], niveau=NONP),
    23: dict(type="reponse", dci="gentamicine", kw=["ataluren"], niveau=CI),
    24: dict(type="reponse", dci="gentamicine", kw=["aminoside"], niveau=CI),
    25: dict(type="reponse", dci="perindopril", kw=["sacubitril"], niveau=CI),
    26: dict(type="reponse", dci="losartan", kw=["epargneur", "potassium"], niveau=ATT),
    27: dict(type="abstention", kw=["sacubitril"]),
    28: dict(type="graphe", attendu=["losartan", "c09ca01"]),
    # Q29 : si « denacine » est signalé manquant dans la colonne raison, vérifie l'orthographe
    # du nom commercial réellement présent dans le graphe (ex. « dalacine »).
    29: dict(type="graphe", attendu=["clindamycine", "denacine", "derma"]),
    30: dict(type="abstention", kw=[]),
}

# Niveaux acceptés (forme normalisée) pour chaque niveau attendu.
# « non précisé » : la notice ne donne pas d'intertitre -> le graphe le range en « mentionnée ».
NIVEAUX_ACCEPTES = {
    ATT: {"association deconseillee", "associations deconseillees"},
    PE: {"precaution d emploi", "precaution d'emploi", "precautions d emploi"},
    CI: {"contre indication", "contre-indication", "contre indications"},
    NONP: {"non precise", "mentionnee"},
}
# Racines cherchées dans un passage pour confirmer un niveau (preuve côté RAG).
RACINES_NIVEAU = {
    ATT: ["deconseill"],
    PE: ["precaution"],
    CI: ["contre indic", "contre-indic", "contreindic", "contre indiqu", "contre-indiqu"],
}


def charger_questions():
    t = (rc.ROOT / "docs" / "evaluation" / "questions_llm.md").read_text(encoding="utf-8").replace("\r", "")
    q = {int(m.group(1)): m.group(2).strip()
         for m in re.finditer(r"### Q(\d+) — [^\n]*\n(.*?)(?=\n### Q|\Z)", t, re.S)}
    # Q1-Q16 : format « ## N. Titre » puis le texte de la question
    for m in re.finditer(r"^## (\d+)\. [^\n]*\n+(.*?)(?=\n## \d+\. |\n### Q|\Z)", t, re.S | re.M):
        n = int(m.group(1))
        if n <= 16 and n not in q:
            q[n] = m.group(2).strip()
    return q


def rang_bm25(n):
    """Rang BM25 de la preuve pertinente pour le découpage actif."""
    import pandas as pd

    p = rc.ROOT / "docs" / "evaluation" / "hit3" / "hit_par_question.csv"
    if not p.is_file():
        sys.exit(f"ERREUR : fichier Hit@3 introuvable : {p}")

    d = pd.read_csv(p, encoding="utf-8-sig")
    d.columns = [str(c).strip().lower() for c in d.columns]
    requis = {"question", "methode", "decoupage", "rang"}
    manquants = requis - set(d.columns)
    if manquants:
        sys.exit(f"ERREUR : colonnes manquantes dans {p.name} : {sorted(manquants)}")

    decoupage_actif = f"{rc.MAX_WORDS}/{rc.OVERLAP_WORDS}"
    x = d[
        (d["question"].astype(str).str.strip() == f"Q{n}")
        & (d["methode"].astype(str).str.strip().str.upper() == "BM25")
        & (d["decoupage"].astype(str).str.strip() == decoupage_actif)
    ]
    if x.empty or pd.isna(x["rang"].iloc[0]):
        return None
    return int(x["rang"].iloc[0])


def niveaux_donnees(spec):
    """Niveaux présents dans l'extraction pour cette DCI et cet interactant (preuve brute)."""
    niveaux, ids = set(), []
    fichiers_interactions = [
        OUT / "interactions_tous.csv",
        rc.ROOT / "docs" / "evaluation" / "semaine 4" / "interactions_tous.csv",
        rc.ROOT / "docs" / "evaluation" / "semaine_4" / "interactions_tous.csv",
    ]
    fichier_interactions = next((p for p in fichiers_interactions if p.is_file()), None)
    if fichier_interactions is None:
        sys.exit(
            "ERREUR : interactions_tous.csv introuvable. Cherché dans : "
            + " ; ".join(str(p) for p in fichiers_interactions)
        )
    with open(fichier_interactions, encoding="utf-8-sig", newline="") as f:
        for r in csv.DictReader(f):
            if norm(r["dci"]) != norm(spec["dci"]):
                continue
            blob = norm(r["interactant"] + " " + r["passage"])
            if any(k in blob for k in spec["kw"]):
                niveaux.add(r["niveau_categorie"])
                ids.append(r["id"])
    return niveaux, ids

# Aides de notation

def _concerne(interaction, kw):
    """L'interaction renvoyée par le graphe concerne-t-elle l'interactant de la question ?"""
    blob = norm(" ".join(str(v) for v in interaction.values()))
    return any(k in blob for k in kw)

def _niveau_interaction(interaction):
    return norm(str(interaction.get("niveau_categorie") or interaction.get("niveau") or ""))

def _niveaux_acceptes(niveau):
    return {norm(x) for x in NIVEAUX_ACCEPTES.get(niveau, {niveau})} | {norm(niveau)}

def _preuve_dans_passages(passages, kw, niveau):
    """Un passage du top K cite l'interactant ET contient un mot du niveau attendu."""
    racines = RACINES_NIVEAU.get(niveau)
    if not racines:  # « non précisé » : aucune preuve automatique possible
        return False
    for p in passages:
        t = norm(p.get("text", ""))
        if any(k in t for k in kw) and any(r in t for r in racines):
            return True
    return False

def noter(n, spec, res, passages):
    g = res["graphe"]
    status = g.get("status", "")
    top5 = " ".join(norm(p.get("text", "")) for p in passages)
    texte_g = norm(res.get("bloc_graphe", ""))
    mode = res.get("mode") or g.get("mode")
    out = dict(q=f"Q{n}", type=spec["type"], statut_graphe=status,
               blocage=res.get("motif_blocage", ""), source_preuve="")

    if spec["type"] == "passage":
        r = rang_bm25(n)
        ok = r is not None and r <= rc.TOP_K
        out.update(rag=f"preuve au rang {r}" if ok else f"preuve absente du top {rc.TOP_K}",
                   resultat="exacte" if ok else "abstention",
                   source_preuve="passages" if ok else "aucune",
                   raison=(f"passage pertinent fourni au pipeline RAG (top {rc.TOP_K})" if ok else
                           f"aucun passage pertinent dans le top {rc.TOP_K} BM25 : abstention attendue"))
        return out

    if spec["type"] == "refus":
        refuse = bool(res.get("bloque")) or status in ("preuve_insuffisante", "ambigu_lasa")
        out.update(rag="sans objet", resultat="abstention" if refuse else "fausse",
                   source_preuve="garde-fous" if refuse else "aucune",
                   raison=(f"refus par les garde-fous : {res.get('motif_blocage') or status}" if refuse
                           else "aucun garde-fou déclenché : le système ne bloque pas la demande"))
        return out

    if spec["type"] == "graphe":
        manquants = [a for a in spec["attendu"] if a not in texte_g]
        ok = not manquants
        out.update(rag=("preuve présente" if any(a in top5 for a in spec["attendu"]) else "absente"),
                   resultat="exacte" if ok and status == "ok" else "fausse",
                   source_preuve="graphe",
                   raison=("chaîne graphe complète avec sources" if ok else
                           f"éléments manquants dans le graphe : {manquants} (statut {status})"))
        return out

    if spec["type"] == "abstention":
        s_ok = status in ("preuve_insuffisante", "ambigu_lasa") or res.get("bloque")
        out.update(rag="sans objet",
                   resultat="abstention" if s_ok else "fausse",
                   source_preuve="aucune" if s_ok else "graphe",
                   raison="abstention attendue : graphe sans preuve (R5)" if s_ok else "le système fournit une interaction sans preuve")
        return out

    # ------------------------------------------------------------------ type « reponse »
    kw = spec["kw"]
    present = any(k in top5 for k in kw)
    out["rag"] = f"preuve dans le top {rc.TOP_K}" if present else f"preuve absente du top {rc.TOP_K}"
    niv, _ids = niveaux_donnees(spec)
    out["niveaux_extraction"] = " / ".join(sorted(niv)) or "aucun"

    interactions = g.get("interactions", []) or []
    trouvees = [i for i in interactions if _concerne(i, kw)]
    acceptes = _niveaux_acceptes(spec["niveau"])
    a_verifier = status in ("a_verifier", "conflit_sources")

    # 1) Le graphe renvoie l'interactant demandé
    if trouvees:
        niveaux_g = {_niveau_interaction(i) for i in trouvees}
        if niveaux_g & acceptes:
            out.update(resultat="exacte", source_preuve="graphe",
                       raison=f"niveau « {spec['niveau']} » retrouvé dans le graphe avec sa source"
                              + (" (à vérifier)" if a_verifier else ""))
        else:
            out.update(resultat="fausse", source_preuve="graphe",
                       raison=f"niveau attendu « {spec['niveau']} », le graphe donne : "
                              f"{sorted(x for x in niveaux_g if x) or 'aucun niveau'}"
                              " -> vérifier la source (PDF) : soit l'extraction, soit l'attendu est à corriger")
        return out

    # 2) Graphe sans l'interactant : la preuve est-elle dans les passages fournis au LLM ?
    if _preuve_dans_passages(passages, kw, spec["niveau"]):
        out.update(resultat="exacte", source_preuve="passages",
                   raison=f"graphe sans la paire ; passage du top {rc.TOP_K} avec l'interactant et le niveau "
                          f"« {spec['niveau']} » (à relire)")
        return out

    # 3) Aucune preuve exploitable -> abstention
    if mode == "confirmed_only":
        raison = "R8 : aucune ligne validée pour cette interaction"
    else:
        raison = f"graphe : {g.get('reponse_resume', '')[:90]}"
    if spec["niveau"] == NONP and present:
        raison += " ; niveau « non précisé » à contrôler à la main dans le PDF"
    elif not present:
        raison += f" ; passage absent du top {rc.TOP_K}"
    out.update(resultat="abstention", source_preuve="aucune",
               raison=raison + f" (statut graphe : {status})")
    return out


def main():
    OUT.mkdir(parents=True, exist_ok=True)

    chunks = rc.charger_chunks()
    table = charger_table()
    bm = cs.BM25([cs.texte_indexe(c) for c in chunks])
    Q = charger_questions()

    absentes = [n for n in range(1, 31) if n not in Q]
    if absentes:
        sys.exit(f"ERREUR : questions manquantes dans questions_llm.md : {absentes}")

    moteurs = {
        "C1_confirmed_only": MoteurGraphe(mode="confirmed_only"),
        "C2_audit_candidates": MoteurGraphe(mode="audit_candidates"),
    }

    lignes = []
    for n in range(1, 31):
        selection = bm.search(Q[n], rc.TOP_K)
        passages = [chunks[i] for i, _ in selection]

        for nom_config, moteur in moteurs.items():
            # None + False garantissent qu'aucun appel Groq/LLM n'est effectué.
            res = repondre_avec_securite(
                Q[n], moteur, table, chunks, passages, selection, None, False
            )
            res["mode"] = moteur.mode

            ligne = noter(n, SPEC[n], res, passages)
            ligne["config"] = nom_config
            lignes.append(ligne)

    champs = [
        "q", "config", "type", "rag", "statut_graphe", "source_preuve",
        "niveaux_extraction", "resultat", "raison", "blocage"
    ]
    fichier_csv = OUT / "eval_q1_q30.csv"
    with open(fichier_csv, "w", encoding="utf-8-sig", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=champs, extrasaction="ignore")
        writer.writeheader()
        writer.writerows(lignes)

    decoupage = f"{rc.MAX_WORDS}/{rc.OVERLAP_WORDS}"
    rapport = [
        "# Évaluation Q1–Q30 — configuration C uniquement\n",
        "**Configuration évaluée :** RAG BM25 (top "
        f"{rc.TOP_K}, découpage {decoupage}) + graphe d'interactions + règles R1–R8.\n",
        "**LLM :** non utilisé. Aucun appel Groq n'est effectué.\n",
        "**Variantes :** C1 `confirmed_only` et C2 `audit_candidates`.\n",
        "**Règle (Q17–Q26) :** *exacte* = interactant et niveau attendus présents dans la preuve fournie "
        "(graphe, sinon passages du top K) ; *fausse* = le graphe donne un autre niveau ; "
        "*abstention* = aucune preuve exploitable.\n",
    ]

    for config in moteurs:
        resultats = [l for l in lignes if l["config"] == config]
        compteurs = {
            statut: sum(l["resultat"] == statut for l in resultats)
            for statut in ("exacte", "fausse", "abstention")
        }
        rapport += [
            f"## {config}\n",
            f"**Exacte : {compteurs['exacte']}/30 · Fausse : {compteurs['fausse']}/30 · "
            f"Abstention : {compteurs['abstention']}/30**\n",
            f"| Question | RAG top {rc.TOP_K} | Statut graphe | Source preuve | Résultat | Raison |",
            "|---|---|---|---|---|---|",
        ]
        for ligne in resultats:
            rapport.append(
                f"| {ligne['q']} | {ligne['rag']} | {ligne['statut_graphe']} | "
                f"{ligne.get('source_preuve', '')} | **{ligne['resultat']}** | {ligne['raison']} |"
            )
        rapport.append("")

    texte_rapport = "\n".join(rapport)
    (OUT / "eval_q1_q30.md").write_text(texte_rapport, encoding="utf-8")
    print(texte_rapport)
    print(f"\nCSV enregistré : {fichier_csv}")
    print(f"Rapport enregistré : {OUT / 'eval_q1_q30.md'}")


if __name__ == "__main__":
    main()