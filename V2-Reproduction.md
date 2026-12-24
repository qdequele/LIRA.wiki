# Reproduire les études de pertinence

[Sommaire](V2-Pertinence) · [Archive ZIP des sept études](https://raw.githubusercontent.com/wiki/qdequele/LIRA/artifacts/relevance/2026-12-24/lira-pertinence-2026-12-24.zip) · [Empreinte SHA-256](https://raw.githubusercontent.com/wiki/qdequele/LIRA/artifacts/relevance/2026-12-24/lira-pertinence-2026-12-24.zip.sha256)

Après extraction, ouvrir le dossier de l’étude souhaitée. Les commandes de chaque section se lancent depuis ce dossier. Utiliser une copie de travail isolée. Les scripts ne nécessitent aucune connexion à une instance de production.

Les rapports et les CSV se lisent sans installation. La reproduction des essais 02 à 07 nécessite une copie préparée d’IRBench et les données de chaque tâche. Cette copie de travail n’est pas distribuée ici. L’archive fournit les programmes de mesure, les réglages, les résultats et les empreintes des entrées disponibles. Les documents complets des corpus, les vecteurs, les exécutables et les index sont des prérequis externes selon l’expérience. Le premier essai utilise des listes de mots déjà normalisées. Les calculs avec LIRA dépendent d’une copie de travail précisée dans les rapports. La seule révision Git de base ne suffit pas à en garantir la reproduction exacte.

Depuis le dossier extrait `lira-pertinence-2026-12-24`, la commande `shasum -a 256 -c SHA256SUMS` vérifie les fichiers. Certains scripts régénèrent les résultats. Garder une copie de référence pour les comparer.

[01 Formes irrégulières](#essai-01) · [02 TF-IDF et BM25](#essai-02) · [03 Diagnostic de pertinence](#essai-03) · [04 Premier modèle et fautes](#essai-04) · [05 Trois composantes](#essai-05) · [06 Comparaison sans vecteurs](#essai-06) · [07 Catégories déduites](#essai-07)

## Essai 01

**[Formes irrégulières](V2-Formes-irregulieres)** · Dossier `01-formes-irregulieres` · [Mesures](https://raw.githubusercontent.com/wiki/qdequele/LIRA/artifacts/relevance/2026-12-24/01-formes-irregulieres/synthese.csv)

Recalculer la synthèse des trois mesures originales depuis les fichiers `report*.txt` avec `python3 aggregate.py`. Pour refaire le calcul en mémoire sur les listes de mots fournies, lancer `cargo run --release --locked --bin lexical_lookup_cost`. La commande `cargo run --release --locked --bin formes_fr` vérifie les racines françaises. Les temps dépendent de la machine et de la charge.

## Essai 02

**[TF-IDF et BM25](V2-BM25)** · Dossier `02-tf-idf-bm25` · [Mesures](https://raw.githubusercontent.com/wiki/qdequele/LIRA/artifacts/relevance/2026-12-24/02-tf-idf-bm25/results/mesures.csv)

Le fichier `results/mesures.csv` contient toutes les mesures agrégées. Les colonnes `condition`, `split`, `query_type` et `method` séparent les essais. Les lignes `native,test,original` forment la comparaison principale. `stem` active le stemming. `default` conserve uniquement la liste des champs recherchables de chaque scénario. Les règles et les formules se trouvent dans [methode.md](V2-BM25#protocole).

### Prérequis

Utiliser une copie de LIRA en version 1.60.0 avec Rust 1.100.1 et le répertoire IRBench local déjà préparé. Le fichier `revision.txt` renseigne l’état de LIRA. Les empreintes des fichiers utilisés se trouvent dans `sources.sha256`. Le jeu de données et le code du moteur ne sont pas inclus. Les sources Python du banc d’essai et le petit programme Rust de tokenisation sont dans `code/`. Les mesures originales sur les index vierges ont utilisé respectivement deux et un fils pour l’indexation des profils réglé et par défaut.

Le répertoire IRBench doit contenir les fichiers `docs.jsonl`, `queries.jsonl` et `qrels.tsv` de chaque corpus dans `.irbench/data/`, ainsi que les quatre fichiers `queries.variants.jsonl` des scénarios dans `.irbench/scenarios/`. Le protocole utilise uniquement les données locales. Les commandes ci-dessous supposent un environnement muni des dépendances Rust et Python du projet.

### Commandes depuis une extraction neuve

Définir `LR` et `IR` comme chemins absolus vers LIRA et IRBench respectivement. Les commandes travaillent dans une copie temporaire. Elles utilisent le programme `uv` pour Python 3.13.

```bash
set -eu
export LR="${LR:?chemin absolu du dépôt LIRA}"
export IR="${IR:?chemin absolu du dépôt IRBench}"
work="$(mktemp -d)"
cp -R code/. "$work/"
cd "$work"
mkdir -p data runs/clean results
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1
uv venv --python 3.13 .venv
uv pip install --python .venv/bin/python numpy==2.5.5 scipy==1.18.1
export CARGO_TARGET_DIR="$work/target"
(
  cd "$LR"
  MEILI_NO_VERGEN=1 CARGO_PROFILE_RELEASE_CODEGEN_UNITS=16 CARGO_PROFILE_RELEASE_OPT_LEVEL=1 CARGO_PROFILE_RELEASE_DEBUG=0 cargo build --jobs 2 --locked --release --no-default-features --package meilisearch --bin meilisearch
)
(
  cd toolkit
  CARGO_TARGET_DIR="$work/toolkit/target" cargo build --release --jobs 1 --locked
)
for script in common counts scores native depth fresh evaluate_remaining depth_eval cosine field_limits presence verify
do
  .venv/bin/python "$script.py"
done
.venv/bin/python summary.py export
printf 'Résultats dans %s/results/mesures.csv\n' "$work"
```

Le script `native.py` lance un serveur sur une adresse locale aléatoire et le ferme en fin de collecte. `depth.py` mesure la profondeur sur cette même base temporaire. `fresh.py` crée une seconde base pour les réglages par défaut. La reproduction évite volontairement la réinitialisation intermédiaire qui a produit des messages d’erreur lors de la première étude. Les résultats conservés comme témoins par défaut proviennent des index vierges. La comparaison additionnelle entre index réinitialisés et vierges se trouve dans `audit.log`.

L’essai ne modifie aucun fichier source de LIRA. Les règles du moteur, le contenu des corpus et les ex æquo peuvent changer les résultats d’une nouvelle exécution.

## Essai 03

**[Diagnostic de pertinence](V2-Diagnostic)** · Dossier `03-diagnostic` · [Mesures](https://raw.githubusercontent.com/wiki/qdequele/LIRA/artifacts/relevance/2026-12-24/03-diagnostic/results/eligibilite.csv)

Le [diagnostic](V2-Diagnostic) et le [protocole](V2-Diagnostic#protocole) présentent les conclusions et les contrôles des 23 et 24 décembre 2026. L’archive fournit les scripts hors ligne, les mesures agrégées et par requête ainsi que les réglages. Elle ne contient pas les documents, les archives des catalogues, le code du serveur ou les index.

### Lecture rapide des données

- [Exemples calculés](https://raw.githubusercontent.com/wiki/qdequele/LIRA/artifacts/relevance/2026-12-24/03-diagnostic/results/cas.csv). Les rangs sont comptés à partir de 1. Une cellule de rang vide désigne un document absent des cent premiers. Une note vide désigne un document non jugé. Les fréquences et les contributions suivent l’ordre des termes affichés. Les longueurs correspondent aux termes retenus après analyse.
- [Comparaisons historiques et contrôles](https://raw.githubusercontent.com/wiki/qdequele/LIRA/artifacts/relevance/2026-12-24/03-diagnostic/results/comparaisons.csv). Pour la comparaison principale, choisir `label=native`, `queries=original`. Le modèle de référence est donné par `compared_to`. Les noms portant le suffixe `_prior` reprennent les contrôles à ensemble de candidats fixé de la première étude ou ses mesures sur tout le corpus lorsque le nom commence par `full_`.
- [Présence, proximité et scores complets](https://raw.githubusercontent.com/wiki/qdequele/LIRA/artifacts/relevance/2026-12-24/03-diagnostic/results/presence.csv), [tests de frappe](https://raw.githubusercontent.com/wiki/qdequele/LIRA/artifacts/relevance/2026-12-24/03-diagnostic/results/prefixes.csv), [contrôle Amazon](https://raw.githubusercontent.com/wiki/qdequele/LIRA/artifacts/relevance/2026-12-24/03-diagnostic/results/amazon.csv) et [autres tests indépendants](https://raw.githubusercontent.com/wiki/qdequele/LIRA/artifacts/relevance/2026-12-24/03-diagnostic/results/autres_corpus.csv). `standard` donne un poids de 0,5 aux réponses partielles contre 1 pour les exactes. `exact` ne garde que les réponses exactes. Dans les contrôles Amazon, `open` désigne la recherche sur le catalogue réuni et `judged` la restriction à la liste annotée.
- [Poids intermédiaires](https://raw.githubusercontent.com/wiki/qdequele/LIRA/artifacts/relevance/2026-12-24/03-diagnostic/results/poids.csv). Même population sur chaque ligne d’un catalogue. `partial_weight` varie de 0 à 100. Le score de chaque requête est normalisé de nouveau à chaque valeur. La série principale utilise `bm25f_all`.
- `ndcg10` est une moyenne. `wins`, `ties` et `losses` comparent les deux méthodes sur chaque requête. `lo95` et `hi95` bornent l’intervalle de l’écart avec la référence. `top1` est la fraction de requêtes avec un premier document de note positive. `recall100` correspond au rappel moyen sur les documents de note positive.

### Reproduction depuis l’archive décompressée

Utiliser Rust 1.100.1, uv, Python 3.13, curl et deux copies de travail identiques à celles du test. Le manifeste `sources.sha256` décrit les entrées LIRA et IRBench de référence. LIRA était sur `41077f6b5` avec des modifications locales. La seule révision Git ne suffit pas à garantir l’identité du code. L’étude a utilisé les outils et données déjà présents sur la machine pour le premier banc d’essai, puis de nouveaux index locaux pour les contrôles. Les sources et résultats sont isolés du dépôt de l’application.

La copie d’IRBench doit déjà contenir les corpus normalisés dans `.irbench/data` et les requêtes des scénarios dans `.irbench/scenarios`. Le script de reproduction télécharge les trois archives BEIR et le fichier de test Amazon depuis les sources répertoriées dans le protocole. Les empreintes sont vérifiées avant lecture. Les outils de compilation peuvent aussi récupérer leurs dépendances.

Depuis le dossier `03-diagnostic` de l’archive extraite, adapter les chemins dans cette commande.

```bash
LR=/chemin/absolu/lira IR=/chemin/absolu/IRBench bash replay.sh
```

Le script crée un nouveau répertoire temporaire, affiche son chemin et laisse les résultats sur place. Il compile le serveur puis travaille sur des bases neuves avec des ports locaux attribués automatiquement et la télémétrie désactivée. Prévoir plusieurs gigaoctets pour les bases, les résultats et les produits de compilation. L’ordre des ex æquo et les dépendances peuvent faire varier certaines mesures.

Les principaux contrôles sont exécutés pendant le calcul. Le script `checks.py` vérifie les empreintes des entrées, la somme des gains, pertes et égalités, les bornes des scores et le cas « including ». Le script `weights.py` recalcule la sensibilité aux égalités sur WANDS. La reproduction des premières mesures repart des données, ce qui évite d’avoir à conserver les bases temporaires.

## Essai 04

**[Premier modèle et fautes](V2-Premier-modele)** · Dossier `04-premier-modele` · [Mesures](https://raw.githubusercontent.com/wiki/qdequele/LIRA/artifacts/relevance/2026-12-24/04-premier-modele/verification.csv)

Ce contrôle dépend des compteurs et des résultats de la troisième étude. Préparer [le diagnostic](#essai-03) avant de copier les fichiers additionnels comme indiqué dans le [contrôle sur les fautes](V2-Premier-modele#fautes-de-frappe). Le protocole original se trouve dans `protocole-initial.md`.

## Essai 05

**[Trois composantes](V2-Trois-signaux)** · Dossier `05-trois-signaux` · [Mesures](https://raw.githubusercontent.com/wiki/qdequele/LIRA/artifacts/relevance/2026-12-24/05-trois-signaux/mesures.csv)

L’archive contient les calculs hors ligne et les résultats de référence. Elle ne contient ni le serveur LIRA, ni les documents des corpus, ni les vecteurs. Le répertoire IRBench local déjà préparé est requis. Les requêtes d’origine, les jugements et les documents sont identifiés par `irbench.sha256`. Les empreintes des fichiers Parquet et de leur contenu textuel sont consignées dans `code/results/verified.json`.

Environnement de calcul utilisé le 24 décembre 2026, Python 3.13.18, numpy 2.5.5, scipy 1.18.1, pyarrow 26.0.1, Rust 1.100.1 et Charabia 0.10.0. Travailler dans une copie décompressée, car les scripts réécrivent leurs résultats. `IR` doit être le chemin absolu de la copie IRBench. Le dossier `runs` contient les identifiants des réponses LIRA déjà mesurées pour la colonne témoin `lira`. Aucun de ces rangs n’alimente le calcul des trois scores.

```sh
export IR="/chemin/vers/IRBench"
export PREV="$PWD/optional-previous-trial"
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1
MANIFEST="$PWD/irbench.sha256"
(cd "$IR" && shasum -a 256 -c "$MANIFEST")
cd code
mkdir -p data results
(cd toolkit && CARGO_TARGET_DIR="$PWD/target" cargo +1.100.1 build --release --locked)
python3 common.py
python3 -c 'from counts import prepare,DATA
for ds in DATA: prepare(ds)'
python3 verify_embeddings.py
python3 mix.py
python3 check_pool.py
python3 ablate.py
python3 replicate.py
python3 examples.py
```

Le test initial a aussi vérifié l’égalité avec les métriques par requête d’une expérience antérieure pour le témoin LIRA et BM25F. Ce contrôle facultatif de `check_pool.py` s’exécute si `PREV/results` contient les fichiers de cette expérience. Toutes les mesures sont recalculées même sans eux.

Les lignes de `effects.csv` et `replication.csv` répètent chaque méthode avec des références de comparaison différentes. Filtrer sur `compared_to` avant de lire les écarts. `lex` vaut 3/5/0, `trio` 3/5/2, `equal` 1/1/1, `semantic70` 1/2/7, `no_text` 0/5/2, `no_stats` 3/0/2. Les codes à trois chiffres donnent les poids texte, statistiques, sémantique. Les colonnes `top1` et `recall100` désignent la part des premières réponses jugées au moins partiellement pertinentes et le rappel à 100.

La première moitié est appelée `test` par le découpage historique. L’autre moitié est appelée `tune`. Les requêtes TREC d’un même sujet restent ensemble. Une requête WANDS sans jugement positif est écartée sur la seconde moitié. Les variantes synthétiques de WANDS restent hors de la moyenne des originales. L’ordre du corpus départage les égalités, qui sont nombreuses pour le score texte seul.

`effects.csv` correspond au protocole initial. `candidates.csv` teste la profondeur de recherche. `sensitivity.csv` mesure le retrait d’un signal à partir de 1/2/7 après lecture du premier essai. `replication.csv` répète des configurations fixées avant le second calcul sur les autres sujets. `cases.json` donne les fiches qui apparaissent dans le top 3 d’au moins un mélange de poids entiers allant de 0 à 10 pour quatre requêtes WANDS. `expected.json` donne les 5 320 classements correspondants calculés exhaustivement. Les arrondis flottants peuvent varier selon la bibliothèque de calcul.

## Essai 06

**[Comparaison sans vecteurs](V2-Sans-vecteurs)** · Dossier `06-sans-vecteurs` · [Mesures](https://raw.githubusercontent.com/wiki/qdequele/LIRA/artifacts/relevance/2026-12-24/06-sans-vecteurs/comparaison.csv)

Le dossier `reference` contient les mesures, les identifiants retournés par le serveur officiel, ses réglages et ses métadonnées. Le répertoire `code` permet de les reproduire. Il faut une copie IRBench avec ses cinq scénarios locaux déjà préparés, Rust 1.100.1 et Python 3.13 avec numpy 2.5.5 et scipy 1.18.1. Les documents ne sont pas redistribués ici. La préparation des sources extérieures reprend les mêmes versions et les mêmes contrôles d’intégrité.

Le jeu de données Amazon provient du fichier test américain de `shuttie/esci-us-small`, révision `13a365008a1a633310a1ff58992b789fcf526b0e`. Le serveur du test est le binaire officiel macOS Apple Silicon de Meilisearch Community Edition v1.60.2. Les étapes ci-dessous s’exécutent dans un dossier de travail décompressé et isolé. Elles ne changent aucun dépôt. Le serveur écoute uniquement sur `127.0.0.1` et utilise une base temporaire dédiée. Le garder à l’écart d’une instance de production.

#### Préparer les données

```sh
export IR="/chemin/absolu/vers/IRBench"
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1
cd code
mkdir -p beir shop data results runs target/release
manifest="$PWD/manifests/irbench.sha256"
(cd "$IR" && shasum -a 256 -c "$manifest")
for name in scifact nfcorpus fiqa
do
  curl -fLsS --retry 2 -o "beir/$name.zip" "https://public.ukp.informatik.tu-darmstadt.de/thakur/BEIR/datasets/$name.zip"
done
curl -fLsS --retry 2 -o shop/test.jsonl.gz 'https://huggingface.co/datasets/shuttie/esci-us-small/resolve/13a365008a1a633310a1ff58992b789fcf526b0e/data/test.jsonl.gz'
grep -v 'target/release/' manifests/sources.sha256 | shasum -a 256 -c -
python3 load_corpora.py
shasum -a 256 -c manifests/normalized.sha256
(cd toolkit && CARGO_TARGET_DIR="$PWD/target" cargo +1.100.1 build --locked --release)
python3 lexical.py wands cqadupstack lotte-lifestyle trec-covid-abstracts esci scifact nfcorpus fiqa trec-covid
KEEP_STOP=1 python3 lexical.py wands cqadupstack lotte-lifestyle trec-covid-abstracts esci scifact nfcorpus fiqa trec-covid
```

#### Obtenir les résultats de Meilisearch

Pour recalculer les scores à partir des réponses déjà obtenues, copier les fichiers de `reference/runs` dans `code/runs`. La commande suivante s’exécute depuis `code`.

```sh
cp ../reference/runs/* runs/
```

Pour une nouvelle exécution complète, conserver un dossier `runs` vide avant de lancer les commandes ci-dessous. Le script saute les séries déjà présentes. Le nDCG est calculé uniquement sur les listes de documents retournés. Le départage des documents à égalité peut varier avec l’ordre d’insertion.

```sh
curl -fLsS --retry 2 -o target/release/meilisearch 'https://github.com/meilisearch/meilisearch/releases/download/v1.60.2/meilisearch-macos-apple-silicon'
shasum -a 256 -c manifests/sources.sha256
chmod 700 target/release/meilisearch
python3 release.py wands cqadupstack lotte-lifestyle trec-covid-abstracts
DATABASE=small python3 release.py scifact nfcorpus esci fiqa
DATABASE=extended python3 release.py trec-covid
```

#### Mesurer et vérifier

```sh
python3 judge.py
python3 check.py
python3 diagnostic.py
```

`results/metrics.csv` contient les résultats par corpus, méthode, type de requête et ensemble de test. L’écart est calculé dans le sens Text + Statistics moins la méthode de la ligne. Les colonnes `wins`, `ties` et `losses` décrivent les variations de nDCG@10 par requête. Une égalité sur cette mesure ne signifie pas que les deux listes sont identiques. Les colonnes `lo95` et `hi95` bornent l’intervalle bootstrap de la différence. `hit1` indique la part des premières réponses jugées positives. `exact1` mesure les produits notés 2 au premier rang.

`results/ablation.csv` évalue le rôle de chaque terme du score après le premier essai. La référence y est BM25F. `results/metrics_checks.csv` contient une seconde implémentation du calcul de nDCG et, dans l’archive de référence, un contrôle avec les anciennes mesures locales. Ces derniers contrôles sont facultatifs. Les variables `MIX`, `DIAG` et `PREV` restent absentes lorsqu’on ne possède pas ces études. Les fichiers `.jsonl.gz` conservent les scores par requête.

## Essai 07

**[Catégories déduites](V2-Categories)** · Dossier `07-categories` · [Mesures](https://raw.githubusercontent.com/wiki/qdequele/LIRA/artifacts/relevance/2026-12-24/07-categories/scores.csv)

Relancer la simulation depuis le dossier `07-categories` de l’archive extraite. Prévoir Python 3.13 avec numpy 2.5.5, scipy 1.18.1 et pyarrow 26.0.1, Rust 1.100.1 et la copie IRBench avec WANDS et les vecteurs locaux `bge-small-en-v1.5` déjà préparés. Les vecteurs ont 384 dimensions. Le fichier `reference/verified.json` donne les empreintes des contenus et des deux fichiers Parquet utilisés.

```sh
export IR="/chemin/absolu/vers/IRBench"
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1
cd code
mkdir -p data results
(cd toolkit && CARGO_TARGET_DIR="$PWD/target" cargo +1.100.1 build --locked --release --jobs 1)
python3 common.py wands
python3 -c 'from counts import prepare
from verify_embeddings import verify
import json
prepare("wands")
json.dump(verify("wands"),open("results/verified.json","w"),indent=2)'
python3 affinity.py
python3 measure.py
```

Le calcul compare les identifiants des 100 premiers résultats lexicaux avec ceux de l’essai précédent. Les quatre métriques des classements de départ peuvent aussi être vérifiées sur les historiques locaux en définissant la variable `MIX` vers le dossier de l’étude précédente. En l’absence de cette variable, le second contrôle du nDCG à partir des identifiants et des jugements est toujours exécuté.

Dans les tableaux CSV, `lex` désigne le mélange 3/5/0 et `hybrid` le mélange 3/5/2. Le suffixe `_vote` désigne la classe majoritaire des dix premiers résultats lexicaux. Le suffixe `_boost` désigne un bonus de 10 % sur la classe sémantique. Le suffixe `_filter` impose cette classe. Le préfixe `safe_` des variantes désigne la condition sur l’écart entre les deux meilleures classes, sans garantie de décision correcte. Le suffixe `_agreement` se rapporte au contrôle exploratoire d’accord entre les deux approches.

Le fichier `reference/scores.csv` porte sur le nDCG@10 avec intervalles appariés par rapport au classement de départ, la proportion de réponses exactes et positives en première position, les rappels à 100 et à 10 et les changements dans la liste. Une égalité de nDCG est compatible avec un changement d’identifiants. `reference/paired.csv` compare directement deux variantes. `reference/coverage.csv` décrit les pertes liées à la contrainte obligatoire. `reference/by-query.csv` permet de rechercher une requête. Le contenu de `reference/tasks.jsonl` permet de vérifier les premiers résultats. Le contrôle d’accord est calculé dans `measure.py` à partir des séries déjà mesurées.
