"""
Hit@1 / Hit@3 / Hit@5 PAR QUESTION et par découpage, à partir des fichiers
docs/evaluation/hit3/hit3_par_passage/<découpage>/<méthode>.csv écrits par evalue_hit3.py
(Top 10 de chaque méthode). Aucun modèle n'est nécessaire.

Sorties : docs/evaluation/hit3/hit_par_question.csv et .md

Lecture : le nombre est le RANG du premier passage de référence dans le Top 10 ;
« — » = non retrouvé dans le Top 10 ; « N/A » = question attendue en refus.
Hit@k = rang <= k.
"""
import csv
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parent.parent
BASE = ROOT / "docs" / "evaluation" / "hit3"
DECOUPAGES = [("120_20", "120/20"), ("240_40", "240/40"), ("500_75", "500/75")]
METHODES = [("BM25", "BM25"), ("Semantique", "Sémantique"), ("Hybride", "Hybride")]


def numero(question):
    return int(str(question).lstrip("Qq"))


def main():
    lignes = []
    for dossier, nom_d in DECOUPAGES:
        for fichier, nom_m in METHODES:
            d = pd.read_csv(BASE / "hit3_par_passage" / dossier / f"{fichier}.csv", encoding="utf-8-sig")
            q = d.drop_duplicates("question")[["question", "attendu", "rang_premier_pertinent"]]
            for _, r in q.iterrows():
                rang = pd.to_numeric(r.rang_premier_pertinent, errors="coerce")
                lignes.append({
                    "question": r.question, "attendu": r.attendu, "decoupage": nom_d,
                    "methode": nom_m, "rang": "" if pd.isna(rang) else int(rang),
                })

    t = pd.DataFrame(lignes)
    t.to_csv(BASE / "hit_par_question.csv", index=False, encoding="utf-8-sig")

    questions = sorted(t.question.unique(), key=numero)
    avec_reponse = [q for q in questions if (t[(t.question == q)].attendu == "reponse").all()]
    out = ["# Hit@k par question et par découpage\n",
           "Le nombre est le rang du premier passage de référence dans le Top 10 "
           "(« — » = non retrouvé ; « N/A » = question attendue en refus). "
           "Hit@3 = rang ≤ 3 ; Hit@5 = rang ≤ 5.\n"]

    for _, nom_d in DECOUPAGES:
        out += [f"## Découpage {nom_d}\n", "| Question | BM25 | Sémantique | Hybride |", "|---|---:|---:|---:|"]
        for q in questions:
            cellules = []
            for _, nom_m in METHODES:
                x = t[(t.question == q) & (t.decoupage == nom_d) & (t.methode == nom_m)].iloc[0]
                if x.attendu != "reponse":
                    cellules.append("N/A")
                else:
                    cellules.append("—" if x.rang == "" else str(x.rang))
            out.append(f"| {q} | " + " | ".join(cellules) + " |")
        out.append("")

    out += ["## Totaux sur les questions avec réponse\n",
            "| Découpage | Méthode | Hit@1 | Hit@3 | Hit@5 | Hit@10 |", "|---|---|---:|---:|---:|---:|"]
    n = len(avec_reponse)
    for _, nom_d in DECOUPAGES:
        for _, nom_m in METHODES:
            x = t[(t.decoupage == nom_d) & (t.methode == nom_m) & (t.question.isin(avec_reponse))]
            r = pd.to_numeric(x.rang, errors="coerce")
            out.append(f"| {nom_d} | {nom_m} | {(r<=1).sum()}/{n} | {(r<=3).sum()}/{n} | "
                       f"{(r<=5).sum()}/{n} | {(r<=10).sum()}/{n} |")

    out += ["", "## Questions retrouvées seulement au rang 4 ou 5\n",
            "Ces cas sont perdus par un Top 3 et retrouvés par un Top 5.\n"]
    x = t[(t.question.isin(avec_reponse))]
    r = pd.to_numeric(x.rang, errors="coerce")
    for _, ligne in x[(r >= 4) & (r <= 5)].sort_values(["decoupage", "methode"]).iterrows():
        out.append(f"- {ligne.question} : {ligne.decoupage}, {ligne.methode}, rang {ligne.rang}")

    (BASE / "hit_par_question.md").write_text("\n".join(out) + "\n", encoding="utf-8")
    print(f"→ {BASE / 'hit_par_question.md'}")


if __name__ == "__main__":
    main()
