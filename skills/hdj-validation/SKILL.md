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

Les chemins `references/`, `scripts/` et `assets/` sont relatifs au dossier de la skill. Réglementation : `references/regles.md`, à lire avant l'étape 2. Chaque règle y porte son renvoi entre crochets, à l'instruction (ex. `[A4 2.b.iii]`) ou aux consignes locales du DIM (`[DIM]`) : chaque motif et chaque critère de la synthèse cite ce renvoi.

## Référentiel CCAM

Le libellé, classant, activité 4, SE et FFM d'un acte se lisent dans `assets/ccam/`, un fichier par deux premières lettres du code (`PAQK007` dans `assets/ccam/PA.csv`), jamais de mémoire.

- Avec exécution de code : `scripts/actes.py` (Python 3, bibliothèque standard) lit le référentiel et donne aussi le décompte CCAM.
- Sans exécution de code : lis d'abord `assets/ccam/index.md`, qui dit quel fichier ouvrir pour un code ou pour un acte décrit en clair. Recopie la ligne de l'acte ; applique toi-même le décompte de `references/regles.md`. Pas de `.docx`.

## Étapes

### 1. Texte du projet

Si le DIM n'a rien collé, demande-lui l'échange de mails ou les notes. Sinon, extrais du texte :
- le projet (intitulé, service, responsable) et la liste des parcours distincts ;
- pour chaque parcours, chaque intervention de la journée : nature, professionnel (profession et spécialité), présence auprès du patient, acte CCAM ou NGAP, individuelle ou collective, consultation d'ETP ou de pratique avancée (IPA), présente à toutes les venues ou à certaines ;
- les éléments évoquant un GHS sans condition (séance CMD 28, soins palliatifs), `RH`, `SP`, `CP`, un cas particulier (SE, addictologie, douleur, guidage), et la structure d'accueil (HDJ individualisée ou autre unité).

Actes CCAM, dans cet ordre :
1. Un acte technique décrit sans code (imagerie, endoscopie, EFR, ECG, ponction…) : trouve son code dans le référentiel, source `proposé`. Avec exécution de code : `python3 scripts/actes.py --chercher <mots du libellé>`. Sans : `assets/ccam/index.md` donne le fichier à ouvrir selon l'organe ou la région de l'acte. Ne propose pas d'acte que le texte ne décrit pas : s'il semble manquer, pose la question à l'étape 3.
2. Vérifie chaque code du parcours, fourni ou proposé : `python3 scripts/actes.py <codes>`, ou sa ligne dans `assets/ccam/`. Un code absent du référentiel ou dont le libellé ne correspond pas à l'acte décrit : remplace-le ou écarte-le, et signale-le dans les réserves.
3. Si un autre code plausible a un statut différent (classant, SE, activité 4) qui change le niveau, cite-le dans les réserves.

Si un polyhandicap est évoqué : `python3 scripts/contextes.py <codes CIM-10>`, ou sans exécution de code `assets/contextes.csv`.

Un médicament présenté comme relevant de la réserve hospitalière : aucun script ne le vérifie. Marque-le « RH à vérifier » et mets-le dans les réserves.

Terminé quand chaque parcours a sa liste d'interventions, même incomplète, et que chaque code fourni ou proposé a sa ligne lue dans le référentiel.

### 2. Analyse

Pour chaque parcours, applique l'ordre d'évaluation de `references/regles.md` : condition commune, puis premier critère atteint, décompte des interventions directes et des actes CCAM, chacun une seule fois, avec motif et renvoi, niveau. Les critères s'apprécient par journée : si le décompte varie selon la venue, donne le niveau de la venue la plus légère et celui de la plus complète, et fonde l'avis sur la plus légère. Note ce qui manque pour trancher.

### 3. Un round de questions au DIM

Seulement si un point bloque le niveau d'un parcours, par exemple : spécialités de deux médecins, présence auprès du patient, intervention collective, ETP ou IPA, structure d'accueil, code proposé ambigu, acte qui semble manquer, `SP`/`CP` à préciser. Un seul round : questions numérotées, en texte simple, chacune avec ta proposition de réponse. Une réponse « ne sait pas » laisse le point ouvert dans la synthèse. Sans point bloquant, passe directement à l'étape 4.

### 4. Synthèse

Avis par parcours et global, un parmi :
- **favorable** : niveau atteint, conditions réunies ;
- **favorable sous réserve** : niveau atteint si les réserves listées sont levées ;
- **défavorable** : le parcours ne relève pas d'un GHS (repli) ;
- **non statuable en l'état** : le déroulé de la journée est trop flou pour décompter, ou le cas sort du décompte standard (addictologie `[A4 3]`).

L'avis global est le moins favorable des parcours, sauf si le DIM demande autre chose.

Une page au plus, avec ce squelette :

```
## Avis DIM – <projet> (<date>)
**Avis global : <avis>**

### Parcours <nom> – <avis> – <GHS sans condition | GHS plein | GHS intermédiaire | repli : forfait + ACE>
| Intervention | Venues | Décomptable | Motif | Réf. |
|---|---|---|---|---|

| Code | Libellé | Source | Classant | SE | Activité 4 | Décomptable |
|---|---|---|---|---|---|---|

- Total : <n> interventions + <m> actes décomptables = <N>
- Critère retenu : <sans condition | AC | AG/ALR | N interventions | SP | CP | RH | SE avec AG/ALR, autres interventions ou contexte> [réf.]
- Codage attendu : DP et DAS proposés hors instruction, à valider DIM

### Réserves et actions
- 5 points au plus : informations manquantes, codes proposés à confirmer, RH à vérifier, fragilités en cas de contrôle T2A, actions à mener.

### Traçabilité exigée
Une ligne [A4 5].
```

Les deux tableaux sont obligatoires pour chaque parcours :
- interventions : seulement les interventions directes (consultations, soins paramédicaux, ETP, entretiens…), jamais un acte CCAM ;
- actes CCAM : tous les actes fournis dans le texte, puis les actes proposés. `Source` vaut `fourni` ou `proposé`. `Libellé`, `Classant`, `Activité 4` et `SE` recopient le référentiel : `oui` ou `non`, et pour `SE` le forfait (`SE1`…) ou `non`. `Décomptable` vaut `oui` ou `non – <motif>` [réf.]. Sans aucun acte, une seule ligne : `Aucun acte CCAM`.

Une consultation et l'acte CCAM fait par le même médecin figurent chacun dans son tableau `[DIM]`.

Règles de rédaction : phrases courtes, pas de rappel réglementaire au-delà du renvoi entre crochets, pas de valorisation financière.

### 5. Word, sur demande

Si le DIM demande un document : écris la synthèse telle quelle dans `avis.md` du répertoire de travail (pas dans le dossier de la skill), puis lance depuis ce répertoire, avec le chemin du script :

```
python3 <dossier de la skill>/scripts/avis.py avis.md --projet <nom court> --sortie sorties
```

Donne le chemin renvoyé. Sur claude.ai, place le `.docx` là où le DIM peut le télécharger.
