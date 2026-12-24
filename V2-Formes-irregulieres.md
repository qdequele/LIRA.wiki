# Ajouter les formes irrégulières au stemming de LIRA

[Revue V2](Meilisearch-V2) · [Sept études](V2-Pertinence) · [Mesures CSV](https://raw.githubusercontent.com/wiki/qdequele/LIRA/artifacts/relevance/2026-12-24/01-formes-irregulieres/synthese.csv) · [Reproduction](V2-Reproduction#essai-01)

> Microbenchmark du 23 décembre 2026. Le surcoût mesuré porte sur la production de variantes en mémoire. La latence du serveur et la pertinence restent à mesurer.

Étude locale du 23 décembre 2026 · LIRA `41077f6b5` · aucune modification du moteur

## Recommandation

Compiler par langue les formes irrégulières que Snowball ne couvre pas. Consulter cette table à partir du mot complet normalisé, dans les deux sens, et vérifier que chaque variante proposée existe dans le vocabulaire de l’index. Conserver les variantes et la priorité du mot exact. S’il reste de la place sous le plafond de variantes, ajouter au plus deux formes sans relancer le stemming dessus.

Une telle table assure une lemmatisation lexicale partielle. Elle ne déduit pas le sens d’un mot d’après son contexte. Je laisserais de côté les cas comme « suis », qui peut venir d’« être » ou de « suivre ».

Le [point d’insertion dans milli](https://github.com/qdequele/LIRA/blob/41077f6b53262b100b45ab658d93e015d902735f/crates/milli/src/search/new/query_term/compute_derivations.rs#L318-L349) écarte aujourd’hui le dernier mot s’il est absent de l’index. Il faut permettre au lexique de reconnaître une forme complète telle que `children` si l’index ne contient que `child`, tout en laissant `childr` à l’autocomplétion. Conserver les exclusions des mots exacts et des attributs, ainsi que les règles de langue. Le test de coût ci-dessous traite tous les mots comme complets.

## Ce que couvre déjà le français

Test direct de Snowball en français sur des chaînes fournies au stemmer. Aucun passage par la tokenisation ni la tolérance aux fautes du serveur. Deux racines différentes ne suffisent donc pas à conclure qu’une recherche réelle échoue.

| Formes | Racines obtenues | Décision proposée |
|---|---|---|
| chevaux / cheval | cheval / cheval | Laisser faire Snowball |
| travaux / travail | traval / travail | Relier ces deux formes |
| vitraux / vitrail | vitral / vitrail | Relier ces deux formes |
| yeux / œil | yeux / œil | Relier les formes après normalisation |

[Sortie complète en français](https://raw.githubusercontent.com/wiki/qdequele/LIRA/artifacts/relevance/2026-12-24/01-formes-irregulieres/francais.txt) · [Programme de vérification](https://raw.githubusercontent.com/wiki/qdequele/LIRA/artifacts/relevance/2026-12-24/01-formes-irregulieres/src/bin/formes_fr.rs)

## Coût de production des variantes

Le tableau donne la médiane des écarts appariés par lot, avec comme référence Snowball et le dictionnaire des racines en mémoire. Chaque mesure divise le temps d’un lot par son nombre d’occurrences. Le pourcentage exprime le surcoût de cette seule opération.

| Corpus anglais | Occurrences avec variante supplémentaire | Surcoût sur tout le corpus | Surcoût sur les seules occurrences enrichies |
|---|---:|---:|---:|
| WANDS | 13 / 1 553 (0,84 %) | +5,12 ns (+0,97 %) | +78,05 ns (+17,84 %) |
| CQADupStack | 112 / 12 236 (0,92 %) | +6,75 ns (+1,07 %) | +92,91 ns (+19,92 %) |

Les lots enrichis répètent un très petit ensemble de mots. Les caches sont chauds. Les écarts de quelques nanosecondes restent sensibles au bruit de la machine. Un lexique plus grand ou plusieurs langues actives peuvent donner d’autres résultats.

Les liens directs ont conservé toutes les variantes du témoin sur ces vocabulaires et requêtes. Les occurrences de variantes sont passées de 2 793 à 2 806 sur WANDS et de 39 028 à 39 178 sur CQADupStack, sans évaluation de leur pertinence. Le maximum par terme était de 13 et 15 respectivement, sous le plafond par défaut de 50.

Injecter ces liens sous la racine Snowball dans le dictionnaire de l’index avait un surcoût plus faible sur le lot complet (+0,17 % et +0,24 %). En revanche, la requête `these` gagnait `thesis` via `theses`, et `live` gagnait `life` via `lives`. La table par forme exacte évite cette propagation. Elle ne résout pas l’ambiguïté d’une entrée du lexique elle-même.

## Méthode et limites

- Apple M6, Rust 1.100.1, mode release, un seul fil d’exécution, machine partagée. Programme isolé utilisant `rust-stemmers 1.2.0` et `fst 0.4.7`. Les données proviennent des copies locales d’IRBench, avec 42 994 produits et 89 008 questions, soit 54 200 et 87 710 mots distincts.
- Extraction simplifiée des suites `[a-z0-9]+` après passage en minuscules. Seuls les mots alphabétiques de trois caractères ou plus ont été gardés. Les occurrences des mots des requêtes sont conservées.
- 64 paires anglaises choisies à la main (118 formes distinctes), lookup par `match` Rust puis test d’appartenance au dictionnaire des mots en mémoire. Les paires incluent des ambiguïtés pour éprouver la propagation. Ce lexique d’essai reste à valider avant tout usage produit.
- Trois exécutions. Par corpus et segment, trois tours de chauffe puis 18 tours mesurés par exécution, les six ordres possibles des trois méthodes alternant à chaque tour. Les médianes réunissent 54 comparaisons par segment. Chaque lot répète ses mots jusqu’à environ 48 000 occurrences.
- Le test inclut le calcul de la racine, le parcours du dictionnaire en mémoire, la collecte et la déduplication des variantes. Il exclut Charabia, ZeroDB, la lecture des listes de documents, le classement, les filtres et HTTP. Les résultats ne mesurent ni le gain de pertinence, ni la latence de LIRA, ni son débit.

## Vérification avant activation

Comparer le même binaire avec le stemming seul puis avec les irréguliers. Suivre la latence p95 et p99, le débit à charge égale, le rappel à 100 résultats et la pertinence des dix premiers résultats. Isoler les requêtes enrichies, les préfixes incomplets, les termes ambigus et les variantes très fréquentes. Ajouter un corpus français jugé. Une variante supplémentaire qui apparaît dans beaucoup de documents peut coûter davantage que toute la consultation du lexique.

[Source du microbenchmark](https://raw.githubusercontent.com/wiki/qdequele/LIRA/artifacts/relevance/2026-12-24/01-formes-irregulieres/src/main.rs) · [Mesures 1](https://raw.githubusercontent.com/wiki/qdequele/LIRA/artifacts/relevance/2026-12-24/01-formes-irregulieres/report.txt) · [Mesures 2](https://raw.githubusercontent.com/wiki/qdequele/LIRA/artifacts/relevance/2026-12-24/01-formes-irregulieres/report2.txt) · [Mesures 3](https://raw.githubusercontent.com/wiki/qdequele/LIRA/artifacts/relevance/2026-12-24/01-formes-irregulieres/report3.txt) · [Agrégation](https://raw.githubusercontent.com/wiki/qdequele/LIRA/artifacts/relevance/2026-12-24/01-formes-irregulieres/aggregate.py) · [Résultats au format CSV](https://raw.githubusercontent.com/wiki/qdequele/LIRA/artifacts/relevance/2026-12-24/01-formes-irregulieres/synthese.csv)

Après extraction, dans le dossier `01-formes-irregulieres`, pour recalculer la synthèse, utiliser `python3 aggregate.py`. Pour répéter une exécution avec les listes de mots déjà extraites, utiliser `cargo run --release --locked --offline --bin lexical_lookup_cost`.

---

[Toutes les études](V2-Pertinence) · [TF-IDF et BM25](V2-BM25) →
