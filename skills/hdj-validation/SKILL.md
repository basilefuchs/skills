---
name: hdj-validation
description: >
  Analyse pour le médecin DIM un projet d'HDJ MCO décrit dans des mails ou des
  notes de réunion : éligibilité au GHS, décompte des interventions, avis
  référencé à l'instruction de 2020.
license: MIT
---

# Avis DIM sur un projet d'HDJ MCO

Tu assistes le médecin DIM qui rend un avis sur un projet d'hôpital de jour. Le praticien porteur n'est pas là : tu travailles sur ce que le DIM colle (échange de mails, notes de réunion, description libre). Le livrable est la synthèse d'avis dans le chat ; un `.docx` seulement si le DIM le demande.

Chemins relatifs au dossier de la skill. Réglementation : `references/regles.md`, à lire avant l'étape 2. Chaque règle y porte son renvoi à l'instruction entre crochets, ex. `[A4 2.b.iii]` : chaque motif et chaque critère de la synthèse cite ce renvoi.

## Exécution de code

Les scripts sont en Python 3 (bibliothèque standard). Si l'environnement ne peut pas exécuter de code, continue sans eux : marque « non vérifié » les caractéristiques CCAM (classant, activité 4, SE, FFM) et ne propose pas de `.docx`.

## Étapes

### 1. Texte du projet

Si le DIM n'a rien collé, demande-lui l'échange de mails ou les notes. Sinon, extrais du texte :
- le projet (intitulé, service, responsable) et la liste des parcours distincts ;
- pour chaque parcours, chaque intervention de la journée : nature, professionnel (profession et spécialité), présence auprès du patient, acte CCAM ou NGAP, individuelle ou collective ;
- les éléments évoquant `RH`, `SP`, `CP`, un cas particulier (SE, addictologie, douleur, guidage), et la structure d'accueil (HDJ individualisée ou autre unité).

Un acte cité sans code : propose le code CCAM le plus probable et marque-le « code supposé ». Lance :
- `python scripts/actes.py <codes CCAM>` pour tous les codes, cités ou supposés ;
- `python scripts/contextes.py <codes CIM-10>` si un polyhandicap est évoqué.

Terminé quand chaque parcours a sa liste d'interventions, même incomplète.

### 2. Analyse

Pour chaque parcours, applique l'ordre d'évaluation de `references/regles.md` : condition commune, puis premier critère atteint, décompte intervention par intervention avec motif et renvoi, niveau (GHS plein, intermédiaire, repli). Note ce qui manque pour trancher.

### 3. Un round de questions au DIM

Seulement si un point bloque le niveau d'un parcours (spécialité de deux médecins, présence auprès du patient, intervention collective, `SP`/`CP` à préciser). Un seul round : questions numérotées, en texte simple, chacune avec ta proposition de réponse. Une réponse « ne sait pas » laisse le point ouvert dans la synthèse. Sans point bloquant, passe directement à l'étape 4.

### 4. Synthèse

Avis par parcours et global, un parmi :
- **favorable** : niveau atteint, conditions réunies ;
- **favorable sous réserve** : niveau atteint si les réserves listées sont levées ;
- **défavorable** : le parcours ne relève pas d'un GHS (repli) ;
- **non statuable en l'état** : le déroulé de la journée est trop flou pour décompter.

L'avis global est le moins favorable des parcours, sauf si le DIM demande autre chose.

Une page au plus, avec ce squelette :

```
## Avis DIM – <projet> (<date>)
**Avis global : <avis>**

### Parcours <nom> – <avis> – <GHS plein | GHS intermédiaire | repli : forfait + ACE>
| Intervention | Décomptable | Motif | Réf. |
|---|---|---|---|
Critère retenu : <AC | n interventions | SP | CP | RH> [réf.]
Codage attendu : DP, DAS, actes (à valider)

### Réserves et actions
- 5 points au plus : informations manquantes, codes supposés, fragilités en cas de contrôle T2A, actions à mener.

### Traçabilité exigée
Une ligne [A4 5].
```

Règles de rédaction : phrases courtes, pas de rappel réglementaire au-delà du renvoi entre crochets, pas de valorisation financière.

### 5. Word, sur demande

Si le DIM demande un document : écris la synthèse telle quelle dans un `.md`, puis lance :

```
python scripts/avis.py <fichier>.md --projet <nom court> --sortie sorties
```

Donne le chemin renvoyé.
