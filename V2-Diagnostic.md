# Pourquoi BM25 gagne parfois, et où LIRA le dépasse

[Revue V2](Meilisearch-V2) · [Sept études](V2-Pertinence) · [Mesures CSV](https://raw.githubusercontent.com/wiki/qdequele/LIRA/artifacts/relevance/2026-12-24/03-diagnostic/results/eligibilite.csv) · [Reproduction](V2-Reproduction#essai-03)

> Diagnostic des 23 et 24 décembre 2026. Les contrôles distinguent les documents absents de la sélection, les erreurs de classement et les effets du barème.

**23 et 24 décembre 2026 · Étude de pertinence hors ligne**
[Protocole, formules et limites](V2-Diagnostic#protocole) · [Requêtes détaillées](https://raw.githubusercontent.com/wiki/qdequele/LIRA/artifacts/relevance/2026-12-24/03-diagnostic/results/cas.csv) · [Mesures et reproduction](https://raw.githubusercontent.com/wiki/qdequele/LIRA/artifacts/relevance/2026-12-24/lira-pertinence-2026-12-24.zip)

**Sur les textes longs, la rareté et la concentration des mots aident BM25 à repérer les réponses centrées sur la question. Sur un catalogue, une part importante de son avantage vient de sa capacité à proposer des alternatives.** Pour répondre exactement à la demande, le classement actuel de LIRA fait déjà mieux que BM25 simple sur les deux échantillons de produits. Le meilleur compromis observé combine les statistiques du texte et les signaux du moteur.

Les comparaisons portent sur le fork LIRA 1.60.0 avec le profil de recherche IRBench indiqué dans le protocole. Les autres classements sont des simulations hors du moteur. Les résultats ne mesurent ni la vitesse ni la taille d’index. Ils ne décrivent pas toutes les installations de Meilisearch.

## 1. Huit mots présents peuvent cacher une mauvaise réponse

Un internaute demande « how far in advance can you book qantas flights? ». Le premier résultat de LIRA explique la tarification aérienne. Le huitième donne directement le délai de réservation recherché. Le huitième est marqué pertinent dans LoTTE. Le premier n’a pas de jugement.

| Même requête, mêmes 100 candidats | Article sur les tarifs | Réponse sur le délai |
|---|---:|---:|
| Longueur après analyse | 2 455 termes | 141 termes |
| Occurrences de « Qantas » | 1 | 6 |
| Occurrences de « you » | 37 | 0 |
| Rang LIRA | 1 | 8 |
| Rang avec rareté et répétitions plafonnées | 1 | 5 |
| Rang en ajoutant la correction de longueur de BM25 | 52 | **1** |

« Qantas » se trouve dans 184 des 119 461 documents du corpus. « You » apparaît dans 88 853. Voir « Qantas » six fois dans un texte court est une indication forte de son sujet. Voir « you » 37 fois dans un texte long renseigne peu.

BM25 évalue chaque terme avec trois informations. La rareté dans le corpus, ou IDF, distingue les termes qui identifient le sujet. La fréquence dans le document, ou TF, compte les répétitions avec un rendement décroissant. La longueur corrige le fait qu’une longue page a davantage d’occasions de contenir chaque mot. Dans cet exemple, « Qantas » apporte à lui seul 11,38 points à la réponse directe contre 0,64 à l’article. Le score total passe à 23,36 contre 10,27. On compare ces scores uniquement pour cette requête. [Détail des contributions](https://raw.githubusercontent.com/wiki/qdequele/LIRA/artifacts/relevance/2026-12-24/03-diagnostic/results/cas.csv) · [Principes de BM25 et BM25F](https://www.khoury.northeastern.edu/home/vip/teach/IRcourse/IR_surveys/robertson_foundations.pdf#page=33)

**La correction de longueur explique une partie mesurable du gain.** En gardant exactement les mêmes 100 candidats sur les 330 questions de LoTTE, LIRA obtient 0,276, la rareté seule 0,309, la rareté avec répétitions plafonnées 0,330 et la version avec correction de longueur 0,409. Ce dernier changement ne touche ni à la sélection des candidats ni aux autres paramètres de la formule.

## 2. Un seul mot peut exclure le bon produit

La requête `king adjustable bed including mattress` cherche un lit réglable avec son matelas. Dans le catalogue WANDS, `including` figure dans 899 fiches, `king` dans 1 561, `mattress` dans 2 493, `adjustable` dans 3 795 et `bed` dans 4 911.

J’ai vérifié que **les 899 résultats renvoyés par LIRA sont exactement les 899 fiches qui contiennent « including »**. Un ensemble lit et matelas Lucid, jugé exact, contient les quatre mots produits. Il est absent de la recherche complète, même quand le filtre de recherche autorise uniquement sa fiche. En retirant seulement « including », il passe deuxième. Il est dixième pour BM25, deuxième pour BM25F et quatrième pour la combinaison. Désactiver les fautes ou rétablir l’ordre par défaut des règles de classement conserve l’exclusion.

Cette différence vient de la constitution de la liste de départ. Dans ce fork, [la stratégie par défaut](https://github.com/qdequele/LIRA/blob/41077f6b53262b100b45ab658d93e015d902735f/crates/meilisearch/src/search/mod.rs#L1204-L1215) s’appelle `frequency`. Le moteur [calcule combien de documents correspondent à chaque terme](https://github.com/qdequele/LIRA/blob/41077f6b53262b100b45ab658d93e015d902735f/crates/milli/src/search/new/query_graph.rs#L303-L344), variantes comprises, et décide quels termes relâcher. Pour une requête ordinaire sans contrainte explicite, [le dernier groupe est conservé](https://github.com/qdequele/LIRA/blob/41077f6b53262b100b45ab658d93e015d902735f/crates/milli/src/search/new/query_graph.rs#L396-L405). Cette sélection [précède le classement](https://github.com/qdequele/LIRA/blob/41077f6b53262b100b45ab658d93e015d902735f/crates/milli/src/search/new/mod.rs#L995-L1027). Dans notre comparaison, la recherche statistique considère toute fiche qui contient au moins un terme exact. BM25 ajoute des points à chaque correspondance. Plusieurs indices forts peuvent donc compenser l’absence du terme rare. La sélection large est un choix de recherche distinct de la formule BM25.

J’ai pris pour chaque requête l’union des 100 premiers de chaque méthode. Un filtre limité à ces 200 identifiants au plus permet de demander tous les résultats à LIRA, avec une limite de 220. Une requête vide a retrouvé tous les identifiants autorisés à chaque fois. Avec la vraie requête, voici les couples requête–document jugés positifs dans les dix premiers de BM25F qui manquaient dans les 100 premiers de LIRA.

| Corpus | Absents des 100 premiers | Toujours absents après filtrage |
|---|---:|---:|
| WANDS | 598 | 454 |
| CQADupStack | 113 | 99 |
| LoTTE Lifestyle | 58 | 35 |
| TREC-COVID Abstracts | 109 | 60 |
| **Ensemble** | **878** | **648** |

Dans l’autre sens, 273 couples positifs des dix premiers de LIRA manquent aux 100 premiers de BM25F. Il y a donc une raison de conserver les deux façons de trouver des résultats. Les 648 absences ne démontrent pas toutes la même cause. La vérification établit que descendre simplement plus bas dans une petite liste ne suffit pas. [Mesures et contrôle des changements d’ordre](https://raw.githubusercontent.com/wiki/qdequele/LIRA/artifacts/relevance/2026-12-24/03-diagnostic/results/eligibilite.csv)

## 3. Le résultat dépend de la promesse faite à l’utilisateur

Le nDCG@10 récompense les documents pertinents placés haut parmi les dix premiers. Il vaut 1 quand on fait aussi bien que le meilleur classement possible avec les jugements disponibles. Un score de 0,75 ne signifie pas que 75 % des documents sont corrects.

Dans [WANDS](https://github.com/wayfair/WANDS), une réponse est exacte, partielle ou hors sujet. Le barème initial accorde 2 points à une réponse exacte et 1 à une réponse partielle. Pour la recherche Amazon, on a donné 2 points à une correspondance exacte et 1 à un substitut. Dans le test strict, seule une réponse jugée exacte reçoit un point. Ici « exacte » désigne le jugement sur le produit, indépendamment de la règle technique `exactness`.

| Même échantillon et mêmes listes, barème différent | LIRA | BM25 | BM25F | Combinaison |
|---|---:|---:|---:|---:|
| WANDS, 187 avec une réponse exacte, barème initial | 0,688 | 0,700 | 0,755 | **0,777** |
| WANDS, les mêmes 187, réponses exactes seules | 0,641 | 0,583 | 0,640 | **0,673** |
| Amazon, 2 000, barème initial | 0,728 | 0,717 | 0,736 | **0,755** |
| Amazon, les mêmes 2 000, réponses exactes seules | 0,746 | 0,723 | 0,744 | **0,765** |

Sur WANDS, les 53 autres requêtes de test n’ont **aucune** réponse notée exacte. Elles représentent 22 % des requêtes et expliquent **58 % de l’écart moyen entre BM25F et LIRA** au barème initial. Sur ces seules requêtes, LIRA atteint 0,314 et BM25F 0,633. Pour `nectar queen mattress`, les 99 produits évalués sont tous partiels. BM25F peut obtenir 1 en renvoyant dix matelas de substitution. Cela ne prouve en rien qu’il a reconnu la marque Nectar. BM25 simple place même une mangeoire à colibris en tête, car « nectar » est très rare. [Sensibilité du score au barème](https://raw.githubusercontent.com/wiki/qdequele/LIRA/artifacts/relevance/2026-12-24/03-diagnostic/results/poids.csv) · [Comparaison sur WANDS](https://raw.githubusercontent.com/wiki/qdequele/LIRA/artifacts/relevance/2026-12-24/03-diagnostic/results/produits_sensibilite.csv)

**Au premier rang**, la combinaison passe de 125 à 132 produits exacts sur 187 pour WANDS et de 1 666 à 1 683 sur 2 000 pour Amazon. Sur Amazon, elle corrige 116 premières places et en perd 99. Le gain moyen sur dix résultats est mieux établi que la progression au premier rang. Les produits non jugés comptent pour zéro, ce qui peut pénaliser des réponses valables. [Bilans par position](https://raw.githubusercontent.com/wiki/qdequele/LIRA/artifacts/relevance/2026-12-24/03-diagnostic/results/premiere_position.csv) · [Contrôle Amazon avec et sans restriction aux produits évalués](https://raw.githubusercontent.com/wiki/qdequele/LIRA/artifacts/relevance/2026-12-24/03-diagnostic/results/amazon.csv)

## 4. Quand faire confiance à Meilisearch

Sur `king size bed`, BM25F classe en premier un cadre réglable jugé hors sujet. Le lit jugé exact arrive juste derrière, 14,69 points contre 14,82. LIRA trouve les trois termes dans le titre du lit, le place en tête et classe le cadre onzième. Le score statistique seul est presque à égalité. Un petit bonus de rang remet le bon lit en tête.

Sur `brush nickel faucet bathroom`, le profil testé place une colonne de douche avant un robinet de salle de bains. Les quatre mots correspondent selon LIRA, dont « Faucets » pour « faucet » dans la première fiche. Le profil de ce catalogue examine la priorité du champ avant les fautes. Le robinet exact est cinquième avec LIRA et premier avec BM25F et la combinaison. Une bonne correspondance dans un champ ne devrait pas toujours déterminer tout le classement.

Les règles successives de LIRA départagent les groupes encore à égalité. Ajouter un signal à la toute fin lui laisse très peu de décisions. Sur 1 493 requêtes, un départage BM25F final atteint 0,320 contre 0,319 pour LIRA. Un reclassement des 100 premiers atteint 0,373. Repartir du corpus entier change encore le résultat.

| nDCG@10, requêtes d’origine | Produits | Questions similaires | Réponses longues | Résumés scientifiques | Par requête |
|---|---:|---:|---:|---:|---:|
| LIRA | 0,606 | 0,252 | 0,276 | 0,410 | 0,319 |
| BM25 sur les 100 premiers de LIRA | 0,592 | 0,276 | 0,409 | 0,480 | 0,363 |
| BM25F sur les 100 premiers de LIRA | 0,623 | 0,283 | 0,409 | 0,497 | 0,373 |
| BM25 sur le corpus | 0,673 | 0,309 | 0,437 | 0,598 | 0,405 |
| BM25F sur le corpus | 0,728 | 0,316 | 0,437 | **0,619** | 0,419 |
| Fusion symétrique des rangs | 0,687 | 0,301 | 0,406 | 0,522 | 0,394 |
| BM25F avec petit bonus de rang | 0,742 | 0,321 | **0,443** | 0,608 | 0,426 |
| BM25F, rang et paires de mots | 0,747 | **0,324** | **0,443** | 0,610 | **0,428** |
| Présence par champ, rang et paires | **0,754** | 0,311 | 0,314 | 0,546 | 0,391 |

La pondération des champs de BM25F favorise le nom ou le titre. Dans la combinaison principale, la première place de LIRA apporte au maximum 0,10 au score statistique ramené entre 0 et 1. La présence de termes voisins dans le même ordre ajoute jusqu’à 0,10 de plus. Le dernier mot reçoit une recherche par préfixe de secours si sa forme entière est absente. La [méthode](V2-Diagnostic#protocole) sépare les variantes. La fusion symétrique proposée lors du premier essai perd 0,026 point face à BM25F sur l’ensemble des requêtes d’origine. Je privilégierais le bonus borné pour la suite. Le score agrégé donne le même poids à chaque requête et 58 % des requêtes proviennent de CQADupStack. Les résumés scientifiques restent un contre-exemple à une amélioration universelle.

La version légère s’appuie sur la présence par champ sans compter les répétitions. Son avantage sur WANDS se réduit sur Amazon, où elle atteint 0,741 contre 0,736 pour BM25F. L’intervalle à 95 % de cette différence va de −0,0003 à +0,0103. Je ne la choisirais pas comme modèle universel, surtout au vu des réponses longues. [Variantes détaillées](https://raw.githubusercontent.com/wiki/qdequele/LIRA/artifacts/relevance/2026-12-24/03-diagnostic/results/presence.csv)

## 5. Ce que je préparerais pour la V2

1. **Donner une seconde chance aux bons candidats.** Sur les requêtes libres, autoriser plusieurs termes informatifs à compenser l’absence d’un terme ordinaire. Appliquer les permissions, filtres, exclusions et contraintes explicites à toutes les sélections. Une marque, une référence ou une expression que l’application déclare obligatoire reste obligatoire.
2. **Faire intervenir les statistiques avant que les règles aient tout décidé.** Tester d’abord la présence par champ et les paires de mots avec [les index disponibles](https://github.com/qdequele/LIRA/blob/41077f6b53262b100b45ab658d93e015d902735f/crates/milli/src/index.rs#L157-L193), puis mesurer l’intérêt de compteurs et longueurs pour le texte long. Les [réglages d’indexation](https://github.com/qdequele/LIRA/blob/41077f6b53262b100b45ab658d93e015d902735f/crates/milli/src/word_attribute_index.rs#L29-L44) conditionnent la disponibilité des listes par champ. La simulation ne garantit ni le coût ni une équivalence exacte avec ces données.
3. **Distinguer la frappe d’une recherche validée.** Dans `kitchen storage she`, « she » existe dans 37 fiches, mais le mot visé est « shelves ». Sur 237 préfixes synthétiques WANDS, LIRA obtient 0,571 et 180 premières réponses positives. Une extension uniquement en l’absence du mot entier donne 0,563 et 140. Traiter le dernier terme admissible comme préfixe, même quand le mot existe, donne **0,673 et 189**. La même modification sur les requêtes d’origine fait passer la combinaison de 0,747 à 0,734. [Essais de frappe](https://raw.githubusercontent.com/wiki/qdequele/LIRA/artifacts/relevance/2026-12-24/03-diagnostic/results/prefixes.csv)
4. **Décider avec deux objectifs séparés.** Pour la recherche d’un article précis, suivre la première réponse exacte et les erreurs sur marque, modèle, taille et référence. Pour la découverte, suivre aussi la qualité des alternatives et le rappel. Sur `foutains with brick look`, LIRA corrige la faute et place une fontaine jugée exacte en tête. La combinaison principale favorise un carrelage en brique non évalué. Il reste du travail sur les fautes et les contraintes.
5. **Garder ce mode en évaluation.** Avant de modifier le comportement par défaut, rejouer de vraies sessions de frappe et des requêtes françaises, mesurer la latence p50/p95/p99, le débit en charge mixte, le débit d’indexation et la taille sur disque. Un essai hors ligne avec deux listes complètes ne donne aucune garantie de performance.

Les paramètres testés, contrôles indépendants, limites et données nécessaires pour reproduire les calculs figurent dans [le protocole](V2-Diagnostic#protocole).

## Protocole

[Retour au diagnostic](V2-Diagnostic) · [Instructions de reproduction](V2-Reproduction#essai-03)

Les expériences des 23 et 24 décembre 2026 comparent un serveur LIRA réel à des classements hors ligne. Les données, l’analyse, les décisions de paramétrage et les limites de chaque série sont indiquées ci-dessous. Aucune modification du moteur ou de la configuration d’une instance existante. Les index d’essai étaient isolés.

### Sources et échantillons

- LIRA 1.60.0, base Git `41077f6b5` avec les changements de la copie de travail. IRBench `4a9ed02`. Les empreintes de 669 fichiers d’entrée concordent entre les deux études, y compris les sources Rust des crates, les manifestes principaux et les données de référence. LIRA est compilé avec `--no-default-features`. Cette compilation sert à examiner l’ordre des résultats.
- Données locales IRBench. WANDS contient 42 994 produits, CQADupStack 89 008 questions, LoTTE Lifestyle 119 461 documents et TREC-COVID Abstracts 129 179. Total de 380 642 documents. La division par hachage du sujet est celle d’IRBench. Les variantes d’un même sujet restent dans la même moitié. 1 493 requêtes pour les réglages et 1 493 pour le test, dont 240, 873, 330 et 50 respectivement dans les quatre corpus. TREC comprend deux formulations pour chacun de 25 sujets test. Une requête WANDS sans jugement positif côté réglage est exclue. Les résultats d’ensemble de ce premier test étaient connus au démarrage du diagnostic. Les extensions sont exploratoires.
- Corpus indépendants [BEIR](https://github.com/beir-cellar/beir). Les partitions publiées de test de SciFact, NFCorpus et FiQA couvrent respectivement 5 183, 3 633 et 57 638 documents pour 300, 323 et 648 requêtes. Les archives ont été vérifiées avec les empreintes des auteurs. Évaluation de la prime de rang seule, fixée avant de lire les résultats. Pas de réglage par corpus.
- Second catalogue. Le [jeu Amazon ESCI](https://github.com/amazon-science/esci-data) a été lu depuis le [sous-ensemble américain de shuttie](https://huggingface.co/datasets/shuttie/esci-us-small/tree/13a365008a1a633310a1ff58992b789fcf526b0e). Malgré le nom de l’archive, son champ `small_version` vaut 0. Le fichier test contient 13 502 identifiants de requêtes. On classe les identifiants par SHA-256 de `lira-esci:` suivi de l’identifiant et on prend les 2 000 premiers. Le fichier contient 4 812 lignes joignant un produit d’une autre région à une requête américaine. Après sélection des fiches US et dédoublonnage par ASIN, 35 482 produits et 36 370 jugements subsistent pour notre échantillon. Tous les sujets retenus ont au moins un E. Les produits sont ordonnés par SHA-256 de l’ASIN. Le catalogue est l’union des candidats annotés pour les 2 000 recherches, ce qui facilite la tâche par rapport au catalogue Amazon réel.
- Le test Amazon est indépendant des décisions prises à partir de WANDS. On compare la recherche dans tout le catalogue et, séparément, la recherche restreinte par identifiants aux produits annotés pour la requête. Dans ce dernier cas, une réponse non retrouvée ne rapporte aucun point. Le calcul de la rareté utilise toujours le catalogue entier. Ce protocole diffère du classement officiel Amazon et ne mesure aucune conversion commerciale.

### Comparabilité des méthodes

LIRA utilise la stratégie `frequency`, sans stemming pour le test principal et avec les 33 mots vides anglais du profil de référence. Sur WANDS, Amazon et TREC, la règle de priorité des champs précède les fautes. Sur WANDS et Amazon, les seuils de faute sont 3 et 6 caractères. Les autres corpus utilisent l’ordre et la tolérance par défaut du fork. Les attributs sont le nom, la classe, la catégorie, les caractéristiques et la description pour WANDS. Pour Amazon, il s’agit du titre, de la marque, de la couleur, des points clés et de la description. Les autres jeux possèdent un titre et un texte, ou un texte uniquement.

Dans le calcul externe, le programme Rust emploie Charabia 0.10.0, sans fonctions optionnelles. Il retient les dix premières positions utiles avant dédoublonnage des termes et ignore les répétitions dans la requête pour le score statistique. La longueur compte les termes après retrait des mots vides. Les requêtes d’origine peuvent déjà contenir des fautes. BM25 et BM25F de référence travaillent sur les mots entiers, sans approximation ni préfixe. LIRA emploie son analyse habituelle, ses préfixes et ses dérivations. Il ne faut donc pas attribuer toutes les différences observées à la formule de score.

#### Calcul des scores

Pour un terme présent dans `df` des `N` documents, on utilise `IDF = ln(1 + (N − df + 0,5) / (df + 0,5))`. La longueur relative vaut `L = 0,25 + 0,75 × longueur / longueur moyenne`. Le facteur 2,2 est constant sur une requête. Il ne change pas le classement. Les paramètres reprennent [l’IDF et les valeurs usuelles de Lucene](https://lucene.apache.org/core/9_12_1/core/org/apache/lucene/search/similarities/BM25Similarity.html), avec les longueurs exactes de notre analyse.

- **BM25** additionne pour chaque terme `IDF × 2,2 × TF / (TF + 1,2 × L)`, où TF compte les occurrences dans le document. Le contrôle sans longueur remplace L par 1.
- **BM25F** calcule les longueurs relatives par champ. On additionne les contributions `poids × TF du champ / L du champ` pour obtenir V. Chaque terme apporte `IDF × 2,2 × V / (1,2 + V)`. Le nom ou titre vaut 3, les autres champs 1, et un champ unique vaut 1. La rareté reste calculée par document. C’est une variante du modèle [Robertson et Zaragoza, section 3.6](https://www.khoury.northeastern.edu/home/vip/teach/IRcourse/IR_surveys/robertson_foundations.pdf#page=33). Le poids 3 est un choix de l’étude. Il ne représente ni un paramètre universel ni un défaut de Meilisearch.
- **Présence par champ** conserve cette transformation, avec V égal à la somme des poids des champs contenant le mot. Un mot présent six fois dans le même champ compte une fois. La longueur est ignorée. Avec un champ unique, cela revient à additionner les IDF.
- **Reclassement à sélection constante** réordonne les 100 ou 1 000 premiers résultats de LIRA. En cas d’égalité on garde leur ordre. Le départage final regroupe les résultats dont les scores de règles publiés sont identiques. Il simule un départage et ne reproduit pas toute l’exécution interne.
- **Recherche indépendante** autorise tout document contenant au moins un terme de la requête. On choisit les 100 meilleurs scores strictement positifs. Les ex æquo suivent l’ordre des documents dans le corpus. Un contrôle calcule l’espérance sous permutation uniforme des égalités. Sur WANDS, la version légère avec paires et rang passe de 0,7535 à 0,7527, la version BM25F de 0,74695 à 0,74695 après arrondi. [Détails](https://raw.githubusercontent.com/wiki/qdequele/LIRA/artifacts/relevance/2026-12-24/03-diagnostic/results/egalites.csv)

#### Pourquoi le bonus est borné

La [fusion réciproque des rangs](https://cormack.uwaterloo.ca/cormack/cormacksigir09-rrf.pdf) donne un poids identique aux deux listes dans le premier essai, avec `k = 10`. Le résultat inférieur à BM25F sur les requêtes initiales justifie un contrôle plus discret. La nouvelle formule ramène le score statistique à son maximum sur la requête, puis ajoute `w × (k + 1) / (k + rang LIRA)` pour les 100 premiers natifs. La première place reçoit 0,10, la cinquième 0,06 et la 55ᵉ 0,01. Absence de la liste native, bonus nul.

Les 50 réglages du [tableau de sélection](https://raw.githubusercontent.com/wiki/qdequele/LIRA/artifacts/relevance/2026-12-24/03-diagnostic/results/grid.json) couvrent k valant 1, 5, 10, 20 ou 50 et dix intensités de 0 à 2. La moyenne non pondérée des quatre scores de réglage sur les requêtes d’origine détermine k = 5 et w = 0,10. Le test et les variantes ne servent pas à choisir ces deux paramètres. La proximité supplémentaire utilise la même amplitude par choix exploratoire.

| Nom dans les mesures | Définition |
|---|---|
| `lira` | Ordre du serveur |
| `bm25f` | BM25F sur le corpus entier, sans préfixes |
| `rerank` | BM25F sur les 100 premiers de LIRA |
| `rrf` | Fusion symétrique des deux listes |
| `bonus` | Union des deux top 100, score normalisé BM25F nul hors de son top 100, plus prime de rang LIRA |
| `bm25f_rank` | Même principe avec le vrai score statistique de chaque document, y compris hors du top 100 statistique |
| `bm25f_all` | Score complet, préfixe de secours si le dernier mot n’existe pas, prime de rang et prime de paires adjacentes |
| `light_all` | Même combinaison avec présence par champ |
| `bm25f_last`, `light_last` | Variante de frappe, dernier terme admissible traité comme préfixe même si le mot existe |
| `_last_pin` | Variante de frappe en réservant la première place au premier résultat de LIRA, quand il existe |

La prime de proximité est égale à 0,10 multiplié par la proportion de paires distinctes de mots consécutifs de la requête présentes dans le même ordre et côte à côte dans un champ. Une paire ne traverse ni frontière de champ ni mot vide dans la requête. On utilise les formes littérales, sans récompenser une paire seulement approchée. Les listes sont reconstruites hors ligne. Les positions, la ponctuation et la gestion des tableaux peuvent différer du moteur. Le rang de LIRA agrège déjà plusieurs signaux. Cette expérience ne permet pas d’attribuer l’intégralité du gain à une règle précise.

L’extension de préfixe remplace le dernier terme admissible par l’ensemble des formes qui commencent ainsi. Au moins deux caractères sont requis dans cet essai. Le dernier mot analysé doit faire partie des dix premières positions utiles. La rareté du groupe se calcule sur l’union des documents, chacun compté une seule fois. La version complète additionne les occurrences par champ. La version légère compte une seule présence par champ. La variante de frappe a été conçue après examen des erreurs, dont `kitchen storage she`. Son résultat est exploratoire. Les fautes et préfixes synthétiques conservent les jugements de leur requête source, ce qui ne couvre pas toutes les intentions possibles pendant la frappe.

### Contrôles indépendants et échecs

| Jeu BEIR | Requêtes | LIRA | BM25 | BM25F | BM25F avec prime de rang seule |
|---|---:|---:|---:|---:|---:|
| SciFact | 300 | 0,502 | 0,645 | 0,656 | 0,659 |
| NFCorpus | 323 | 0,269 | 0,308 | 0,307 | 0,315 |
| FiQA | 648 | 0,135 | 0,229 | 0,229 | 0,236 |
| **Ensemble** | **1 271** | **0,256** | **0,347** | **0,350** | **0,356** |

Sur ces trois jeux, l’écart apparié du bonus de rang simple par rapport à BM25F est de +0,0059, avec un intervalle à 95 % de +0,0023 à +0,0096. On compte 135 gains, 1 026 égalités et 110 pertes. Le seul intervalle de SciFact contient zéro. La combinaison avec paires n’a pas été validée sur ces trois corpus. [Mesures BEIR](https://raw.githubusercontent.com/wiki/qdequele/LIRA/artifacts/relevance/2026-12-24/03-diagnostic/results/autres_corpus.csv)

Sur les requêtes WANDS avec réponse exacte et le barème strict, l’écart de la combinaison complète avec BM25F est de +0,0333, intervalle de +0,0160 à +0,0524. Sur les 2 000 requêtes Amazon, l’écart est de +0,0210, intervalle de +0,0172 à +0,0250. Le contrôle restreint aux produits annotés donne 0,954 contre 0,938 sur Amazon. Cette restriction crée une tâche plus facile, où 29 581 des 36 370 couples ont le label E. [Mesures Amazon](https://raw.githubusercontent.com/wiki/qdequele/LIRA/artifacts/relevance/2026-12-24/03-diagnostic/results/amazon.csv)

Une régression par arbres entraînée sur les moitiés de réglage a aussi été testée sur les listes fusionnées. Sur les 1 493 requêtes initiales, le modèle statistique seul obtient 0,4068. Avec le rang de LIRA il obtient 0,4079, puis 0,4149 avec le détail des règles. Exclure entièrement le corpus évalué de l’apprentissage ramène le modèle complet à 0,3893. Le bonus simple atteint 0,4255. Ce contrôle ne justifie pas un modèle appris commun à toutes les installations. Il ne tranche pas la question d’un modèle propre à un client avec des jugements adaptés. [Mesures et variantes](https://raw.githubusercontent.com/wiki/qdequele/LIRA/artifacts/relevance/2026-12-24/03-diagnostic/results/comparaisons.csv)

### Lecture des chiffres

Les scores sont des moyennes de nDCG@10 avec gains linéaires. Au rang r, chaque gain est divisé par `log2(1 + r)`, puis la somme est normalisée par celle du classement idéal de la requête. Pour l’étude du poids d’une réponse partielle, la liste et les requêtes restent fixes. La valeur de l’exact est 1. Celle du partiel varie de 0 à 1 par pas de 0,05, avec recalcul du classement idéal. Il peut arriver que le score normalisé baisse quand on ajoute du poids aux substituts si le classement idéal en bénéficie davantage.

Les intervalles proviennent de 10 000 rééchantillonnages appariés par sujet, stratifiés par corpus. Les deux formulations d’un sujet TREC restent ensemble. Ces intervalles décrivent l’incertitude d’échantillonnage, sans correction pour les multiples explorations. Ils ne mesurent ni les biais de jugement ni la variabilité sur un autre catalogue. Les documents non annotés valent zéro au calcul, sans présumer de leur qualité réelle. Par exemple, parmi les dix premiers produits disponibles sur WANDS, 718 sur 2 316 sont sans jugement pour LIRA et 327 sur 2 386 pour BM25F. Une sensibilité retire les non-jugés des 100 premiers avant calcul. [Premières réponses](https://raw.githubusercontent.com/wiki/qdequele/LIRA/artifacts/relevance/2026-12-24/03-diagnostic/results/produits_premier.csv) · [Sensibilité](https://raw.githubusercontent.com/wiki/qdequele/LIRA/artifacts/relevance/2026-12-24/03-diagnostic/results/produits_sensibilite.csv)

Le test des identifiants a conservé tous les documents natifs sur les requêtes de test. L’ordre a changé pour trois requêtes sur 1 493. En les excluant, 648 couples sur 873 restent absents. Seuls les contrôles individuels établissent pourquoi une fiche précise manque. Les scénarios ne couvrent pas les règles métier, les langues autres que l’anglais, les droits d’accès complexes, le coût de calcul ou une charge réelle.

---

← [TF-IDF et BM25](V2-BM25) · [Toutes les études](V2-Pertinence) · [Premier modèle et fautes](V2-Premier-modele) →
