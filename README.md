# Skills de Basile Fuchs

Skills pour le PMSI et la data science en santé, à installer dans
[Claude Code](https://claude.com/claude-code), sur [claude.ai](https://claude.ai)
ou dans tout agent compatible [Agent Skills](https://agentskills.io).

## Catalogue

| Skill | Ce qu'elle fait | Documentation |
| --- | --- | --- |
| `ght-dev` | Développe un indicateur GHT (nom ou candidat de `ght-gen`) en fiche markdown complète, références vérifiées (DOI résolu, URL testée), écrite dans `indicateurs_pmsi/<catégorie>/` du répertoire courant. | [README](skills/ght-dev/README.md) |
| `ght-gen` | Génère des candidats d'indicateurs de pilotage hospitalier GHT calculables depuis le PMSI ou le SNDS, en format compressé `[i,d,c,u,l,t,s]`, après une veille sourcée, pour explorer un domaine avant de développer une fiche. | [README](skills/ght-gen/README.md) |
| `hdj-cadrage` | Cadre avec un praticien un projet d'hôpital de jour MCO : éligibilité au GHS selon la gradation de l'instruction de septembre 2020, puis une fiche de cadrage Word par parcours. | [README](skills/hdj-cadrage/README.md) |
| `hdj-validation` | Prépare l'avis du médecin DIM sur un projet d'hôpital de jour MCO décrit dans des mails ou des notes : éligibilité au GHS, décompte des interventions, synthèse référencée à l'instruction de septembre 2020. | [README](skills/hdj-validation/README.md) |
| `pdh-query` | Génère, depuis `protocole.md` et sa section `# Données`, le dossier de scripts R dbplyr/Teradata d'une étude PMSI national, à exécuter sur le portail ATIH, un script par étape, qui n'écrit que des agrégats sous seuil dans `sorties/`. | [README](skills/pdh-query/README.md) |
| `pdh-schema` | Identifie dans `protocole.md` les champs, tables, variables, années et codes du PMSI national (portail ATIH) à retenir, avec les points de vigilance, et écrit la section `# Données`. | [README](skills/pdh-schema/README.md) |
| `situation-clinique-mco` | Classe un CRH ou une lettre de liaison MCO dans sa situation clinique PMSI (guide méthodologique ATIH 2026) et argumente le DP et le DR. Avec Claude, CR fictifs uniquement. | [README](skills/situation-clinique-mco/README.md) |
| `snds-copilot` | Copilote d'une requête SNDS que l'utilisateur écrit lui-même (SQL Oracle, R dbplyr) sur le Health Data Hub : relecture d'une requête collée, table ou variable à trouver, fragment à écrire. | [README](skills/snds-copilot/README.md) |
| `snds-query` | Génère, depuis `protocole.md` et sa section `# Données`, le dossier de scripts R dbplyr/Oracle d'une étude SNDS, à exécuter sur le Health Data Hub, un script par étape, qui n'écrit que des agrégats sous seuil dans `sorties/`. | [README](skills/snds-query/README.md) |
| `snds-schema` | Identifie dans `protocole.md` les tables, variables, millésimes et codes du SNDS (Health Data Hub) à retenir, avec les points de vigilance, et écrit la section `# Données`. | [README](skills/snds-schema/README.md) |
| `to-protocole` | Structure une idée de recherche ou d'étude en protocole selon la méthode IMRaD, au fil d'un entretien, et l'écrit dans `protocole.md`. | [README](skills/to-protocole/README.md) |

## Parcours

De la question de recherche aux agrégats, sur le SNDS (Health Data Hub) ou le
PMSI national (portail ATIH) : trois skills se relaient par un fichier,
`protocole.md`, dans l'ordre du tableau ci-dessous. La source de
données inscrite au protocole choisit la branche : `snds-schema` et
`snds-query` pour le SNDS, `pdh-schema` et `pdh-query` pour le PMSI
national. Les trois skills de la branche sont à installer, plus
`snds-copilot` côté SNDS pour corriger une erreur d'exécution (voir
[Installation](#installation)).

```
/to-protocole  →  /snds-schema | /pdh-schema  →  /snds-query | /pdh-query
        →  plateforme (hors Claude) : exécution, export de sorties/
```

Un répertoire = une étude : `protocole.md` à sa racine, les scripts et
`sorties/` à côté. Dans Claude Code, chaque commande se tape depuis ce
répertoire, sans argument : la skill lit `protocole.md` seule. Sur
claude.ai, pas de commande : téléverser `protocole.md` et taper la phrase.

| Étape | Claude Code | claude.ai | Écrit |
| --- | --- | --- | --- |
| 1. Structurer le protocole | `/to-protocole <idée>` | décrire son idée d'étude | `protocole.md` : protocole IMRaD |
| 2. Identifier les données | `/snds-schema` ou `/pdh-schema` | téléverser `protocole.md`, taper « identifier les données SNDS du protocole » ou « identifier les données PMSI du protocole » | `protocole.md` : `# Données` |
| 3. Générer les scripts | `/snds-query` ou `/pdh-query` | téléverser `protocole.md`, taper « générer les scripts du protocole » | `scripts/` (ou `analyse.Rmd`) ; rien dans `protocole.md` |
| 4. Exécuter sur la plateforme | hors Claude | hors Claude | `sorties/` : agrégats sous seuil et `manifeste.md` |

La colonne « Écrit » vaut pour Claude Code. Sur claude.ai, Claude n'écrit
aucun fichier : enregistrer le livrable de l'étape 1 sous `protocole.md`, y
ajouter la section `# Données` livrée à l'étape 2, placer les scripts livrés
à l'étape 3 à côté, et téléverser cette version à jour à l'étape suivante.

**Frontière de la plateforme.** L'utilisateur copie le répertoire de l'étude
sur la plateforme (Health Data Hub ou portail ATIH) et y exécute les
scripts ; Claude n'y est jamais. Les scripts n'écrivent que des agrégats sous
seuil, dans `sorties/`, que l'utilisateur sort par la procédure d'export de
la plateforme et place à côté de `protocole.md`. Le masque est primaire :
une cellule masquée peut se déduire par différence, toujours dans
`flowchart.csv`, où les exclus d'une étape sont l'écart de deux effectifs
écrits ; la procédure d'export de la plateforme reste seule juge. Avec le
format `.Rmd`, le rapport HTML rendu est lui aussi un fichier, sous seuil par
défaut (`secret_statistique <- TRUE`) ; à `FALSE`, il est brut et ne quitte
jamais la plateforme.

**Confidentialité.** Claude ne voit jamais de données individuelles ; il
reçoit des agrégats sous seuil sortis par la procédure d'export de la
plateforme, seule juge de ce qui sort ; un téléversement sur claude.ai est un
transfert à un tiers, acceptable pour ces agrégats seulement. `protocole.md`
ne contient aucun effectif.

**Retours.** Un critère à changer : la skill schema (`/snds-schema` ou
`/pdh-schema`) réécrit `# Données`, puis la skill query (`/snds-query` ou
`/pdh-query`) régénère le dossier de scripts en entier. Une erreur à
l'exécution SNDS : `/snds-copilot`, avec le script et le message d'erreur,
corrige le fichier sans toucher au protocole ; côté PMSI national, aucune
skill ne corrige un script. Une correction faite dans les scripts n'est pas
mémorisée : une régénération l'écrase.

**Hors parcours.** `snds-copilot` sert aussi seul, pour relire ou
écrire sa propre requête SNDS. `situation-clinique-mco`, `hdj-cadrage` et `hdj-validation`
sont indépendantes.

Désinstaller les plugins `snds-hdh` et `pdh-atih`, sur claude.ai comme dans
Claude Code : ce parcours les remplace.

## Parcours indicateurs GHT

De l'idée à la fiche d'indicateur de pilotage hospitalier, calculable depuis
le PMSI ou le SNDS : deux skills, indépendantes du parcours précédent.

```
/ght-gen <domaine>  →  sélection d'un candidat  →  /ght-dev <nom>
        →  fiche indicateurs_pmsi/<catégorie>/<nom>.md
```

| Étape | Claude Code | claude.ai | Écrit |
| --- | --- | --- | --- |
| 1. Explorer un domaine | `/ght-gen <domaine>` | nommer le domaine à explorer | rien : liste numérotée de candidats dans la réponse |
| 2. Développer la fiche | `/ght-dev <nom>` | donner le nom ou le candidat retenu | `indicateurs_pmsi/<NN>_<catégorie>/<nom>.md` |

Un répertoire = une base d'indicateurs : les fiches vivent sous
`indicateurs_pmsi/<NN>_<catégorie>/`, catégories existantes ou dix catégories
par défaut. Le dépôt [pilotage-ght](https://github.com/basilefuchs/pilotage-ght)
est une base d'exemple de ce format (262 fiches, page de recherche publiée),
qui sert à tester ces skills.

Pour calculer un indicateur sur une base nationale, la fiche devient l'idée
d'étude du parcours précédent : `/to-protocole`, puis la branche schema et
query de la base visée.

## Installation

### Claude Code

Copier le dossier d'une skill depuis un clone du dépôt, dans `~/.claude/skills/`
(pour vous, dans tous vos projets) ou dans `.claude/skills/` d'un projet (à
committer) :

```
mkdir -p ~/.claude/skills && cp -r skills/pdh-query ~/.claude/skills/
```

Ou, sans cloner le dépôt, avec la CLI
[`skills`](https://github.com/vercel-labs/skills) (`-g` pour vous, dans tous
vos projets ; sans `-g`, dans le projet courant) :

```
npx skills add basilefuchs/skills --skill pdh-query -a claude-code -g
```

**Installer une branche du parcours.** Les trois skills d'une branche, ici
le SNDS, avec `snds-copilot` ; pour le PMSI national, `pdh-schema` et
`pdh-query` à la place de `snds-schema` et `snds-query`, sans
`snds-copilot`. Depuis un clone du dépôt (une version déjà copiée est
remplacée) :

```
mkdir -p ~/.claude/skills
for s in to-protocole snds-schema snds-query snds-copilot; do
  rm -rf ~/.claude/skills/$s && cp -r skills/$s ~/.claude/skills/
done
```

Ou avec la CLI `skills`, une ligne par skill :

```
npx skills add basilefuchs/skills --skill to-protocole -a claude-code -g
npx skills add basilefuchs/skills --skill snds-schema -a claude-code -g
npx skills add basilefuchs/skills --skill snds-query -a claude-code -g
npx skills add basilefuchs/skills --skill snds-copilot -a claude-code -g
```

La skill s'invoque alors avec `/<nom>`, par exemple `/pdh-query` depuis le
répertoire de l'étude.
Elle se déclenche aussi d'elle-même quand la question correspond à sa
description.

**Mettre à jour.** Une skill copiée ne reçoit pas les mises à jour du dépôt :
mettre à jour le clone, supprimer le dossier copié puis le recopier.

```
git pull && rm -rf ~/.claude/skills/pdh-query && cp -r skills/pdh-query ~/.claude/skills/
```

Installée avec la CLI `skills` : `npx skills update pdh-query`.

Pour une branche entière, relancer après `git pull` la boucle d'installation
ci-dessus : elle remplace les skills copiées et ajoute celles qui manquent
(`to-protocole`, `snds-schema`… pour qui n'avait copié que `snds-query`).

### claude.ai

1. Activer l'exécution de code dans les réglages de claude.ai : les skills
   consultent leurs fichiers de référence par des commandes shell.
2. Télécharger le zip de la skill depuis la
   [dernière release](https://github.com/basilefuchs/skills/releases/latest)
   (`<nom>.zip`).
3. Le téléverser tel quel dans **Customize → Skills**.

Pour le parcours, un zip par skill de la branche : les trois, plus
`snds-copilot.zip` côté SNDS.

Il n'y a pas de commande d'invocation : la skill se déclenche d'elle-même sur
sa description.

### Autres agents (standard Agent Skills)

Avec la CLI [`skills`](https://github.com/vercel-labs/skills) :

```
npx skills add basilefuchs/skills --list
npx skills add basilefuchs/skills --skill snds-query
```

### LibreChat

LibreChat charge les skills de deux façons (voir la
[documentation de LibreChat](https://www.librechat.ai/docs/features/skills)) :

- **Skills de déploiement** : copier le dossier de la skill (par exemple
  `skills/situation-clinique-mco/`) dans le répertoire désigné par
  `DEPLOYMENT_SKILLS_DIR` (par défaut `./skill` à la racine de LibreChat),
  puis redémarrer LibreChat, à nouveau après chaque mise à jour du dossier.
- **Synchronisation GitHub** : déclarer le dépôt `basilefuchs/skills` dans la
  section `skillSync.github` de `librechat.yaml`, avec le chemin
  `skills/<nom>` de chaque skill voulue.

Dans la conversation, `$<nom>` invoque la skill (par exemple
`$situation-clinique-mco`) ; elle se déclenche aussi d'elle-même sur sa
description.

## Contribuer

Voir [CONTRIBUTING.md](CONTRIBUTING.md). Recettes manuelles du parcours :
[SNDS](docs/recette-parcours-snds.md) et
[PMSI national](docs/recette-parcours-pdh.md).

## Licence

Le code et le contenu propres au dépôt sont sous licence MIT,
© 2026 Basile Fuchs, CHU de Brest : voir [LICENSE](LICENSE).

Exception : le dictionnaire SNDS embarqué dans `snds-schema` et
`snds-copilot`, dérivé du dépôt schema-snds du Health Data Hub, est distribué
sous Mozilla Public License 2.0 : voir
[skills/snds-schema/NOTICE](skills/snds-schema/NOTICE) et
[skills/snds-copilot/NOTICE](skills/snds-copilot/NOTICE).
