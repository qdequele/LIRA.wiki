# Pertinence de Meilisearch V2 · Sept études

[Revue V2](Meilisearch-V2) · [Journal](V2-Journal) · [Reproduire les calculs](V2-Reproduction) · [Archive ZIP](https://raw.githubusercontent.com/wiki/qdequele/LIRA/artifacts/relevance/2026-12-24/lira-pertinence-2026-12-24.zip) · [SHA-256](https://raw.githubusercontent.com/wiki/qdequele/LIRA/artifacts/relevance/2026-12-24/lira-pertinence-2026-12-24.zip.sha256)

**23 et 24 décembre 2026.** Les trois questions qui changent la conception du moteur sont la sélection des candidats, la combinaison des signaux et le traitement d’une intention incertaine. Les expériences comparent des versions précises sur des données en anglais. Le nDCG@10 récompense les documents pertinents placés en haut des dix premiers résultats. Un score de 0,75 ne signifie pas que 75 % des réponses sont correctes.

## Où les statistiques aident-elles ?

Sur 1 493 requêtes, ajouter BM25F comme dernier départage de LIRA fait passer la moyenne de 0,3193 à 0,3200. Reclasser les cent premiers résultats l’amène à 0,3726. BM25F appliqué à tous les documents atteint 0,4195. Une partie du problème survient donc avant le classement final. Le [diagnostic des candidats manquants](V2-Diagnostic) montre aussi pourquoi une réponse de substitution jugée pertinente peut faire monter le score sans satisfaire exactement la recherche.

## Que donne le mélange sans vecteurs ?

Le tableau résume [la comparaison lexicale](V2-Sans-vecteurs) sur 4 764 requêtes de test. Les deux premières colonnes de scores proviennent du serveur officiel Meilisearch CE 1.60.2. BM25, BM25F et le mélange ont été calculés hors ligne. BM25F tient compte du champ du document. La composante texte testée mesure la couverture des termes et les paires adjacentes ordonnées.

| Corpus | Requêtes | Meilisearch par défaut | Meilisearch réglé | BM25 | BM25F | Texte + Statistiques |
|---|---:|---:|---:|---:|---:|---:|
| WANDS | 240 | 0,5618 | 0,6055 | 0,6734 | 0,7279 | 0,7376 |
| CQADupStack | 873 | 0,2308 | 0,2516 | 0,3085 | 0,3164 | 0,3197 |
| LoTTE Lifestyle | 330 | 0,1293 | 0,2764 | 0,4374 | 0,4374 | 0,4195 |
| TREC-COVID Abstracts | 50 | 0,3593 | 0,4100 | 0,5983 | 0,6192 | 0,6220 |
| **Ces quatre corpus IRBench** | **1 493** | **0,2659** | **0,3193** | **0,4054** | **0,4195** | **0,4191** |
| Amazon ESCI US | 2 000 | 0,6998 | 0,7285 | 0,7170 | 0,7356 | 0,7355 |
| SciFact | 300 | 0,3775 | 0,5015 | 0,6450 | 0,6564 | 0,6604 |
| NFCorpus | 323 | 0,2568 | 0,2687 | 0,3078 | 0,3069 | 0,3040 |
| FiQA | 648 | 0,0633 | 0,1353 | 0,2295 | 0,2295 | 0,2245 |

Le mélange gagne 0,0137 face à BM25 sur les quatre corpus IRBench. Face à BM25F, l’écart de −0,0004 a un intervalle à 95 % de −0,0054 à +0,0047. Le test ne permet pas de départager ces deux derniers classements. **Sur 237 préfixes synthétiques WANDS, Meilisearch réglé reste devant, 0,5709 contre 0,4475.** Il faut protéger la saisie instantanée avant d’envisager un nouveau défaut.

## Que change la sémantique ?

En ajoutant des vecteurs de documents au mélange, passer de 3/5/0 à 3/5/2 pour Texte, Statistiques et Sémantique apporte +0,0184 sur les 1 493 requêtes IRBench et +0,0207 sur les 1 493 autres. Les résultats varient selon le corpus. [Poids et profondeur des listes candidates](V2-Trois-signaux)

Déduire une catégorie à partir d’une requête est un second usage des vecteurs. Sur WANDS, la technique choisie pour prédire cette catégorie change le résultat. Les deux échantillons donnent des ordres différents entre les bonifications. [Détails par requête et échecs](V2-Categories)

| Échantillon WANDS | Texte + Statistiques | Catégorie imposée par vecteurs | Bonus de 10 % par vecteurs | Bonus de 10 % par classe dominante des dix premiers résultats lexicaux |
|---|---:|---:|---:|---:|
| 240 recherches | 0,7376 | 0,6575 | 0,7473 | 0,7554 |
| 239 autres recherches | 0,7171 | 0,6641 | 0,7321 | 0,7285 |

## Rapports et données

| Étude | Objet | État |
|---|---|---|
| 01 · [Formes irrégulières et stemming](V2-Formes-irregulieres) | Comparer les liens par forme exacte et par racine Snowball. | Microbenchmark en mémoire |
| 02 · [TF-IDF, BM25 et BM25F](V2-BM25) | Choisir le moment où les statistiques interviennent. | LIRA et simulations |
| 03 · [Diagnostic par requête](V2-Diagnostic) | Distinguer une exclusion, un mauvais rang et l’effet du barème. | Contrôles sur plusieurs corpus |
| 04 · [Premier modèle et fautes](V2-Premier-modele) | Faire contribuer les variantes orthographiques au score. | Modèle remplacé, résultats conservés |
| 05 · [Trois composantes](V2-Trois-signaux) | Évaluer les poids et la profondeur des listes candidates. | Simulation |
| 06 · [Comparaison sans vecteurs](V2-Sans-vecteurs) | Comparer cinq méthodes sur huit corpus. | Serveur officiel et simulations |
| 07 · [Catégories déduites](V2-Categories) | Comparer un filtre obligatoire et des bonus limités. | Essai exploratoire sur WANDS |

Les pages de chaque étude donnent les mesures en CSV. Le [guide de reproduction](V2-Reproduction) précise les versions et les données attendues. Les gains de pertinence ne préjugent ni de la latence ni du coût d’indexation d’une implémentation dans LIRA.
