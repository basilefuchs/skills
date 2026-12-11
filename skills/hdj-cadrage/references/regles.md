# Règles de gradation des prises en charge sans nuitée

Source : instruction DGOS/R1/DSS/1A/2020/52 du 10 septembre 2020, annexes 1, 2 et 4. Socle figé à cette version.

Renvois : `[A4 2.b.iii]` se lit annexe 4, point 2, b, iii de l'instruction. `[DIM]` renvoie aux consignes locales du DIM (fiche de synthèse « Hôpital de jour depuis 2020 », juin 2023), appliquées en plus de l'instruction. Les citer tels quels dans un avis. Une consigne `[DIM]` plus souple que l'instruction est appliquée, mais signalée comme fragilité en cas de contrôle.

Les critères s'apprécient **pour chaque journée** de prise en charge, que la prise en charge soit unique ou itérative `[A4 2.b.iii]`.

## Ordre d'évaluation d'une venue

Appliquer dans l'ordre, s'arrêter au premier niveau atteint.

1. **Sans condition spécifique → GHS** : hospitalisation écourtée (décès, transfert, fugue, sortie contre avis médical, avec moyens déjà mobilisés) ; séance CMD 28 ou prise en charge assimilable (acte ou diagnostic de la CMD 28 dont le groupage renvoie vers une autre CMD, notamment diagnostic codé en DA et non en DP) ; soins palliatifs 23Z02T respectant l'arbre décisionnel de l'Assurance Maladie `[A4 1]`. Séances : radiothérapie, chimiothérapie, dialyse, transfusion, caisson hyperbare `[DIM]`.
2. **Condition commune** à tout ce qui suit : admission dans une structure d'hospitalisation de jour individualisée (art. D. 6124-301-1 CSP), utilisant ses locaux, matériel et personnel. Seule dérogation : les prises en charge de médecine (point 5), qui peuvent se faire dans une autre unité pour raison d'organisation `[A4 2.a]`. Un CR daté et signé précise le motif d'hospitalisation `[DIM]`.
3. **Acte classant** (`classant` = vrai dans `actes.py`) → **GHS plein**, quel que soit le groupage `[A4 2.b.i]`. Code de critère : `AC`. Exception : si l'acte porte un forfait SE (`se` non vide), appliquer d'abord le cas particulier SE ci-dessous, même pour un acte classant `[A4 2.b.i]`.
4. **Anesthésie générale ou loco-régionale** → **GHS plein** si : acte non classant acceptant l'activité 4 (`activite_4` = vrai), réalisée ou non ; ou acte non classant + anesthésie complémentaire codée ; ou séjour sans acte CCAM avec AG/ALR `[A4 2.b.ii]`. Code de critère : `AC`.
   Administration d'un traitement hors AMM (cadre de l'art. L. 5121-12-1 CSP) → **GHS plein** `[DIM]` ; l'instruction ne prévoit qu'un moratoire sur le contrôle `[A4 2.b.iii, focus hors AMM]`.
5. **Médecine sans acte classant**, interventions coordonnées par un professionnel médical (médecin, chirurgien-dentiste, sage-femme ; jamais une IPA ni un pharmacien `[DIM]`), tracées dans un CRH ou une lettre de liaison `[A4 2.b.iii]` :
   - 3 interventions décomptables → **GHS intermédiaire**
   - 4 ou plus → **GHS plein**
   - `RH`, `SP` ou `CP` présent → **GHS plein**, quel que soit le nombre
6. Sinon → **repli** (voir plus bas) `[A2]`.

Cas particuliers :
- Acte associé à un forfait SE (`se` non vide) : pas de GHS en principe, sauf si réalisé sous AG/ALR, au cours d'une prise en charge comportant d'autres interventions, ou chez un patient dont le contexte justifie l'hospitalisation `[A4 2.b.i]`.
- Addictologie : article 11 bis et annexe 9 de l'arrêté du 19 février 2015, programme de soins formalisé ; ni décompte, ni SP/CP recueillis au PMSI. Signaler que ce cas sort du décompte standard `[A4 3]`.
- Douleur : voir la section dédiée `[A4 4]`.
- Soins post-opératoires habituels dans les 15 jours qui suivent l'intervention : pas de GHS `[DIM]`.

## Décompte des interventions

Une intervention compte si elle est **soit un acte CCAM codé**, **soit réalisée directement auprès du patient** par un professionnel médical, paramédical ou socio-éducatif `[A4 2.b.iii]`.

### Actes CCAM (calculé par `actes.py`) `[A4 2.b.iii, focus actes CCAM]`

- Tout acte CCAM réalisé et tracé compte `[DIM]`.
- Deux actes comptent séparément s'ils relèvent de sous-paragraphes différents, ou du même sous-paragraphe avec deux techniques différentes (4e caractère du code), y compris s'ils sont faits par le même médecin `[DIM]`. `decompte_ccam` applique cette règle.
- La consultation d'un médecin et l'acte CCAM qu'il fait dans le même temps comptent séparément, sauf mention contraire d'une fiche de codage `[DIM]`.
- Un acte de guidage ou une technique au service du geste final compte avec lui pour une seule technique `[A4 2.b.iii, focus actes CCAM]` `[DIM]`. `actes.py` retire du décompte les guidages, l'imagerie de radiologie interventionnelle et les suppléments ; un autre acte de guidage se retire à la main.
- DEQP003 (ECG 12 dérivations) ne compte jamais.
- Ne comptent pas : les actes réalisés hors de la présence du patient (anatomopathologie, y compris examen extemporané, biologie) `[DIM]` ; un acte éligible à un forfait SE réalisé isolément sans AG/ALR en sus de la consultation du même médecin `[DIM]`.

### Professionnels médicaux `[A4 2.b.iii, focus professionnels médicaux]`

- Exclus : intervention hors présence du patient (biologiste, anatomopathologiste au laboratoire) ; professionnel déjà compté via son acte CCAM (radiologue).
- Inclus : pharmacien clinicien en entretien pharmaceutique avec le patient.
- Plusieurs médecins : spécialités ou surspécialités distinctes exigées (qualification ordinale ; DU/DESC pour la surspécialité). Consigne locale plus souple : spécialités ou expertises différentes (ex. endocrinologue et spécialiste de la thyroïde) `[DIM]`.
- Un seul médecin qui fait tout (ex. pédiatre) : tous ses actes et interventions comptent.
- Télémédecine, téléexpertise, intervention dans un autre établissement (facturée en PIE) : comptent. La téléconsultation ou le télésoin se fait en visio ; un avis téléphonique ne compte pas `[DIM]`.

### Paramédicaux et socio-éducatifs `[A4 2.b.iii, focus paramédicaux]`

- Comptent, actes NGAP ou non.
- Infirmier(e) : les soins courants (constantes, pansement, perfusion, nursing) comptent pour une intervention. Si la même venue comporte en plus une consultation d'ETP ou de pratique avancée (IPA), cela fait **deux** interventions, même personne ou non.
- Les soins paramédicaux comptent pour **une** intervention quel que soit leur nombre, bilan sanguin compris `[DIM]`.
- Comptent aussi : consultation IPA en plus des soins courants, consultation pharmaceutique, séance avec un enseignant en activité physique adaptée (APA), entretien socio-éducatif (assistante sociale), séance d'ETP par tout professionnel habilité (hors patients experts) `[DIM]`.
- Entretien paramédical du PPS en cancérologie : compte.

### Interventions collectives `[A4 2.b.iii, focus interventions collectives]`

Une intervention auprès de plusieurs patients en même temps compte pour chacun d'eux.

Consigne locale `[DIM]` : une intervention par intervenant et par patient seulement si le CRH mentionne la thématique de chaque atelier ; sinon, une seule intervention par patient, quel que soit le nombre d'intervenants.

## Surveillance particulière (`SP`) `[A4 2.b.iii, surveillance particulière]`

Situations, à tracer dans le dossier :
- prélèvement complexe (ex. épreuves dynamiques hormonales, notamment chez l'enfant) ;
- isolement prophylactique ayant mobilisé des moyens supplémentaires ;
- environnement de bloc ou interventionnel, ou asepsie stricte, pour un acte sans activité 4 réalisé sans AG/ALR (ex. EPLF002, EBLA003) ;
- surveillance prolongée pour risque de complication (tests allergologiques, désensibilisation, réintroduction avec risque anaphylactique ; première administration d'une immunothérapie à risque) ;
- séjour sans nuitée après accouchement hors établissement ;
- autre situation, si justifiée dans le dossier.

## Contexte patient (`CP`) `[A4 2.b.iii, contexte patient]`

Fragilité ou terrain à risque imposant des précautions que d'autres patients n'auraient pas requises. Situations, à tracer dans le dossier :
1. âge ;
2. handicap — pour le polyhandicap lourd, vérifier les codes CIM-10 avec `contextes.py` ;
3. pathologie psychiatrique ;
4. état grabataire ;
5. antécédents (autre pathologie, traitement, échec ou impossibilité de l'acte en externe) ;
6. précarité sociale ;
7. difficultés de coopération ou incapacité à s'exprimer (ex. sédation pour IRM chez un jeune enfant ou un patient autiste) ;
8. suspicion de maltraitance (mineur, majeur protégé) ou protection d'une femme victime de violences conjugales — l'hospitalisation d'un mineur pour suspicion de maltraitance justifie à elle seule un GHS plein `[A4 2.b.iii, focus mineur]` ;
9. prise en charge en urgence ou non programmée (non planifiée dans les 24 h) hors UHCD, d'un patient qui cumule : pathologie évolutive ou diagnostic incertain + surveillance ne pouvant être délivrée qu'en hospitalisation + examens complémentaires ou actes thérapeutiques `[A4 2.b.iii, focus urgence]` ;
10. autre situation, si justifiée dans le dossier.

## Réserve hospitalière (`RH`) `[A4 2.b.iii]`

Administration d'un produit de la réserve hospitalière (art. R. 5121-82 CSP) → GHS plein. Hors AMM `[A4 2.b.iii, focus hors AMM]` : moratoire sur le contrôle de la facturation en HDJ, mais l'usage reste soumis à l'art. L. 5121-12-1 CSP ; le signaler.

## Douleur `[A4 4]`

- Acte classant → point 3.
- Infiltrations rachidiennes, blocs facettaires, rhizolyse : externe par défaut ; GHS plein si `CP`.
- Radiologie interventionnelle lourde (blocs neurolytiques, vertébroplastie, cimentoplastie…) : GHS plein (acte classant ou `SP` en salle interventionnelle).
- Analgésie loco-régionale : volumes ou doses conséquents → GHS plein (`SP`) ; autres blocs : externe, sauf pathologie ou état clinique justifiant l'hospitalisation.
- Analgésie périmédullaire (pompe intrathécale, péridurale) : GHS plein (`SP`).
- Mise en place d'une PCA : GHS plein (`SP`).
- Capsaïcine 8 % patch : GHS plein (`RH`).
- Blood patch : GHS plein (`SP`).
- Bilan de douleur chronique pluriprofessionnel : décompte, 3 → intermédiaire, 4+ → plein.
- Douleurs induites par les soins chez l'enfant : décompte ; jeune enfant ou enfant handicapé → GHS plein (`CP`).

## Repli quand la venue n'atteint pas le seuil `[A2]`

Ces forfaits ne se cumulent pas entre eux (ATU, FFM, SE, APE) et excluent le GHS pour la même venue. Les AMI ne sont facturables en sus d'aucun.

| Situation | Facturation |
|---|---|
| Consultations, actes sans environnement particulier | ACE (actes et consultations externes) `[A1]` |
| Acte inscrit sur une liste SE (`se` non vide) | Forfait SE correspondant + ACE ; 2 actes de listes différentes → 2 SE, le moins cher minoré de 50 % `[A2 3]` |
| Soin non programmé avec petit matériel (`ffm` non vide), sans AG/ALR, établissement sans urgences autorisées | FFM + ACE `[A2 2]` |
| Administration d'un produit ou d'une spécialité de la liste en sus, sans hospitalisation | APE + produit + ACE `[A2 4]` |

## Traçabilité exigée `[A4 5]`

Le dossier patient doit mentionner chaque intervention et chaque acte CCAM, ainsi que les éléments justifiant `SP`, `CP` ou `RH`. Le CRH ou la lettre de liaison est rédigé par le professionnel médical coordonnateur `[A4 2.b.iii, coordination]`.
