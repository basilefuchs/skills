# Index du référentiel CCAM

Un code CCAM a 4 lettres puis 3 chiffres (`PAQK007`). Les deux premières lettres disent où porte l'acte : la première l'appareil, la seconde l'organe. Le fichier `XX.csv` de ce dossier contient tous les actes dont le code commence par `XX` : `PAQK007` est dans `PA.csv`.

Pour un acte décrit sans code :
1. Repère ci-dessous l'organe ou la région de l'acte ; un examen courant est souvent cité en exemple.
2. Ouvre le fichier de ce préfixe et cherche le libellé qui correspond à l'acte décrit.
3. Pas de libellé qui corresponde : essaie le préfixe « sans précision » de l'appareil (seconde lettre `Z` : `AZ`, `DZ`, `HZ`…), puis l'imagerie par région (`ZA` à `ZE`), puis `ZZ`.

## A – Système nerveux
- `AA` encéphale : EEG, électrodes et stimulation cérébrales
- `AB` méninges, ventricules, liquide cérébrospinal : dérivations, hématome subdural
- `AC` crâne et contenu : IRM et scanner cérébraux (IRM hypophysaire comprise), TEP cérébrale
- `AD` nerfs crâniens : nerf facial, nerf hypoglosse
- `AE` moelle épinière : myélographie, stimulation médullaire
- `AF` canal rachidien, méninges rachidiennes : ponction lombaire, blood patch, péridurale
- `AG` névraxe : injection péridurale antalgique, irradiation craniospinale
- `AH` nerfs périphériques : EMG, conduction nerveuse, biopsie neuromusculaire
- `AJ` système nerveux autonome : sympathectomie, ganglions, réponses sympathiques
- `AL` fonctions cognitives : tests psychométriques et neuropsychologiques (dépression, efficience intellectuelle, déficit cognitif)
- `AM` sommeil et vigilance : polysomnographie, tests de vigilance
- `AN` douleur : PCA, hypnose et mésothérapie antalgiques, injection intrathécale
- `AZ` système nerveux sans précision : potentiels évoqués, actimétrie, sismothérapie

## B – Œil
- `BA` paupières, sourcil
- `BB` voies lacrymales
- `BC` conjonctive
- `BD` cornée : pachymétrie, kératoplastie
- `BE` iris, corps ciliaire, chambre antérieure
- `BF` cristallin : cataracte, biométrie
- `BG` rétine, choroïde, vitré, sclère : fond d'œil, injection intravitréenne (l'angiographie de l'œil est en `EB`)
- `BH` globe oculaire : gonioscopie, glaucome
- `BJ` muscles oculomoteurs : toxine botulique, nystagmus
- `BK` orbite
- `BL` vision : champ visuel, vision binoculaire, lentilles de contact
- `BZ` œil sans précision : échographie oculaire, OCT

## C – Oreille
- `CA` oreille externe : auricule, méat acoustique
- `CB` oreille moyenne : tympanométrie, aérateurs transtympaniques
- `CC` oreille interne, labyrinthe
- `CD` audition : audiométrie, implant cochléaire, acouphènes
- `CE` équilibre : vestibulométrie, rééducation vestibulaire

## D – Cœur et gros vaisseaux
- `DA` cœur, myocarde : scintigraphie et TEP myocardiques
- `DB` valves cardiaques
- `DC` péricarde
- `DD` artères coronaires : artériographie coronaire, angioplastie
- `DE` conduction et rythme : ECG, Holter ECG, stimulateur, défibrillateur, ablation
- `DF` artères pulmonaires
- `DG` aorte
- `DH` veines caves
- `DK` cœur et poumon ensemble : épreuve d'effort, réentraînement à l'effort, réanimation
- `DZ` cœur sans précision : échographie cardiaque (ETT, ETO), IRM cardiaque

## E – Vaisseaux
- `EA` vaisseaux intracrâniens : angio-IRM cérébrale
- `EB` artères du cou et de la tête : écho-doppler cervical, angio-IRM cervicale, angiographie de l'œil
- `EC` artères du membre supérieur
- `ED` artères de l'abdomen et du bassin : artères digestives, rénales, iliaques
- `EE` artères du membre inférieur
- `EF` veines du membre supérieur et du cou
- `EG` veines de l'abdomen et du bassin : hémorroïdes
- `EH` système porte : varices œsogastriques
- `EJ` veines du membre inférieur : écho-doppler veineux, varices, saphène
- `EK` vaisseaux du membre supérieur : fistule artérioveineuse
- `EL` vaisseaux de l'abdomen : écho-doppler des vaisseaux digestifs
- `EM` vaisseaux du membre inférieur
- `EN` artères sans précision : pression intraartérielle, malformations
- `EP` veines sans précision : cathéter veineux central, chambre implantable
- `EQ` circulation : MAPA, test de marche de 6 minutes, capillaroscopie, pressions intracardiaques, assistance circulatoire, contention
- `EZ` vaisseaux sans précision : accès vasculaire de dialyse, malformations

## F – Sang, lymphe, immunité
- `FA` amygdales, végétations
- `FB` thymus
- `FC` système lymphatique : ganglions, lymphoscintigraphie
- `FD` moelle osseuse : myélogramme, biopsie ostéomédullaire
- `FE` sang : saignée, transfusion, aphérèse, prélèvement de sang
- `FF` rate
- `FG` immunité, allergie : tests allergologiques, désensibilisation, tests de provocation

## G – Appareil respiratoire
- `GA` nez, fosses nasales
- `GB` sinus
- `GC` rhinopharynx : nasofibroscopie
- `GD` larynx : laryngoscopie
- `GE` trachée, bronches : fibroscopie bronchique, intubation
- `GF` poumon : scintigraphie pulmonaire, biopsie pulmonaire
- `GG` plèvre : ponction pleurale, drainage
- `GH` médiastin
- `GJ` odorat : olfactométrie
- `GK` voix et parole
- `GL` ventilation, fonction respiratoire : EFR, spirométrie, pléthysmographie, gaz du sang, polygraphie, PPC, oxygénothérapie

## H – Appareil digestif
- `HA` bouche, lèvres, langue
- `HB` dents, parodonte
- `HC` glandes salivaires
- `HD` pharynx
- `HE` œsophage : gastroscopie, manométrie œsophagienne
- `HF` estomac, duodénum : gastrostomie
- `HG` intestin grêle : entéroscopie, vidéocapsule
- `HH` côlon, appendice : coloscopie
- `HJ` rectum : rectoscopie
- `HK` anus : anuscopie
- `HL` foie : biopsie hépatique, élastométrie, échographie hépatobiliaire
- `HM` voies biliaires : CPRE, cholécystectomie
- `HN` pancréas
- `HP` péritoine : ponction d'ascite, dialyse péritonéale
- `HQ` déglutition
- `HR` paroi digestive : pH intramuqueux
- `HS` nutrition : alimentation entérale et parentérale
- `HT` fonction anorectale : manométrie anorectale, défécographie
- `HZ` tube digestif sans précision : échographie digestive

## J – Appareil urinaire et génital
- `JA` rein : échographie et scintigraphie rénales, biopsie rénale
- `JB` bassinet, calices
- `JC` uretère
- `JD` vessie : cystoscopie, bilan urodynamique
- `JE` urètre
- `JF` région périrénale, pelvis
- `JG` prostate, vésicules séminales : biopsie de prostate
- `JH` pénis, testicule, scrotum
- `JJ` ovaire, trompe
- `JK` utérus : hystéroscopie, frottis, DIU
- `JL` vagin : colposcopie
- `JM` vulve, périnée
- `JN` utérus gravide
- `JP` placenta, liquide amniotique : amniocentèse
- `JQ` fœtus, accouchement, échographie obstétricale
- `JR` miction : débitmétrie, rééducation périnéale
- `JS` procréation : insémination, transfert d'embryon
- `JV` fonction rénale : dialyse, épreuves de filtration glomérulaire
- `JZ` appareil urogénital sans précision : urodynamique

## K – Glandes endocrines
- `KA` hypophyse : chirurgie seulement (l'IRM hypophysaire est en `AC`)
- `KB` épiphyse
- `KC` thyroïde : échographie, scintigraphie, cytoponction
- `KD` parathyroïdes
- `KE` surrénales
- `KF` paraganglions
- `KG` métabolisme : clairances radio-isotopiques, tests à l'insuline et au glucose, breath test
- `KZ` glandes endocrines sans précision : scintigraphie aux analogues de la somatostatine

## L – Os, articulations et muscles de la tête, du cou et du tronc
- `LA` crâne, face : scanner de la face
- `LB` mâchoires, articulation temporomandibulaire
- `LC` parties molles de la face et du cou : toxine botulique de la face
- `LD` rachis cervical : radiographie
- `LE` rachis thoracique : radiographie
- `LF` rachis lombal : radiographie
- `LG` sacrum, coccyx
- `LH` colonne vertébrale entière : radiographie, médecine manuelle, infiltration
- `LJ` thorax osseux : côtes, sternum, radiographie du squelette thoracique
- `LL` diaphragme, muscles respiratoires : pressions buccales
- `LM` paroi abdominale : hernies
- `LZ` tête et cou sans précision

## M – Membre supérieur
- `MA` clavicule, scapula
- `MB` bras, humérus
- `MC` avant-bras, coude osseux
- `MD` main, poignet osseux
- `ME` épaule
- `MF` coude
- `MG` poignet
- `MH` articulations de la main et des doigts
- `MJ` muscles, tendons, parties molles du membre supérieur
- `MZ` membre supérieur sans précision : radiographie de plusieurs segments

## N – Membre inférieur et bassin
- `NA` bassin osseux : radiographie du bassin
- `NB` cuisse, fémur, genou osseux
- `NC` jambe
- `ND` pied osseux
- `NE` hanche
- `NF` genou
- `NG` cheville
- `NH` articulations du pied
- `NJ` muscles, tendons, parties molles du membre inférieur
- `NK` marche : analyse de la marche, baropodométrie
- `NZ` membre inférieur sans précision : radiographie de plusieurs segments

## P – Os, articulations, muscles sans précision topographique
- `PA` os : ostéodensitométrie, scintigraphie osseuse (la biopsie d'un os est classée par région)
- `PB` articulations : échographie articulaire, infiltration, synoviorthèse
- `PC` muscles, tendons : échographie musculaire ou tendineuse, biopsie musculaire
- `PD` tissus mous : composition corporelle
- `PE` posture et force : analyse de la posture, mesure de la force musculaire
- `PZ` appareil locomoteur sans précision : orthèses, moignons

## Q – Peau, sein
- `QA` peau de la tête et du cou : cuir chevelu, visage
- `QB` peau du tronc
- `QC` peau du membre supérieur et de la main
- `QD` peau du membre inférieur et du pied
- `QE` sein : mammographie, échographie mammaire, biopsie du sein
- `QZ` peau sans précision : biopsie cutanée, exérèse de lésion cutanée, greffe de peau, brûlures, photothérapie

## Y – Suppléments et gestes complémentaires
- `YY` guidages, suppléments, forfaits, radiothérapie

## Z – Plusieurs régions, sans topographie
- `ZA` tête et cou : exploration du cou, radiothérapie stéréotaxique
- `ZB` thorax : radiographie, scanner et IRM du thorax
- `ZC` abdomen et pelvis : échographie, scanner et IRM abdominopelviens
- `ZD` orthèses du membre supérieur
- `ZE` orthèses du membre inférieur
- `ZF` évaluation globale : qualité de vie, déficiences
- `ZZ` corps entier ou sans topographie : TEP-scanner, scintigraphies du corps entier, biopsies et ponctions d'organe, radiothérapie, anesthésie complémentaire
