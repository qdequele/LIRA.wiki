# Quelle pertinence sans sémantique ?

[Revue V2](Meilisearch-V2) · [Sept études](V2-Pertinence) · [Mesures CSV](https://raw.githubusercontent.com/wiki/qdequele/LIRA/artifacts/relevance/2026-12-24/06-sans-vecteurs/comparaison.csv) · [Reproduction](V2-Reproduction#essai-06)

> Comparaison du 24 décembre 2026. Seuls les résultats Meilisearch proviennent du serveur officiel. Les trois autres méthodes ont été simulées sur les mêmes corpus.

**24 décembre 2026 · [Meilisearch Community Edition v1.60.2](https://github.com/meilisearch/meilisearch/releases/tag/v1.60.2) · Recherche lexicale en anglais**

[Méthode](V2-Sans-vecteurs#protocole) · [Comparaison CSV](https://raw.githubusercontent.com/wiki/qdequele/LIRA/artifacts/relevance/2026-12-24/06-sans-vecteurs/comparaison.csv) · [Résultats détaillés](https://raw.githubusercontent.com/wiki/qdequele/LIRA/artifacts/relevance/2026-12-24/06-sans-vecteurs/mesures.csv) · [Décomposition du score](https://raw.githubusercontent.com/wiki/qdequele/LIRA/artifacts/relevance/2026-12-24/06-sans-vecteurs/composantes.csv) · [Reproduction locale](https://raw.githubusercontent.com/wiki/qdequele/LIRA/artifacts/relevance/2026-12-24/lira-pertinence-2026-12-24.zip)

La combinaison testée utilise les poids de la proposition à trois composantes. Le texte pèse 3, BM25F pèse 5 et la sémantique est désactivée. Le texte mesure uniquement la couverture des mots et les paires dans le bon ordre, côte à côte. BM25F distingue les champs, avec un poids de 3 sur le titre ou le nom et de 1 ailleurs. BM25 regroupe les champs. Les deux colonnes Meili proviennent du serveur publié. Les trois autres sont des simulations exhaustives.

## Les quatre corpus de la proposition à trois composantes

Le nDCG@10 mesure la qualité de l’ordre des dix premières réponses. Plus le score est proche de 1, plus les documents jugés utiles arrivent tôt. Meili par défaut ne reçoit que les champs à chercher. Meili configuré reprend les réglages de l’étude LIRA, dont la stratégie de correspondance par fréquence et 33 mots vides anglais. La stratégie par défaut de [Meilisearch 1.60.2](https://github.com/meilisearch/meilisearch/blob/v1.60.2/crates/meilisearch/src/search/mod.rs#L1203-L1211) retire progressivement les derniers mots.

| Corpus | Requêtes | Meili par défaut | Meili configuré | BM25 | BM25F | Text + Statistics |
|---|---:|---:|---:|---:|---:|---:|
| WANDS | 240 | 0,5618 | 0,6055 | 0,6734 | 0,7279 | 0,7376 |
| CQADupStack | 873 | 0,2308 | 0,2516 | 0,3085 | 0,3164 | 0,3197 |
| LoTTE Lifestyle | 330 | 0,1293 | 0,2764 | 0,4374 | 0,4374 | 0,4195 |
| TREC-COVID Abstracts | 50 | 0,3593 | 0,4100 | 0,5983 | 0,6192 | 0,6220 |
| Moyenne par requête | 1493 | 0,2659 | 0,3193 | 0,4054 | 0,4195 | 0,4191 |

Sur ces 1 493 recherches, l’écart du mélange avec Meili configuré est de +0,0998. Par rapport à BM25 seul, il atteint +0,0137. Il tombe à −0,0004 face à BM25F. En remplaçant BM25F par BM25 dans la combinaison, le score moyen est de 0,4057. L’essentiel du gain moyen sur BM25 vient donc ici de la prise en compte des champs.

## Autres corpus

| Corpus | Requêtes | Meili par défaut | Meili configuré | BM25 | BM25F | Text + Statistics |
|---|---:|---:|---:|---:|---:|---:|
| Amazon ESCI US | 2000 | 0,6998 | 0,7285 | 0,7170 | 0,7356 | 0,7355 |
| SciFact | 300 | 0,3775 | 0,5015 | 0,6450 | 0,6564 | 0,6604 |
| NFCorpus | 323 | 0,2568 | 0,2687 | 0,3078 | 0,3069 | 0,3040 |
| FiQA | 648 | 0,0633 | 0,1353 | 0,2295 | 0,2295 | 0,2245 |

Amazon est un échantillon de 2 000 requêtes sur 35 482 produits. Les trois partitions de test BEIR représentent 1 271 requêtes distinctes. Sur ces trois partitions, le mélange atteint 0,3476 face à 0,3475 pour BM25. Le résultat varie selon la collection. Les documents longs de LoTTE constituent le cas le plus net où le mélange perd face à BM25.

## De combien le mélange gagne-t-il ou perd-il ?

Chaque case indique le nDCG du mélange moins celui de la méthode en colonne, puis son intervalle à 95 % par bootstrap apparié. Quand l’intervalle contient zéro, ce test ne permet pas de trancher le sens de l’écart.

| Corpus | Face à Meili configuré | Face à BM25 | Face à BM25F |
|---|---:|---:|---:|
| IRBench | +0,0998 [+0,0867 à +0,1133] | +0,0137 [+0,0074 à +0,0201] | −0,0004 [−0,0054 à +0,0047] |
| WANDS | +0,1320 [+0,0944 à +0,1708] | +0,0642 [+0,0467 à +0,0825] | +0,0096 [−0,0019 à +0,0210] |
| CQADupStack | +0,0682 [+0,0521 à +0,0845] | +0,0112 [+0,0029 à +0,0197] | +0,0033 [−0,0032 à +0,0099] |
| LoTTE Lifestyle | +0,1431 [+0,1156 à +0,1719] | −0,0179 [−0,0303 à −0,0055] | −0,0179 [−0,0303 à −0,0055] |
| TREC-COVID Abstracts | +0,2120 [+0,1372 à +0,2927] | +0,0237 [−0,0104 à +0,0555] | +0,0027 [−0,0169 à +0,0261] |
| Amazon ESCI US | +0,0070 [−0,0035 à +0,0175] | +0,0185 [+0,0145 à +0,0224] | −0,0001 [−0,0025 à +0,0023] |
| SciFact | +0,1589 [+0,1193 à +0,1993] | +0,0155 [+0,0009 à +0,0310] | +0,0040 [−0,0068 à +0,0154] |
| NFCorpus | +0,0353 [+0,0185 à +0,0519] | −0,0039 [−0,0088 à +0,0010] | −0,0030 [−0,0064 à +0,0003] |
| FiQA | +0,0893 [+0,0694 à +0,1095] | −0,0050 [−0,0127 à +0,0024] | −0,0050 [−0,0127 à +0,0024] |
| Trois tests BEIR | +0,0920 [+0,0776 à +0,1063] | +0,0001 [−0,0052 à +0,0056] | −0,0023 [−0,0071 à +0,0024] |

## Ce que voit une boutique

Le taux ci-dessous mesure la présence d’un produit jugé **exact** au premier rang de chaque requête, même quand aucun produit exact n’a été annoté. Ce taux est différent du nDCG, qui crédite aussi les réponses partielles.

| Catalogue | Meili par défaut | Meili configuré | BM25 | BM25F | Text + Statistics |
|---|---:|---:|---:|---:|---:|
| WANDS | 50,42 % | 52,08 % | 46,25 % | 50,83 % | 51,25 % |
| Amazon ESCI US | 79,85 % | 83,30 % | 79,10 % | 82,10 % | 83,00 % |

En ne conservant que les requêtes ayant au moins un produit exact et en attribuant zéro aux réponses partielles, on obtient les nDCG@10 suivants.

| Corpus | Requêtes | Meili par défaut | Meili configuré | BM25 | BM25F | Text + Statistics |
|---|---:|---:|---:|---:|---:|---:|
| WANDS | 187 | 0,6135 | 0,6414 | 0,5829 | 0,6400 | 0,6436 |
| Amazon ESCI US | 2000 | 0,7159 | 0,7458 | 0,7233 | 0,7436 | 0,7439 |

Sur WANDS, la tolérance aux fautes et la complétion d’un mot ne sont pas intégrées dans le mélange. Ces essais utilisent des variantes synthétiques de la moitié de test et les jugements de leur requête d’origine.

| Corpus | Requêtes | Meili par défaut | Meili configuré | BM25 | BM25F | Text + Statistics |
|---|---:|---:|---:|---:|---:|---:|
| Fautes | 235 | 0,4144 | 0,5142 | 0,4884 | 0,5420 | 0,5496 |
| Dernier mot incomplet | 237 | 0,5317 | 0,5709 | 0,3881 | 0,4283 | 0,4475 |
| Synonymes | 55 | 0,3458 | 0,3480 | 0,3601 | 0,3807 | 0,4044 |

Le classement de Meili configuré est nettement meilleur pendant la frappe. La version sans vecteurs doit conserver une prise en charge explicite des préfixes avant d’envisager un remplacement du classement actuel.

## Quelle partie du texte aide réellement ?

Ce contrôle exploratoire conserve les coefficients des signaux restants. Lorsque la requête contient des paires admissibles, le score complet additionne 5 fois le score BM25F normalisé, 2,1 fois la fraction de termes retrouvés et 0,9 fois la fraction de paires adjacentes. Sans paire possible, le poids de la couverture passe à 3 pour le modèle complet.

| Corpus | BM25F | + couverture seule | + paires seules | + les deux |
|---|---:|---:|---:|---:|
| IRBench | 0,4195 | 0,4144 | 0,4251 | 0,4191 |
| IRBench (autre moitié) | 0,4282 | 0,4215 | 0,4344 | 0,4273 |
| WANDS | 0,7279 | 0,7288 | 0,7359 | 0,7376 |
| CQADupStack | 0,3164 | 0,3127 | 0,3253 | 0,3197 |
| LoTTE Lifestyle | 0,4374 | 0,4229 | 0,4336 | 0,4195 |
| TREC-COVID Abstracts | 0,6192 | 0,6239 | 0,6206 | 0,6220 |
| Amazon ESCI US | 0,7356 | 0,7346 | 0,7375 | 0,7355 |
| Trois tests BEIR | 0,3499 | 0,3471 | 0,3504 | 0,3476 |

Le bonus des paires seul aide surtout sur les questions similaires. Sur les trois partitions de test BEIR, l’écart avec BM25F est faible. Pour la V2, je testerais en priorité la proximité sur une base statistique par champ, en gardant la complétion et les fautes. Le calcul actuel ne suffit pas à choisir un réglage universel.

## Vérifications complémentaires

En gardant les mots vides dans les simulations, on réduit l’écart de préparation avec Meili par défaut. La dernière colonne rappelle le mélange initial avec les mots vides retirés.

| Corpus | Meili par défaut | BM25 tous mots | BM25F tous mots | Mélange tous mots | Mélange initial |
|---|---:|---:|---:|---:|---:|
| IRBench | 0,2659 | 0,3938 | 0,4080 | 0,4096 | 0,4191 |
| Amazon ESCI US | 0,6998 | 0,7172 | 0,7350 | 0,7340 | 0,7355 |
| Trois tests BEIR | 0,1866 | 0,3218 | 0,3249 | 0,3212 | 0,3476 |

L’autre moitié d’IRBench et l’ensemble des deux moitiés permettent de vérifier la stabilité du premier résultat. Le TREC élargi inclut les articles sans résumé et réutilise les questions de TREC. Il reste hors des moyennes.

| Corpus | Requêtes | Meili par défaut | Meili configuré | BM25 | BM25F | Text + Statistics |
|---|---:|---:|---:|---:|---:|---:|
| Autre moitié | 1493 | 0,2657 | 0,3278 | 0,4212 | 0,4282 | 0,4273 |
| Deux moitiés | 2986 | 0,2658 | 0,3235 | 0,4133 | 0,4238 | 0,4232 |
| TREC-COVID élargi | 100 | 0,3419 | 0,4092 | 0,5822 | 0,5995 | 0,5933 |

Les poids ont été conservés à l’identique. Les jeux étaient déjà connus et les annotations sont incomplètes. Ces résultats ne mesurent ni la latence ni la mémoire d’une future implémentation dans LIRA.

## Protocole

**24 décembre 2026 · Mesure de pertinence, hors production**

### Comparaison

Les seuls résultats calculés par un serveur sont ceux de [Meilisearch Community Edition v1.60.2](https://github.com/meilisearch/meilisearch/releases/tag/v1.60.2). Le binaire officiel Apple Silicon a été vérifié avec l’empreinte SHA-256 de la publication. Le point d’entrée `/version` a renvoyé `1.60.2` et le commit `d53dc89c573471dacbc6e4d4d95cdac19b47507e`. Les résultats du fork LIRA de l’étude précédente servent uniquement à des contrôles de cohérence.

Chaque variante reçoit les mêmes textes, les mêmes champs, les mêmes questions et les mêmes jugements. Une réponse vide obtient zéro si la requête a au moins un document pertinent connu. Le classement enregistre les 100 premiers identifiants. Le classement sur les dix premiers est la mesure principale. Aucun vecteur, modèle sémantique, réordonnancement appris ou rang historique ne participe aux scores simulés.

| Méthode | Mise en œuvre |
|---|---|
| Meili par défaut | Champs de recherche du scénario, dans l’ordre indiqué. Règles, traitement des fautes, préfixes et stratégie de correspondance par défaut. Aucun mot vide ajouté. L’identifiant technique reste hors des champs cherchés. |
| Meili configuré | Mêmes champs. `matchingStrategy = frequency` et les 33 mots vides anglais de l’essai précédent. Sur les deux catalogues et TREC, ordre `sort, words, attributeRank, typo, proximity, wordPosition, exactness`. Sur les deux catalogues, une faute dès 3 caractères et deux dès 6. |
| BM25 | Calcul exhaustif sur le contenu des champs réunis. Chaque occurrence compte de la même façon, sur tous les champs. |
| BM25F | Longueur corrigée séparément pour chaque champ. Nom ou titre de poids 3 dans les index avec plusieurs champs, autres champs de poids 1. Un champ unique reste à 1. |
| Text + Statistics | Poids fixés avant cette comparaison à 3 pour le texte, 5 pour BM25F, 0 pour la sémantique. Les deux contributions sont calculées sur chaque document de l’index. |

Le filtrage par identifiant a été activé pour le contrôle ESCI restreint. Aucun filtre ne limite le classement principal. Les propriétés `q`, `limit` et `attributesToRetrieve` sont communes aux appels. Le profil configuré n’a pas été choisi en maximisant les résultats sur ces huit corpus.

### Scores simulés

Les simulations partagent Charabia 0.10.0, les 33 mots vides du profil configuré, les dix premiers mots utiles de chaque requête, le dédoublonnage des termes et un départage par ordre de document à égalité. Elles utilisent uniquement les correspondances littérales après normalisation. La tolérance aux fautes, les correspondances par préfixe et les variantes linguistiques de Meilisearch ne sont pas simulées. La colonne « Text » désigne donc la version simplifiée de la démonstration V2.

- **Texte.** `C` est la fraction de termes distincts retrouvés. `P` est la fraction des paires distinctes de mots consécutifs de la requête retrouvées côte à côte dans cet ordre et dans un même champ. Un mot vide intercalé dans la requête sépare les deux mots. Si des paires existent, `T = 0,7 C + 0,3 P`. Sinon `T = C`.
- **Statistiques.** Le poids d’un terme est `ln(1 + (N − df + 0,5) / (df + 0,5))`. Pour BM25, calculer `V = fréquence / (0,25 + 0,75 × longueur / longueur moyenne)`. Pour BM25F, additionner les valeurs de V calculées champ par champ et pondérées par le poids du champ. La contribution par terme vaut `IDF × 2,2 × V / (1,2 + V)`. Additionner sur les termes de la requête.
- **Mélange.** Diviser le score BM25F par le maximum observé pour la requête, ou prendre zéro si aucune correspondance. Pour un score normalisé `B`, trier par `3 T + 5 B`. La division par 8 ne modifie pas l’ordre. Le score de Meilisearch n’est jamais utilisé.
- **Contrôles.** Le même calcul avec BM25 simple distingue le rôle des champs. Les versions `_all` ne retirent aucun mot vide, pour rapprocher l’analyse du profil Meili par défaut. Dans le contrôle exploratoire `without_coverage`, retirer le bonus de couverture laisse `5 B + 0,9 P` si une paire existe et `5 B` sinon. Le contrôle `without_adjacency` retire uniquement le bonus de paires, sans redistribuer son poids.

### Corpus

| Corpus | Documents | Questions dans le tableau principal | Champs |
|---|---:|---:|---|
| [WANDS](https://github.com/wayfair/WANDS) | 42 994 | 240 | Nom, classe, catégorie, caractéristiques, description |
| CQADupStack | 89 008 | 873 | Titre, texte |
| LoTTE Lifestyle | 119 461 | 330 | Texte |
| TREC-COVID Abstracts | 129 179 | 50 | Titre, texte |
| [Amazon ESCI US](https://github.com/amazon-science/esci-data) | 35 482 | 2 000 | Titre, marque, couleur, caractéristiques, description |
| [SciFact](https://github.com/beir-cellar/beir) | 5 183 | 300 | Titre, texte |
| [NFCorpus](https://github.com/beir-cellar/beir) | 3 633 | 323 | Titre, texte |
| [FiQA](https://github.com/beir-cellar/beir) | 57 638 | 648 | Titre vide, texte |

Les quatre premières lignes reprennent la moitié de test des données IRBench locales afin de pouvoir comparer les valeurs à celles affichées précédemment. Pour TREC, 25 sujets ont chacun deux formulations. L’autre moitié contient 1 493 questions évaluables. Une question WANDS sans jugement positif est écartée. La seconde variante de TREC, qui conserve aussi les articles sans résumé, utilise 171 331 documents et 100 formulations. Elle est présentée séparément car les sujets sont les mêmes. Elle ne contribue à aucune moyenne principale.

Sur [l’extrait américain d’ESCI](https://huggingface.co/datasets/shuttie/esci-us-small/tree/13a365008a1a633310a1ff58992b789fcf526b0e), les 2 000 requêtes ont été sélectionnées de manière reproductible par tri des empreintes de leurs identifiants. Le catalogue réunit tous les produits associés à ces requêtes, dédoublonnés. Il ne représente pas tout le catalogue Amazon. Le classement principal cherche dans les 35 482 fiches. Le contrôle `judged` restreint les candidats aux fiches annotées pour chaque requête. Seules les partitions de test publiées de SciFact, NFCorpus et FiQA sont utilisées.

### Lecture des chiffres

Le nDCG@10 est la somme des gains des dix premiers résultats, divisés par `log2(rang + 1)`, rapportée à la meilleure somme possible sur les jugements de la requête. Il va de 0 à 1. Une bonne réponse en tête vaut plus qu’une bonne réponse en dixième position. Sur les produits, une correspondance exacte vaut 2 et une réponse partielle ou substituable vaut 1. Les autres cas valent zéro. Le contrôle `exact` ne retient que les réponses exactes et les requêtes ayant au moins une telle réponse. Un document non jugé ne reçoit aucun point, ce qui ne permet pas de le déclarer hors sujet.

La moyenne IRBench est une moyenne par requête sur quatre corpus. CQADupStack y représente 873 des 1 493 recherches. La moyenne BEIR des trois autres jeux est distincte. Les intervalles à 95 % sont calculés par 10 000 rééchantillonnages appariés par sujet, stratifiés par corpus. Ils sont descriptifs, sans correction pour comparaisons multiples. Les jugements et plusieurs de ces jeux étaient déjà connus. Les contrôles exploratoires ne valent pas validation indépendante sur de nouvelles données.

Le résultat porte sur la pertinence lexicale en anglais. Aucun chiffre de latence ou de mémoire ne peut être extrapolé au moteur V2. Les statistiques sont calculées sur tout le corpus et certains index Meilisearch ont demandé une reprise de l’indexation. Seules des séries de réponses complètes ont été évaluées.

### Contrôles d’exécution

Une erreur système a interrompu deux opérations sur les variantes de TREC-COVID. Les bases temporaires ont été rouvertes, le nombre de documents et les réglages effectifs ont été contrôlés, puis les séries de recherche ont été réalisées intégralement. Pendant la restauration des champs de TREC-COVID Abstracts, des avertissements ont porté sur les 129 179 identifiants techniques, tous hors des deux champs recherchés. Les deux profils définitifs ont retourné 100 réponses HTTP complètes chacun, dont les 50 requêtes de la moitié de test. Les scores du profil configuré coïncident requête par requête avec les 100 scores de référence LIRA sur cette collection.

Un deuxième calcul du nDCG@10 retrouve les 31 785 valeurs des cinq méthodes pour les 6 357 recherches originales évaluables en comptant les deux moitiés et la variante élargie de TREC. Le mélange sans sémantique redonne les quatre mesures par requête du précédent essai sur les 2 986 requêtes originales IRBench. Le classement actuel de Meilisearch par défaut utilise [last](https://github.com/meilisearch/meilisearch/blob/v1.60.2/crates/meilisearch/src/search/mod.rs#L1203-L1211). Dans le fork LIRA, le défaut local est frequency. Les deux ne sont donc pas interchangeables pour cette comparaison.

## Protocole initial

Comparaison principale sur les 1 493 requêtes originales jugées de la moitié de test IRBench de la proposition à trois composantes. Conserver les poids 3/5/0 et les scores exactement tels quels, sans aucun vecteur. Comparer Meilisearch Community Edition v1.60.2 avec les champs du scénario et son comportement par défaut, le profil lexical configuré de la comparaison précédente, BM25 sur le texte concaténé, BM25F par champ et le mélange. Le contrôle BM25F permet d'isoler le gain du terme texte. Les autres contrôles sont exploratoires. Mesure principale nDCG@10 avec gains linéaires. À titre secondaire, premier résultat positif, rappel à 100 et, pour les deux catalogues, jugement exact. Intervalles bootstrap appariés par sujet, stratifiés par corpus. Une requête avec un jugement positif mais aucun résultat vaut zéro.

Vérifications sur l’autre moitié IRBench, les tests de SciFact, NFCorpus, FiQA et l’échantillon ESCI US repris de l’étude précédente. Variantes synthétiques de WANDS à part. Aucun réajustement des coefficients. Ne pas additionner ces corpus dans un score commercial unique.

---

← [Trois composantes](V2-Trois-signaux) · [Toutes les études](V2-Pertinence) · [Catégories déduites](V2-Categories) →
