# Meilisearch V2 · Journal des réflexions et des essais

[Revue de travail](Meilisearch-V2) · [Études de pertinence](V2-Pertinence) · [Registre des tests](Tests-and-results)

La revue présente le choix actuellement privilégié. Ce journal conserve ce qui a changé et pourquoi. Les premières entrées synthétisent les échanges disponibles et les études datées. Les résultats se rapportent aux versions et aux échantillons décrits dans chaque protocole.

## 24 décembre 2026

### Une catégorie probable peut aider au classement

**Question.** Quand une recherche ressemble à une catégorie du catalogue, faut-il appliquer automatiquement le filtre correspondant ?

**Mesure.** Sur 240 requêtes WANDS, imposer la catégorie prédite par vecteurs fait passer le nDCG@10 de 0,7376 à 0,6575. Sur 48 des 187 requêtes ayant une correspondance exacte, la catégorie prédite ne contient aucun des produits exacts connus. Avec un bonus de 10 %, le score atteint 0,7473. Une méthode sans vecteurs, fondée sur la classe la plus fréquente parmi les dix premiers résultats lexicaux, atteint 0,7554. L’ordre des deux méthodes s’inverse sur 239 autres requêtes.

**Suite proposée.** Garder les filtres choisis par l’utilisateur comme contraintes. Tester une bonification limitée des catégories inférées et laisser l’utilisateur les confirmer. Comparer les deux méthodes sur un autre catalogue avant de choisir. [Résultats et exemples](V2-Categories)

### Trois composantes réglables pour la pertinence

**Révision de la proposition.** Le [premier modèle](V2-Premier-modele) gardait une règle `relevance` et un bonus lié à l’ancien rang de LIRA. La proposition suivante expose `text`, `statistics` et `semantic` comme paramètres du score. Elle permet d’isoler ce que chaque composante apporte et de désactiver la sémantique.

**Mesure.** Sur les quatre corpus IRBench, l’ajout de la composante sémantique au mélange 3/5/0 donne +0,0184 de nDCG@10 avec les poids 3/5/2. Le gain est de +0,0207 sur l’autre moitié. Sans vecteurs, Texte + Statistiques obtient 0,4191 contre 0,4195 pour BM25F. Ces résultats ne suffisent pas à fixer des poids universels. [Trois composantes](V2-Trois-signaux) · [Huit corpus sans vecteurs](V2-Sans-vecteurs)

**Risque.** Sur les préfixes WANDS, la combinaison lexicale simplifiée est derrière le serveur configuré. Le premier contrôle sur les fautes gagne en nDCG@10 mais perd une bonne réponse en première position. Tester la saisie séparément des requêtes complètes. [Contrôle sur les fautes](V2-Premier-modele#fautes-de-frappe)

## 23 et 24 décembre 2026

### Où les statistiques aident-elles ?

Changer le départage final modifie très peu le classement. Parmi 878 couples pertinents requête–document présents dans les dix premiers de BM25F et absents des cent premiers de LIRA, 648 restent absents lorsque la recherche est limitée aux candidats des deux méthodes. Le prochain essai doit porter aussi sur la sélection des candidats.

Le barème influe sur la conclusion. Sur WANDS, 53 des 240 requêtes ne disposent d’aucun produit jugé exact. Elles expliquent 58 % de l’écart moyen entre BM25F et LIRA dans ce diagnostic. Suivre séparément les produits exacts au premier rang et les substitutions acceptables. [Comparaison des méthodes](V2-BM25) · [Diagnostic par requête](V2-Diagnostic)

### Comment traiter les formes irrégulières ?

Le test du 23 décembre compare une table par forme exacte à des liens placés sous les racines Snowball. L’ajout sous la racine peut produire des liens indésirables, par exemple entre `these` et `thesis`. Conserver la table par forme exacte comme piste et évaluer son effet sur des requêtes françaises jugées. Le microbenchmark ne couvre que la production de variantes. [Mesures](V2-Formes-irregulieres)

## Orientations antérieures reprises le 24 décembre 2026

| Sujet | Évolution de la discussion | Ce qui reste ouvert |
|---|---|---|
| Stockage | Le nouveau moteur clé-valeur devient l’évolution centrale envisagée. Le choix du moteur de stockage intéresse aussi les utilisateurs qui migrent. | Évaluer les coûts de compatibilité et le chemin de migration. |
| Fonctions activables | Garder les réglages fins pour les fonctions stables dont le coût dépend de la charge. La recherche parallèle en fait partie. | Tester chaque type de requête à saturation et en charge mixte. |
| Écritures | Ajouter `PATCH` en préservant les contrats de `POST` et `PUT`. Étudier un tampon facultatif pour les envois unitaires. | Déterminer les garanties de visibilité et de reprise. |
| Relations | Distinguer une liste de résultats groupés d’une jointure via une table d’association. | Vérifier les filtres liés, les droits et la migration de `foreignKeys`. |
| Conversation | La piste d’une architecture générale par modules a été écartée. La discussion privilégie une intégration unique côté interface et plusieurs agents configurables. | Partager les responsabilités entre le moteur et l’AI Gateway. |
| Agent par défaut | Le premier agent créé devient le défaut. On peut en changer et l’omettre dans une requête. | Définir les cas de suppression ou d’absence d’agent. |
| Éditions | Le merchandising, la personnalisation et les contrôles de trafic cités dans la [revue](Meilisearch-V2) sont destinés à l’EE. | Trancher la répartition des outils de supervision et de diagnostic. |

### Pistes abandonnées ou remplacées

Les résultats des [plages de clés lors de l’extraction](Tests-Indexing#11-extraction-caches-split-into-key-ranges-before-the-merge-dropped) et du [réglage de la file de fusion](Tests-Indexing#12-size-of-the-queue-between-the-merge-and-the-writer-dropped) restent utiles pour comprendre pourquoi ces essais ont été abandonnés. Le [retrait local de la proximité par position](Tests-Indexing#19-retire-the-experimental-positional-proximity-mode) conserve également sa trace et ses contrôles. L’abandon d’un ancien prototype de stemming doit être distingué des [essais sur le stemming à la requête](Tests-Search-and-relevance#3-query-time-stemming) et des nouvelles expériences sur les formes irrégulières.

## Comment ce journal évolue

À chaque changement d’orientation, dater la décision, expliquer ce qui l’a motivée et relier le nouveau choix à l’ancien. Quand un essai se termine, ajouter la méthode, les résultats et les limites dans le [registre des tests](Tests-and-results) et sur la page du domaine concerné. Garder les hypothèses ouvertes visibles dans la revue. Mettre à jour la référence API uniquement lorsqu’une implémentation modifie le contrat public.
