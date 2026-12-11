# hdj-validation

Skill qui prépare l'avis du médecin DIM sur un projet d'hôpital de jour (HDJ) MCO décrit dans un échange de mails ou des notes de réunion : éligibilité au GHS selon la gradation des prises en charge sans nuitée (instruction DGOS/R1/DSS/1A/2020/52 du 10 septembre 2020), décompte des interventions par parcours, puis une synthèse d'une page dont chaque motif renvoie à l'instruction.

## Contenu

- `SKILL.md` : la démarche, du texte collé à la synthèse.
- `references/regles.md` : règles de gradation, avec le renvoi à l'instruction pour chacune.
- `scripts/actes.py` : caractéristiques CCAM d'une venue (classant, activité 4, FFM, SE), décompte CCAM, et recherche d'un acte par son libellé (`--chercher`).
- `scripts/contextes.py` : codes CIM-10 du polyhandicap lourd.
- `scripts/avis.py` : convertit la synthèse Markdown en `sorties/Avis_HJ_<projet>.docx`.
- `assets/` : référentiel CCAM (`ccam/`, un fichier par deux premières lettres du code, et `ccam/index.md` qui dit quel fichier ouvrir pour un organe) et liste polyhandicap (`contextes.csv`).

`references/regles.md`, `scripts/actes.py`, `scripts/contextes.py`, `assets/ccam/` et `assets/contextes.csv` sont des copies de la skill [`hdj-cadrage`](https://github.com/basilefuchs/skills/tree/main/skills/hdj-cadrage), qui en est la source.

## Prérequis

Python 3, bibliothèque standard seule. Sur claude.ai, activer l'exécution de code ; sans elle, la skill lit les caractéristiques CCAM dans `assets/ccam/` et ne produit pas de `.docx`.

## Usage

- Copiée comme skill dans Claude Code : `/hdj-validation`, puis coller les mails ou les notes.
- Sur claude.ai : coller les mails ou les notes en demandant un avis DIM sur le projet d'HDJ ; la skill se déclenche sur sa description.
- Le `.docx` n'est produit que sur demande.

Installation : voir le [README du dépôt](https://github.com/basilefuchs/skills).

L'avis est une aide : la décision reste au médecin DIM.

## Référentiel

Socle figé à l'instruction du 10 septembre 2020, annexes 1, 2 et 4, complété des consignes locales de dénombrement du DIM (fiche de synthèse de juin 2023), signalées `[DIM]` dans `references/regles.md`. À chaque nouvelle instruction ou version de la CCAM : mettre à jour la source dans `hdj-cadrage`, puis recopier ici.
