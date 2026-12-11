"""Caractéristiques CCAM utiles à la gradation, et décompte CCAM d'une venue.

Usage: python3 scripts/actes.py CODE [CODE ...]
       python3 scripts/actes.py --chercher MOT [MOT ...]

--chercher renvoie les actes dont le libellé contient tous les mots, accents
et casse ignorés, avec les mêmes caractéristiques.
"""
import csv, json, sys, unicodedata
from pathlib import Path

# Un fichier par deux premières lettres du code : PAQK007 dans PA.csv.
REFERENTIEL = Path(__file__).resolve().parent.parent / "assets" / "ccam"
NON_DECOMPTABLES = {"DEQP003"}  # ECG 12 dérivations
# Techniques au service du geste final : comptent avec lui, pas seules.
AU_SERVICE_DU_GESTE = ("Guidage", "Imagerie pour acte de radiologie interventionnelle", "Supplément")


def decomptable(a):
    return a["code"] not in NON_DECOMPTABLES and not a["libelle"].startswith(AU_SERVICE_DU_GESTE)


def charger():
    ref = {}
    for chemin in sorted(REFERENTIEL.glob("*.csv")):
        with open(chemin, encoding="utf8") as f:
            ref.update((r["code"], r) for r in csv.DictReader(f))
    return ref


def fiche(r):
    return {
        "code": r["code"],
        "libelle": r["libelle"],
        "sous_paragraphe": r["sous_paragraphe"],
        "technique": r["technique"],
        "classant": r["classant"] == "1",
        "activite_4": r["activite_4"] == "1",
        "ffm": [x for x in r["ffm"].split("|") if x],
        "se": [x for x in r["se"].split("|") if x],
    }


def analyser(codes):
    ref = charger()
    actes = [fiche(ref[c]) for c in codes if c in ref]
    groupes = {}
    for a in actes:
        if decomptable(a):
            groupes.setdefault((a["sous_paragraphe"], a["technique"]), []).append(a["code"])
    return {
        "actes": actes,
        "inconnus": [c for c in codes if c not in ref],
        "acte_classant": any(a["classant"] for a in actes),
        "decompte_ccam": len(groupes),
        "groupes_meme_technique": [g for g in groupes.values() if len(g) > 1],
        "exclus_du_decompte": [a["code"] for a in actes if not decomptable(a)],
    }


def sans_accents(texte):
    texte = texte.lower().replace("œ", "oe")  # le référentiel écrit « coeur »
    return unicodedata.normalize("NFKD", texte).encode("ascii", "ignore").decode()


def chercher(mots, limite=30):
    mots = [sans_accents(m) for m in mots]
    trouves = [fiche(r) for r in charger().values() if all(m in sans_accents(r["libelle"]) for m in mots)]
    return {"total": len(trouves), "actes": trouves[:limite]}


if __name__ == "__main__":
    if len(sys.argv) < 2 or sys.argv[1:] == ["--chercher"]:
        sys.exit(__doc__)
    if sys.argv[1] == "--chercher":
        resultat = chercher(sys.argv[2:])
    else:
        resultat = analyser([c.strip().upper() for c in sys.argv[1:]])
    print(json.dumps(resultat, ensure_ascii=False, indent=1))
