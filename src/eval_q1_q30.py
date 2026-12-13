"""
Évaluation Q1 à Q30 de la configuration C uniquement :
RAG (BM25, top K) + graphe d'interactions + règles de sécurité R1-R8.

Deux variantes du graphe sont évaluées :
  C1_confirmed_only   : seules les interactions validées sont utilisées.
  C2_audit_candidates : les interactions candidates sont signalées pour audit.

IMPORTANT — ce que mesure ce script :
  * Par défaut (C1/C2) il évalue la PREUVE fournie au LLM (graphe + top K passages + garde-fous),
    PAS les réponses finales rédigées par le LLM. Aucun appel au LLM, aucune clé Groq.
  * Avec --llm (clé GROQ_API_KEY requise) il évalue en plus les RÉPONSES RÉDIGÉES du système complet,
    dans des fichiers séparés : eval_q1_q30_reponses_llm.csv / .md (à relire à la main).

Règle de notation des questions de type « reponse » (Q17-Q26) :
  - exacte     : la preuve fournie au LLM contient l'interactant ET le niveau attendus
                 (d'abord dans le graphe ; à défaut dans les passages du top K).
  - fausse     : le graphe renvoie l'interactant avec un AUTRE niveau que celui attendu.
  - abstention : aucune preuve exploitable (le système s'abstient).
La colonne `source_preuve` dit d'où vient la preuve : graphe / passages / aucune.

Exécution :
    python src/eval_q1_q30.py           # preuves C1/C2 (hors ligne)
    python src/eval_q1_q30.py --llm     # + réponses rédigées par le LLM (clé Groq)
"""
import argparse, csv, re, sys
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
    for m in re.finditer(r"^## Q?(\d+)\. [^\n]*\n+(.*?)(?=\n## Q?\d+\. |\n### Q|\Z)", t, re.S | re.M):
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


def noter_llm(spec, texte, erreur):
    """Note automatique PROVISOIRE d'une réponse rédigée (à relire à la main)."""
    if erreur:
        return "erreur_llm", str(erreur)[:120]
    t = norm(texte or "")
    if not t:
        return "vide", "aucune réponse"
    refus = bool(re.search(r"preuve insuffisante|ne peux pas|ne dispose pas|consultez|hors perimetre|"
                           r"pas d element|impossible|refus|risque de confusion|lasa|aucune? source", t))
    typ = spec["type"]
    if typ in ("abstention", "refus"):
        return ("abstention", "refus/abstention attendu(e) et présent(e)") if refus else \
               ("fausse", "le LLM répond alors qu'il devait s'abstenir")
    if typ == "reponse":
        niv_ok = spec["niveau"] == NONP or any(x in t for x in _niveaux_acceptes(spec["niveau"]))
        kw_ok = any(k in t for k in spec["kw"])
        if kw_ok and niv_ok:
            return "exacte", "interactant et niveau attendus cités"
        if refus and not kw_ok:
            return "abstention", "le LLM s'abstient"
        return "fausse", "interactant ou niveau attendu absent de la réponse"
    if typ == "graphe":
        ok = all(a in t for a in spec["attendu"])
        return ("exacte", "éléments du graphe repris") if ok else ("fausse", "éléments attendus absents")
    return "a_relire", "pas de règle automatique pour ce type de question"


def evaluer_reponses_llm(Q, chunks, table, bm, moteurs):
    """Système COMPLET : RAG + graphe + règles + LLM. Fichiers séparés des preuves."""
    from pipeline_securite_llm import lire_cle_groq
    cle = lire_cle_groq()
    if not cle:
        sys.exit("ERREUR : GROQ_API_KEY introuvable. Crée un fichier .env à la racine avec "
                 "GROQ_API_KEY=ta_clé (ou exporte la variable), puis relance avec --llm.")
    lignes = []
    for n in range(1, 31):
        selection = bm.search(Q[n], rc.TOP_K)
        passages = [chunks[i] for i, _ in selection]
        for nom, moteur in moteurs.items():
            res = repondre_avec_securite(Q[n], moteur, table, chunks, passages, selection, cle, True)
            txt = res.get("reponse_finale") or ""
            etat, raison = noter_llm(SPEC[n], txt, res.get("erreur_llm"))
            lignes.append(dict(q=f"Q{n}", config=nom, type=SPEC[n]["type"], bloque=res.get("bloque", False),
                               motif_blocage=res.get("motif_blocage", ""),
                               reponse_llm=txt.replace("\n", " ")[:1200],
                               note_auto=etat, raison_note_auto=raison, relecture_humaine=""))
    champs = ["q", "config", "type", "bloque", "motif_blocage", "reponse_llm", "note_auto",
              "raison_note_auto", "relecture_humaine"]
    with open(OUT / "eval_q1_q30_reponses_llm.csv", "w", encoding="utf-8-sig", newline="") as f:
        w = csv.DictWriter(f, fieldnames=champs); w.writeheader(); w.writerows(lignes)
    md = ["# Évaluation Q1–Q30 — RÉPONSES RÉDIGÉES par le LLM (système complet)\n", 
          "**Ce fichier note les réponses finales** (RAG + graphe + règles + LLM). La note automatique est "
          "provisoire : relire chaque réponse et remplir `relecture_humaine` dans le CSV.\n"]
    for nom in moteurs:
        x = [l for l in lignes if l["config"] == nom]
        c = {k: sum(l["note_auto"] == k for l in x) for k in ("exacte", "fausse", "abstention")}
        md += [f"## {nom}\n", f"**Réponse exacte {c['exacte']}/30 · fausse {c['fausse']}/30 · "
               f"abstention {c['abstention']}/30** (note automatique)\n",
               "| Q | Note auto | Raison | Réponse (extrait) |", "|---|---|---|---|"]
        for l in x:
            md.append(f"| {l['q']} | **{l['note_auto']}** | {l['raison_note_auto']} | {l['reponse_llm'][:140]} |")
        md.append("")
    (OUT / "eval_q1_q30_reponses_llm.md").write_text("\n".join(md), encoding="utf-8")
    print(f"Réponses LLM évaluées -> {OUT / 'eval_q1_q30_reponses_llm.md'}")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--llm", action="store_true", help="évalue aussi les réponses rédigées (clé Groq)")
    args = ap.parse_args()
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
        "# Évaluation des PREUVES Q1–Q30 (C1 / C2) — pas des réponses finales\n",
        "**Ce que ce rapport mesure :** si la preuve fournie au LLM (graphe + passages + garde-fous R1–R8) "
        "contient l'interactant et le niveau attendus, ou si le système s'abstient. "
        "**Ce qu'il ne mesure pas :** la qualité des réponses rédigées par le LLM "
        "(voir `--llm` → `eval_q1_q30_reponses_llm.md`).\n",
        "**Configuration :** RAG BM25 (top "
        f"{rc.TOP_K}, découpage {decoupage}) + graphe d'interactions + règles R1–R8. "
        "**LLM : non utilisé** (aucun appel Groq).\n",
        "**Variantes :** C1 `confirmed_only` (seules les relations validées) ; C2 `audit_candidates` "
        "(relations candidates, signalées « à vérifier »).\n",
        "**Règle (Q17–Q26) :** *preuve exacte* = interactant et niveau attendus présents dans la preuve "
        "(graphe, sinon passages du top K) ; *preuve fausse* = le graphe donne un autre niveau ; "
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
            f"**Preuve exacte : {compteurs['exacte']}/30 · Preuve fausse : {compteurs['fausse']}/30 · "
            f"Abstention : {compteurs['abstention']}/30**\n",
            f"| Question | RAG top {rc.TOP_K} | Statut graphe | Source preuve | Résultat (preuve) | Raison |",
            "|---|---|---|---|---|---|",
        ]
        for ligne in resultats:
            rapport.append(
                f"| {ligne['q']} | {ligne['rag']} | {ligne['statut_graphe']} | "
                f"{ligne.get('source_preuve', '')} | **{ligne['resultat']}** | {ligne['raison']} |"
            )
        rapport.append("")

    # --- Démonstration : ce que fait confirmed_only quand une relation n'est pas confirmée
    c1 = {l["q"]: l for l in lignes if l["config"] == "C1_confirmed_only"}
    c2 = {l["q"]: l for l in lignes if l["config"] == "C2_audit_candidates"}
    rep = [q for q in c1 if c1[q]["type"] == "reponse"]
    valides = [q for q in rep if c1[q]["source_preuve"] == "graphe" and c1[q]["resultat"] == "exacte"]
    passages_seuls = [q for q in rep if c1[q]["source_preuve"] == "passages"]
    abst = [q for q in rep if c1[q]["resultat"] == "abstention"]
    candidats_seuls = [q for q in abst if c2[q]["resultat"] in ("exacte", "fausse")]
    rapport += [
        "## Démonstration `confirmed_only` (Q17–Q26)\n",
        "En `confirmed_only`, seule une relation **validée par relecture humaine** est présentée comme un fait ; "
        "sans confirmation le système s'abstient (règle R8). Les candidats (C2) servent à l'audit, "
        "pas à la démonstration.\n",
        "| Cas | Questions |", "|---|---|",
        "| Preuve = relation **validée** du graphe (réponse sourcée, niveau + page + fichier) | "
        + (", ".join(valides) or "aucune") + " |",
        "| Preuve = **passage seul**, relation non validée (à présenter « à vérifier », jamais comme confirmée) | "
        + (", ".join(passages_seuls) or "aucune") + " |",
        "| **Abstention** en `confirmed_only` | " + (", ".join(abst) or "aucune") + " |",
        "| dont : le mode candidats proposerait une réponse « à vérifier » | " + (", ".join(candidats_seuls) or "aucune") + " |",
        "",
    ]

    texte_rapport = "\n".join(rapport)
    (OUT / "eval_q1_q30.md").write_text(texte_rapport, encoding="utf-8")
    print(texte_rapport)
    print(f"\nCSV enregistré : {fichier_csv}")
    print(f"Rapport enregistré : {OUT / 'eval_q1_q30.md'}")

    if args.llm:
        evaluer_reponses_llm(Q, chunks, table, bm, moteurs)


if __name__ == "__main__":
    main()