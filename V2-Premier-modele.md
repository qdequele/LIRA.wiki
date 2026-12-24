# Meilisearch V2 · Une règle de pertinence, deux façons de trouver les bons documents

[Revue V2](Meilisearch-V2) · [Sept études](V2-Pertinence) · [Mesures CSV](https://raw.githubusercontent.com/wiki/qdequele/LIRA/artifacts/relevance/2026-12-24/04-premier-modele/verification.csv) · [Reproduction](V2-Reproduction#essai-04)

> **Modèle historique du 24 décembre 2026.** La [proposition à trois composantes](V2-Trois-signaux) remplace cette approche et abandonne le bonus de rang hérité de LIRA. Le [contrôle sur les fautes](#fautes-de-frappe) reste utile.

**Proposition pour la Community Edition · 24 décembre 2026**
Cette première proposition a été remplacée. Les mesures proviennent de simulations hors ligne et du serveur LIRA existant.

## Hypothèse initiale

Je donnerais au développeur une seule nouvelle règle, **`relevance`**. À l’intérieur de cette règle, le score statistique peut compenser une correspondance manquante. Les fautes, le champ, la proximité et l’exactitude influencent l’ordre. Les contraintes imposées par l’application restent absolues.

Dans un catalogue, « king », « adjustable », « bed » et « mattress » constituent ensemble un bon indice. L’absence de « including » dans le texte d’un produit ne devrait pas l’éliminer. Si la boutique demande `brand = "Nectar"` comme filtre, aucune autre marque ne peut passer, même si elle cumule tous les signaux de pertinence.

## Ce que voit le développeur

L’activation se fait sur un index, avec le point d’entrée actuel.

```http
PATCH /indexes/products/settings
```

```json
{
  "rankingRules": ["sort", "relevance"]
}
```

Une requête avec le seul champ `q` continue de fonctionner. L’ajout de `relevance` remplace le bloc des anciennes règles textuelles. Il ne faut pas l’ajouter derrière `words` et les cinq autres règles. Une différence déjà décidée par `words` ne pourrait plus être compensée.

La configuration détaillée resterait facultative. Voici une variante pour un catalogue qui veut donner plus de poids au titre. Le poids agit sur la contribution du champ avant saturation. Le score final du document n’est donc pas multiplié par trois.

```json
{
  "searchableAttributes": ["title", "brand", "category", "description"],
  "rankingRules": ["sort", "relevance"],
  "relevance": {
    "attributeWeights": { "title": 3, "brand": 2 }
  }
}
```

Dans cet exemple, les poids non spécifiés valent 1. Le bonus de marque à 2 est illustratif. Les mesures ont utilisé 3 pour le nom ou le titre et 1 pour les autres champs. Je garderais les poids facultatifs et les nommerais par attribut. L’ordre de `searchableAttributes` garde son rôle dans le classement historique.

### Contrat de recherche proposé

| Besoin | Comportement |
|---|---|
| Aucune option particulière | Même `POST /indexes/products/search`, même objet de réponse |
| Frappe en cours | `{"q":"kitchen storage she","prefix":true}` traite le dernier mot admissible comme un préfixe, même si « she » existe |
| Recherche validée | `{"q":"kitchen storage shelves","prefix":false}` désactive la complétion du dernier mot pour cette requête. La correction des fautes reste indépendante |
| Saisie non précisée | Reprendre la politique du parseur actuel pour le dernier mot. Le moteur ne devine pas qu’un utilisateur a appuyé sur Entrée |
| Marque imposée | `{"q":"queen mattress","filter":"brand = 'Nectar'"}` impose la marque si l’attribut est filtrable |
| Tous les termes exigés | `matchingStrategy: "all"` reste strict sur les termes selon les formes permises par l’index |
| Tri par prix demandé | Avec `["sort","relevance"]`, le prix est prioritaire et la pertinence départage les prix identiques. Sans tri demandé, seule la pertinence agit |
| Pertinence avant prix | Avec `["relevance","sort"]`, le prix ne départage que les scores égaux. Un score fin produit peu d’égalités |

Le paramètre de requête `prefix` proposé est distinct du réglage d’index actuel `prefixSearch`. Un index qui désactive les préfixes ne doit pas les réactiver silencieusement. Je renverrais une erreur explicite pour `prefix: true` lorsque le réglage de l’index l’interdit.

Pour séparer le choix des documents du classement, je proposerais la valeur **`any`** de `matchingStrategy` avec `relevance`. Elle autorise au moins un groupe de termes positifs, après application des obligations explicites. Elle s’applique par défaut uniquement lorsque la nouvelle règle est active et que la stratégie n’est pas précisée. Une stratégie explicite `frequency`, `last` ou `all` conserve sa logique d’admission, puis le classement s’applique aux documents admis. Le serveur doit donc distinguer un champ absent d’une valeur fournie.

### Compatibilité

- **Index existants**. Même sélection, mêmes scores et mêmes résultats tant que `relevance` est absente. Aucun changement de défaut général au lancement de l’essai.
- **Réglages**. Une seule occurrence de `relevance`. Refuser sa combinaison avec `words`, `typo`, `attribute`, `attributeRank`, `proximity`, `wordPosition` ou `exactness` au même niveau. Les tris `sort`, `field:asc` et `field:desc` gardent leur priorité déclarée. Pas de nouveau point d’entrée ni de configuration globale à déployer.
- **Retour arrière**. Restaurer les anciennes `rankingRules` et la politique de sélection historique. Si des compteurs doivent être construits, conserver l’ancien comportement jusqu’à la fin de la tâche d’indexation. Exposer le changement d’index dans son ensemble.
- **Limite produit**. `any` peut ramener davantage de résultats marginaux et modifier les facettes. Une application qui exige toutes les conditions emploie les filtres appropriés ou `all`. À surveiller spécialement quand le tri par prix est prioritaire.

## Chemin d’une requête

```text
Requête + réglages de l’index
            │
            ▼
Mots, variantes et contraintes obligatoires
            │
            ├── Classement historique de LIRA ──┐
            │                                  │
            └── Recherche statistique large ───┤
                                               ▼
                                 Documents admis et dédoublonnés
                                               │
                                               ▼
                                  Score lexical + bonus bornés
                                               │
                                               ▼
                              Ordre demandé, distinct et pagination
```

Une seule requête HTTP et une même transaction de lecture pour les deux calculs. Le schéma décrit les responsabilités logiques. Un tri prioritaire doit être respecté lors de la sélection des résultats à conserver, avant toute réduction irréversible de la liste.

### 1. Construire les variantes une fois

Le graphe de requête est commun aux deux calculs. Les mots entre guillemets, les termes exclus, les filtres, les restrictions d’accès et les attributs de recherche autorisés s’appliquent aux deux chemins.

Pour un terme, ses différentes formes représentent une seule intention de recherche. Le préfixe « she » peut couvrir « shelf », « shelves » et « shelving ». On calcule sa rareté sur l’union des documents correspondants. Une faute comme « foutains » peut correspondre à « fountains » avec une contribution réduite. Les synonymes ou formes linguistiques ne doivent pas multiplier les points simplement parce que plusieurs dérivations décrivent le même passage. Les expressions composées demandent un chemin cohérent dans le graphe.

### 2. Admettre les candidats avant de calculer leur rang

Dans le fork actuel, [la sélection de départ](https://github.com/qdequele/LIRA/blob/41077f6b53262b100b45ab658d93e015d902735f/crates/milli/src/search/new/mod.rs#L346-L374) applique la stratégie de suppression de termes avant le classement. Avec `frequency`, [le groupe le plus rare peut rester indispensable](https://github.com/qdequele/LIRA/blob/41077f6b53262b100b45ab658d93e015d902735f/crates/milli/src/search/new/query_graph.rs#L379-L405). De plus, [le moteur réintroduit automatiquement `words`](https://github.com/qdequele/LIRA/blob/41077f6b53262b100b45ab658d93e015d902735f/crates/milli/src/search/new/mod.rs#L605-L635) avant la plupart des autres règles textuelles.

La nouvelle voie doit intervenir avant ces deux décisions. Le classement classique reste précieux pour les préfixes, les fautes et les correspondances dans les bons champs. Ses 100 premiers fournissent un signal positif. La recherche statistique peut aussi promouvoir un document situé au-delà de ces 100, ou totalement absent du parcours classique. Pour `any`, l’ensemble admissible est l’union des correspondances lexicales valides, sous les contraintes communes. Le rang classique sert de bonus et ne définit pas la frontière de cet ensemble.

La requête `king adjustable bed including mattress` illustre le changement. Les 899 résultats historiques étaient les 899 fiches contenant « including ». L’ensemble Lucid avec matelas, jugé exact, manque à ces 899 fiches. Le prototype le place quatrième. Appliquer BM25F à la fin de la liste historique aurait laissé cette fiche invisible.

### 3. Combiner les signaux

Voici le calcul de référence à reproduire avant de chercher à l’accélérer. Les valeurs 0,10, 5 et 100 sont des paramètres d’étude. Elles ne constituent pas une promesse de compatibilité de l’API.

| Contribution | Calcul hors ligne |
|---|---|
| Importance des termes | Score BM25F divisé par le meilleur score statistique pour la requête, entre 0 et 1. Si tous les scores sont nuls, la contribution vaut zéro |
| Rang classique | `0,60 / (5 + rang)` pour les 100 premiers de LIRA, zéro ensuite |
| Proximité | Jusqu’à 0,10 selon la part de paires de mots adjacents de la requête présentes dans le même ordre dans un champ |

Le score interne est la somme de ces contributions. Le calcul du rang classique exclut les tris métier et ne peut pas appeler récursivement la nouvelle règle. Le poids du rang est de 0,10 au premier, 0,06 au cinquième et 0,01 au 55ᵉ. Un écart statistique de plus de 0,20 ne peut pas être renversé par les deux bonus dans cette formule.

**Exemple sur « king size bed »**

| Fiche | BM25F ramené à 1 | Bonus LIRA | Bonus de proximité | Total | Rang final |
|---|---:|---:|---:|---:|---:|
| Lit standard king size | 0,9908 | 0,1000 | 0,0500 | **1,1408** | 1 |
| Cadre de lit réglable | 1,0000 | 0,0375 | 0,0500 | **1,0875** | 5 |

Le lit contient les trois mots dans son titre. Les deux fiches ont la même prime de proximité. Ici, le classement de LIRA compense la petite avance statistique du cadre. Sur une question où la réponse textuelle est largement plus forte, la même prime ne suffit pas à la faire descendre.

Le calcul statistique par champ suit le principe de [BM25F, Robertson et Zaragoza, section 3.6](https://www.khoury.northeastern.edu/home/vip/teach/IRcourse/IR_surveys/robertson_foundations.pdf#page=33). Les expériences reprennent les [valeurs usuelles de saturation et de longueur de Lucene](https://lucene.apache.org/core/9_12_1/core/org/apache/lucene/search/similarities/BM25Similarity.html). La normalisation par le meilleur résultat dépend du corpus et des candidats. Le total de 1,1408 n’est pas un `_rankingScore` public. Il faut définir une échelle stable entre 0 et 1 et vérifier les seuils, l’hybride et la fédération avant une publication. Le détail des composantes peut utiliser `showRankingScoreDetails`.

### 4. Préserver le comportement du reste du moteur

Conserver la priorité des tris et épinglages explicites, éliminer les doublons conformément à `distinct`, puis paginer de manière déterministe. Une seconde page ne doit pas changer l’ordre de la première pour un même état d’index. Utiliser une clé finale stable en cas d’égalité. Les facettes et les totaux se calculent sur l’ensemble admissible selon les options de recherche. Il serait incorrect de les réduire aux documents dont on a évalué le score en détail. Les requêtes vides et la recherche purement vectorielle gardent leurs parcours actuels.

## Coût et stockage

- **Essai léger**. Les [listes de documents par mot, champ, préfixe et paire de mots](https://github.com/qdequele/LIRA/blob/41077f6b53262b100b45ab658d93e015d902735f/crates/milli/src/index.rs#L157-L193) permettent d’explorer la rareté et la présence par champ. La disponibilité des données dépend de [la configuration de l’index par attribut](https://github.com/qdequele/LIRA/blob/41077f6b53262b100b45ab658d93e015d902735f/crates/milli/src/word_attribute_index.rs#L29-L44) et de la précision de proximité. Il faut traiter explicitement les cas où les listes manquent.
- **Version complète**. Enregistrer les fréquences par terme, document et champ, la longueur utile de chaque champ et les totaux nécessaires aux moyennes. Le [compteur actuel des champs courts](https://github.com/qdequele/LIRA/blob/41077f6b53262b100b45ab658d93e015d902735f/crates/milli/src/lib.rs#L158-L162) ne suffit pas aux longs textes. Prévoir la migration, les mises à jour et les suppressions transactionnelles dans ZeroDB. Un changement de poids devrait se calculer à la recherche si les données requises existent déjà.
- **Calcul sélectif**. Pour une requête triée par pertinence, une fois le maximum statistique connu, on peut éviter de calculer les bonus des candidats dont le meilleur total possible reste strictement inférieur au dernier score à conserver. Il faut une borne valide, tenir compte de `offset + limit`, du distinct et des tris. Ne pas couper arbitrairement à 100 candidats. Un calcul exhaustif sert de témoin de correction.
- **Produit**. Ne pas exposer les mécanismes de stockage ou de fusion comme des options obligatoires. Documenter d’abord le poids des attributs, la politique de préfixe, les règles de tri et les contraintes. Les coefficients internes restent modifiables pendant la validation.

## Recommandation initiale

Je proposerais `relevance` comme option de la Community Edition après validation. Les anciens index conservent leurs réglages. Pour envisager un nouveau défaut, demander des tests par type de recherche, notamment les premières réponses exactes, la couverture des requêtes rares, les fautes, les préfixes réels et des corpus en français. Comparer les temps p50, p95 et p99, le débit en charge mixte, la latence des facettes, le coût d’indexation et l’espace disque. Vérifier la stabilité des résultats sous pagination, filtre, tri, distinct, recherche hybride et fédération.

[Contrôle additionnel sur les fautes et limites des données](V2-Premier-modele#fautes-de-frappe) · [Étude précédente](V2-Diagnostic)

## Fautes de frappe

[Proposition de classement](V2-Premier-modele) · [Mesures](https://raw.githubusercontent.com/wiki/qdequele/LIRA/artifacts/relevance/2026-12-24/04-premier-modele/verification.csv) · [Exemples](https://raw.githubusercontent.com/wiki/qdequele/LIRA/artifacts/relevance/2026-12-24/04-premier-modele/exemples.csv) · [Fichiers de reproduction](https://raw.githubusercontent.com/wiki/qdequele/LIRA/artifacts/relevance/2026-12-24/lira-pertinence-2026-12-24.zip)

**24 décembre 2026.** On teste ici une seule différence de calcul sur le catalogue WANDS de 42 994 produits. L’objectif est de vérifier l’intérêt de faire participer les corrections orthographiques au score de chaque mot. Les résultats sont exploratoires. Les mêmes données ont déjà servi à identifier des échecs du classement précédent.

### Ce qui change

Dans la première combinaison, un document pouvait correspondre grâce à la tolérance aux fautes de LIRA tout en ne recevant aucun point statistique pour ce mot. Ce contrôle accorde un poids réduit à une variante orthographique lorsque le mot saisi n’existe nulle part dans le catalogue. Le rang de LIRA et le bonus de paires adjacentes restent inchangés.

Le calcul hors ligne traite seulement les termes de cinq lettres ASCII ou plus. Il considère une insertion, une suppression, un remplacement ou une permutation de caractères adjacents. Les termes déjà reconnus et les mots vides sont exclus des formes proposées. Pour chaque terme récupéré, la rareté utilise l’union des documents qui contiennent une variante. Un document ne reçoit que la meilleure contribution d’une variante pour ce terme, avec un coefficient illustratif de 0,80, choisi avant la mesure. L’ensemble du score statistique est ensuite normalisé par son maximum, comme dans la comparaison précédente. Ce facteur n’est donc pas une pénalité absolue de 20 % du score final.

Ce test simule un sous-ensemble des dérivations de LIRA avec un dictionnaire externe. Il n’implémente pas ce mécanisme dans le serveur. Il ne couvre ni les synonymes ni la lemmatisation. Le profil de référence reprend la variante avec préfixe de secours sur les requêtes d’origine et les fautes. Sur les préfixes synthétiques, le dernier terme admissible est développé même si le mot existe. Le programme contrôle une à une les 712 valeurs de référence avant de calculer les différences.

### Résultats

Le nDCG@10 pondère davantage les premières places. Une réponse exacte vaut deux points et une réponse partielle un point. Une fiche non évaluée vaut zéro au calcul, ce qui ne permet pas de conclure qu’elle est mauvaise.

| WANDS | Requêtes | LIRA natif | Combinaison précédente | Correction intégrée | Premiers résultats positifs avant et après correction |
|---|---:|---:|---:|---:|---:|
| Requêtes d’origine | 240 | 0,606 | 0,747 | 0,743 | 201 puis 199 |
| Fautes synthétiques | 235 | 0,514 | 0,619 | 0,668 | 182 puis 181 |
| Préfixes synthétiques | 237 | 0,571 | 0,673 | 0,671 | 189 puis 189 |

Sur les 235 requêtes avec faute, 129 déclenchent au moins une correction statistique. Le nDCG@10 s’améliore sur 65 requêtes et baisse sur 23, avec 147 égalités. L’écart moyen de +0,0485 a un intervalle à 95 % allant de +0,0245 à +0,0736, avec 10 000 tirages appariés par requête. Le nombre de bonnes premières réponses baisse d’une unité. Les intervalles des deux autres séries englobent zéro. Aucune mesure de latence, d’utilisation mémoire, de débit ou de taille d’index ne fait partie de ce test.

#### Une correction utile

Pour `foutains with brick look`, le mot « foutains » ne figure dans aucune fiche. La correction « fountains » donne 6,69 points statistiques bruts supplémentaires à la fiche 17963. Cette fontaine en imitation brique, jugée exacte, est deuxième dans LIRA, 49ᵉ avec BM25F seul et 41ᵉ avec la combinaison précédente. Elle devient première avec la correction intégrée. Le carrelage 17206, qui n’a pas de jugement dans le corpus, descend de la première à la deuxième place.

#### Une régression

Sur `outdoor sectional doning`, le score passe de 0,716 à 0,142. Un mot inconnu peut avoir plusieurs voisins de sens très différents. Il faut tester comment la présence des autres mots dans le même champ, la nature des identifiants et les attributs sur lesquels les fautes sont autorisées réduisent ces erreurs. Je n’activerais pas ce coefficient par défaut à ce stade.

### Reproduction du contrôle

Le dossier `04-premier-modele` contient le calcul additionnel, les références par requête et les résultats. Il complète [le dossier de l’étude précédente](V2-Reproduction#essai-03), qui fournit l’ensemble des scripts de base. Aucune fiche produit ni base indexée n’est incluse.

Après exécution des scripts de l’étude de base, copier `variant.py`, `prior.csv` et `prior-prefix.csv` depuis le dossier `04-premier-modele` dans le répertoire de calcul de cette étude, à côté de `common.py`. Il doit toujours contenir les compteurs WANDS dans `data`, la sortie du serveur dans `runs/wands.native.jsonl.gz` et les données normalisées d’IRBench accessibles par la variable `IR`. Depuis le même environnement Python, exécuter `python variant.py`. Les fichiers sont écrits dans `results`. Le script `demo_data.py` produit en complément les rangs de quelques produits pour l’illustration.

La colonne `reference` désigne la combinaison avant l’intégration des corrections statistiques. `variants` désigne cette combinaison après intégration. Les colonnes `no_add` et `with_add` des exemples donnent le rang correspondant. Une cellule de rang vide désigne une absence des 100 premiers.

## Protocole

24 décembre 2026. Illustration hors ligne pour la proposition de système V2, après consultation des résultats précédents et du cas « foutains ». Aucun réglage à partir de ces nouvelles mesures. Données de test WANDS déjà explorées. Hypothèse à vérifier sur un jeu indépendant.

- Repartir du classement BM25F avec paires et bonus natif de l'étude. Pour la saisie, reprendre l'expansion du dernier mot comme préfixe. Vérifier les scores de référence requête par requête.
- Un terme absent du vocabulaire peut recevoir les formes alphabétiques du dictionnaire à distance d'une insertion, suppression, substitution ou permutation de deux caractères adjacents. Terme source anglais alphabétique d'au moins cinq caractères. Garder la priorité d'un groupe de préfixe déjà résolu. Exclure les mots vides et les autres mots déjà présents dans la requête.
- Pour chaque terme ainsi récupéré, compter une fois les documents dans la rareté du groupe. Par document, garder la meilleure contribution BM25F d'une variante, atténuée par un coefficient illustratif fixé à 0,80. Conserver les paires et bonus natifs inchangés. Cette simulation ne reproduit pas toutes les règles de dérivation de LIRA.
- Évaluer sur 240 requêtes originales, 235 fautes et 237 préfixes synthétiques. nDCG@10 avec le barème initial et première réponse jugée positive. Conserver les exemples qui échouent.

---

← [Diagnostic de pertinence](V2-Diagnostic) · [Toutes les études](V2-Pertinence) · [Trois composantes](V2-Trois-signaux) →
