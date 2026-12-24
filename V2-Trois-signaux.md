# Meilisearch V2 · Trois réglages pour un seul classement

[Revue V2](Meilisearch-V2) · [Sept études](V2-Pertinence) · [Mesures CSV](https://raw.githubusercontent.com/wiki/qdequele/LIRA/artifacts/relevance/2026-12-24/05-trois-signaux/mesures.csv) · [Reproduction](V2-Reproduction#essai-05)

> **Proposition du 24 décembre 2026.** Les paramètres ci-dessous décrivent un classement simulé hors ligne. Les noms et les poids restent à valider.

**Proposition pour la Community Edition · 24 décembre 2026**
Les mesures proviennent d’une simulation hors ligne sur IRBench. Le modèle reste à intégrer et à évaluer dans le moteur.

## Proposition

Remplacer la liste ordonnée `rankingRules` par un objet `relevance`. Le développeur règle l’importance relative de trois aspects. Les attributs peuvent apparaître dans n’importe quel ordre dans le JSON. La position d’une propriété n’a aucun effet sur le résultat.

| Aspect | Question pour un produit | Réglages proposés |
|---|---|---|
| `text` | Les termes sont-ils présents, exacts et proches dans les bons champs ? | Poids, importance de la proximité, pénalité des correspondances approximatives |
| `statistics` | Les mots trouvés sont-ils distinctifs dans cet index ? À quel point leur répétition est-elle utile ? | Poids, saturation des répétitions `k1` et correction de longueur `b` de BM25F |
| `semantic` | Le produit répond-il à l’intention, même avec d’autres mots ? | Poids et modèle d’embedding déjà configuré |

### Exemple pour un catalogue

`PATCH /indexes/products/settings`

```json
{
  "relevance": {
    "attributeWeights": { "name": 3, "description": 1 },
    "text":       { "weight": 3, "proximity": 0.3 },
    "statistics": { "weight": 5, "k1": 1.2, "b": 0.75 },
    "semantic":   { "weight": 2, "embedder": "products" }
  }
}
```

Les poids sont relatifs. `3 / 5 / 2` équivaut à `30 / 50 / 20`. Seuls les poids sont nécessaires pour ajuster le mélange si les autres réglages existent déjà. Les champs sans poids explicite valent 1. `attributeWeights` exprime une importance commune des champs lexicaux. Le moteur doit appliquer ce facteur une seule fois à chaque composante concernée. La simulation l’applique uniquement à BM25F.

`POST /indexes/products/search` continue d’accepter `{"q":"adjustable height artist stool"}`. Pendant la frappe, le client peut suspendre le calcul vectoriel pour cette seule recherche.

```json
{
  "q": "adjustable hei",
  "relevance": { "semantic": { "weight": 0 } }
}
```

- **Héritage.** Seules les propriétés fournies sur la requête remplacent celles de l’index. On garde le rapport `3 / 5` sur les deux autres signaux. Le poids zéro évite ici la génération du vecteur et la recherche vectorielle pour cette requête.
- **Validation.** Les poids doivent être finis et positifs ou nuls. Refuser trois zéros et un poids sémantique positif sans modèle exploitable. En configuration initiale, la sémantique reste désactivée jusqu’au choix explicite d’un modèle et d’un poids positif.
- **Contraintes.** Les filtres, exclusions, phrases obligatoires et références SKU exactes imposées par l’application s’appliquent aux deux voies de recherche. Pour une référence garantie, utiliser une égalité ou l’accès par identifiant. Un poids élevé seul ne peut pas offrir cette garantie. Les tris explicites et le merchandising ont leur propre contrat hors du score.
- **Compatibilité.** La V2 n’expose ni `rankingRules` ni un second curseur `hybrid.semanticRatio` pour le même classement. Préserver le comportement historique des anciens index jusqu’à une migration choisie. Une priorité absolue entre règles ne se convertit pas fidèlement en pourcentages. Refuser les configurations contradictoires. Le développeur peut rejouer ses requêtes avant bascule.

## Calcul d’un résultat

1. Analyser la requête une seule fois. Partager les mots, variantes, champs et positions entre le texte et les statistiques. Une faute, un préfixe et une forme exacte issus du même terme ne doivent pas compter comme trois mots différents.
2. Trouver des candidats par les termes et, si activé, par les vecteurs. Réunir leurs identifiants. Pour chaque candidat retenu, récupérer ses contributions actives, même si une seule voie l’a proposé.
3. Mettre les scores sur des échelles comparables. Sur des scores calibrés, calculer `(poidsT × T + poidsB × B + poidsS × S) / sommeDesPoids`. Un signal sans correspondance apporte zéro. Le dénominateur est commun à toute la requête. Le rang historique de LIRA n’intervient jamais.
4. Appliquer le tri demandé, les règles de dédoublonnage et la pagination de manière cohérente. Un tri par prix prioritaire doit influencer la sélection des candidats dès le début. Retrier 100 résultats déjà choisis pour leur pertinence ne garantit pas les prix les plus bas.

La fusion actuelle de LIRA entrelace deux listes puis écarte les doublons dans `crates/milli/src/search/hybrid.rs`. La proposition additionne les contributions d’une même fiche. Elle remplace la proposition antérieure `["sort", "relevance"]` et son bonus de rang historique.

**La difficulté technique principale reste la calibration.** Un cosinus de 0,8 et un score BM25F ramené à 0,8 peuvent avoir des significations très différentes. Un poids de 20 % n’implique ni 20 % de résultats vectoriels, ni 20 % de changements de position. La mesure ci-dessous utilise une transformation simple pour rendre le test reproductible. Les échelles doivent être validées par modèle et type de données avant de fixer un défaut.

## Ce que les essais permettent de décider

Les poids sont donnés dans l’ordre texte, statistiques, sémantique. Le nDCG@10 récompense les documents jugés pertinents et leur présence en haut des dix premiers résultats. Plus il est élevé, mieux c’est. Les moyennes globales donnent le même poids à chaque requête.

| Corpus de la première moitié | Requêtes | `3 / 5 / 0` | `3 / 5 / 2` | `1 / 2 / 7` | Sens seul |
|---|---:|---:|---:|---:|---:|
| WANDS, produits | 240 | 0,738 | 0,755 | 0,787 | 0,752 |
| CQADupStack, questions similaires | 873 | 0,320 | 0,332 | 0,384 | 0,384 |
| LoTTE Lifestyle, questions sur le Web | 330 | 0,419 | 0,455 | 0,580 | 0,635 |
| TREC-COVID, résumés scientifiques | 50 | 0,622 | 0,647 | 0,715 | 0,748 |
| **Ensemble** | **1 493** | **0,419** | **0,437** | **0,503** | **0,511** |

**Comparaison prévue avant calcul.** Passer de `3 / 5 / 0` à `3 / 5 / 2` donne +0,0184 de nDCG@10 sur la première moitié, intervalle bootstrap à 95 % de +0,0149 à +0,0220. 312 requêtes progressent, 43 reculent et 1 138 gardent le même nDCG@10. Sur l’autre moitié, le gain est de +0,0207, intervalle de +0,0174 à +0,0242.

**Contrôle exploratoire.** À partir de `1 / 2 / 7`, couper les statistiques donne `1 / 0 / 7`. Le score global passe de 0,503 à 0,533. Cette observation est surtout portée par les questions. Sur l’autre moitié, avec des sujets disjoints et les poids figés avant ce second calcul, on obtient 0,513 et 0,535. La sémantique seule donne 0,507. Sur les 239 requêtes produits de cette seconde moitié, `1 / 2 / 7` et `1 / 0 / 7` donnent chacun 0,757 à trois décimales. Ces essais ne justifient aucun dosage universel. Les deux moitiés avaient déjà servi à des expériences lexicales.

**Exemples WANDS.** Pour `adjustable height artist stool`, chaque signal isolé place une réponse partielle en tête. Ensemble à `3 / 5 / 2`, ils placent le tabouret Craine jugé exact devant le Dabbs jugé partiel, 0,8370 contre 0,8353. Pour `twin bed frame`, la même activation de la sémantique fait passer une réponse partielle devant une réponse exacte. Les appréciations sont celles de WANDS. Les exemples ont été choisis après calcul pour montrer les deux situations.

### Combien de fiches faut-il recalculer ?

En rejouant le classement sur l’union des premiers résultats de chaque voie, voici le nombre de requêtes qui retrouvent exactement les dix mêmes identifiants dans le même ordre que le score exhaustif, sur 1 493 requêtes.

| Profondeur par voie | `3 / 5 / 2` | `1 / 2 / 7` |
|---|---:|---:|
| 10 | 843 | 407 |
| 50 | 1 493 | 1 478 |
| 100 | 1 493 | 1 491 |
| 200 | 1 493 | 1 493 |

Les listes initiales ont été calculées exhaustivement, y compris les cosinus. Ce contrôle isole la perte due à la limitation de la liste de candidats. Il ne mesure ni le temps de calcul ni les erreurs d’un index vectoriel approximatif. La profondeur devra dépendre entre autres du nombre de résultats demandé, des filtres et du dédoublonnage.

### Limites et prochaine décision

- Quatre corpus anglais, 380 642 documents. Vecteurs locaux `bge-small-en-v1.5`, 384 dimensions. Identifiants, ordre, nombre de lignes et empreintes des textes vérifiés pour les huit fichiers de vecteurs.
- Composante texte simplifiée, 70 % de couverture et 30 % de paires adjacentes ordonnées si disponibles. Les variantes morphologiques, corrections et préfixes ne sont pas développés ici. Cette composante ne reproduit pas tout le moteur lexical de LIRA.
- BM25F divisé par son maximum par requête et cosinus borné entre 0 et 1. Ce sont des choix de simulation. Les jugements manquants valent zéro pour le calcul. Un document non jugé peut être pertinent.
- Aucun test de latence, d’indexation ou de charge sur le serveur V2. Avant de choisir les valeurs par défaut, rejouer sur des catalogues et des requêtes en français avec fautes, identifiants et mots rares. Comparer nDCG@10, premier résultat exact, latence p95 et coût de l’index. Évaluer le modèle hybride actuel dans les mêmes conditions.

[Protocole initial](V2-Trois-signaux#protocole) · [Mesures](https://raw.githubusercontent.com/wiki/qdequele/LIRA/artifacts/relevance/2026-12-24/05-trois-signaux/mesures.csv) · [Autre moitié](https://raw.githubusercontent.com/wiki/qdequele/LIRA/artifacts/relevance/2026-12-24/05-trois-signaux/replication.csv) · [Profondeurs](https://raw.githubusercontent.com/wiki/qdequele/LIRA/artifacts/relevance/2026-12-24/05-trois-signaux/candidats.csv) · [Reproduction locale](https://raw.githubusercontent.com/wiki/qdequele/LIRA/artifacts/relevance/2026-12-24/lira-pertinence-2026-12-24.zip)

## Protocole

Question principale. En supprimant tout apport du rang de LIRA, que change le troisième signal à poids lexicaux constants ? Même moitié de test que précédemment, requêtes originales jugées des quatre tâches IRBench. Analyse exploratoire, jeux déjà connus. Variante fautes et préfixes WANDS à part. nDCG@10 linéaire par requête, gain nul si non jugé. Comparaison principale des poids texte, statistiques et sémantique (3,5,0) et (3,5,2). Intervalle bootstrap apparié stratifié par corpus, 10 000 réplications, regroupement par sujet TREC. Contrôles de sensibilité, sans optimisation des poids sur les tests, (1,0,0), (0,1,0), (0,0,1), (0,5,2), (3,0,2), (1,1,1), (1,2,7) et le classement LIRA lexical déjà mesuré.

Calcul exhaustif hors ligne, top 100 des scores strictement positifs, égalités en ordre de corpus. Les trois contributions sont calculées indépendamment sur le même document. Texte simple, 70 % de couverture des termes distincts et 30 % des paires adjacentes ordonnées quand elles existent, couverture seule sinon. Statistiques BM25F normalisé par le meilleur score statistique de la requête, k1 1,2, b 0,75, poids du premier champ ×3 sur les documents multichamps. Charabia, même liste de mots vides et même limite de dix mots utiles que le calcul précédent. Aucune correction, expansion ni préfixe automatique dans les deux composantes lexicales. Sémantique par cosinus entre vecteurs bge-small-en-v1.5 locaux, ramené entre 0 et 1 par écrêtage. Aucune pondération par l'ancien rang, aucun seuil garanti de pertinence. Pas de mesure de latence ni de consommation du moteur.

---

← [Premier modèle et fautes](V2-Premier-modele) · [Toutes les études](V2-Pertinence) · [Comparaison sans vecteurs](V2-Sans-vecteurs) →
