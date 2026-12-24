# Meilisearch V2 · Revue de travail de LIRA

[Journal des décisions](V2-Journal) · [Études de pertinence](V2-Pertinence) · [Résultats de tous les tests](Tests-and-results) · [API actuelle](API-Reference)

**État du 24 décembre 2026.** Le changement central envisagé pour la V2 est le remplacement du moteur de stockage clé-valeur. LIRA utilise déjà ZeroDB. La revue examine ce qui justifierait de le proposer par défaut, comment préserver la compatibilité des applications et quelles fonctions laisser configurables.

Cette page présente les pistes étudiées dans le fork LIRA. Elle n’engage pas la feuille de route officielle de Meilisearch. Une **orientation** indique le choix produit privilégié à ce stade. Une **proposition** reste à évaluer. Les **mesures** renvoient à un protocole, une version et des données. La [référence API](API-Reference) décrit séparément les fonctions disponibles dans les versions documentées.

## Stockage et performances

| Sujet | Orientation | Condition de validation |
|---|---|---|
| Moteur clé-valeur | Faire du nouveau stockage la principale évolution technique de la V2. ZeroDB est le candidat utilisé dans LIRA. | Comparer les temps d’import, les coûts des petites écritures, le p95 et le p99 en lecture sous charge mixte, la mémoire et l’espace disque à données et réglages identiques. Documenter aussi les régressions. |
| Choix du moteur | Étudier le choix du moteur de stockage lors de la création d’une base. | Préciser les formats pris en charge, les tests de compatibilité et le coût de maintenance. LIRA ne lit pas directement une base LMDB. Il faut prévoir un réimport complet. |
| Options stables | Permettre l’activation explicite d’une fonction stable qui présente un compromis de ressources. Passer en revue chaque option expérimentale. | Établir le comportement par défaut, les effets d’une désactivation et les garanties de compatibilité avant de retirer la mention expérimentale. |
| Recherche parallèle | Proposer `multithreadSearch: true` pour les facettes, la recherche fédérée et les recherches multiples. L’activation serait volontaire. | Comparer les trois opérations sous saturation et pendant les écritures. Fixer la portée du réglage, le budget CPU et le comportement des requêtes imbriquées. |

Les [premières mesures de parallélisme](Tests-Search-and-relevance#5-search-requests-on-several-threads) ont montré une baisse de 45 à 60 % du p90 sous le seuil de saturation. Le débit maximal servi restait inchangé. Pour les recherches multiples, comparer aussi la [limitation du nombre de traitements concurrents](Tests-Search-and-relevance#8-local-multi-search-under-contention). Les résultats de stockage sont regroupés dans [les essais de LIRA](Tests-Storage) et [les essais de ZeroDB](Tests-ZeroDB-engine).

## Contrat API à examiner

Le point P0-04 distingue les ajouts, les changements et les suppressions envisagées. Ce tableau couvre les propositions identifiées dans la discussion. Il ne constitue pas un diff exhaustif d’OpenAPI. Les comportements historiques sont vérifiables dans les [routes documentées](API-Routes).

| Type | Interface | Effet attendu pour une application | État |
|---|---|---|---|
| Ajout | `PATCH /indexes/{index_uid}/documents` | Modifier certains champs sans renvoyer le document entier. Définir les cas de création, de valeur nulle et de modification d’un objet imbriqué. | Orientation |
| Compatibilité | `POST` et `PUT` sur cette même collection | Conserver respectivement l’ajout ou remplacement et l’ajout ou mise à jour. Les anciens clients continuent de fonctionner même si la documentation privilégie `PATCH` pour une modification partielle. | Orientation |
| Ajout | Identifiants et dates | Générer un identifiant quand il manque et alimenter `createdAt` et `updatedAt`. Définir les priorités quand le client fournit une valeur et le comportement d’une nouvelle tentative. | Proposition |
| Ajout | Regroupement des écritures | Permettre un tampon par index, désactivé par défaut. Déclencher le lot au premier seuil actif atteint parmi le nombre de documents, la taille et la durée d’attente. | Proposition |
| Ajout | Groupes de résultats | Retourner plusieurs offres d’un même produit et leur nombre. Préciser la pagination, le tri interne, les facettes et les promotions. | Proposition |
| Ajout ou évolution | Jointures par table d’association | Décrire une relation plusieurs-à-plusieurs entre deux index et filtrer sur les données reliées. Définir la cohérence des mises à jour et les permissions. | Proposition |
| Changement | Classement par `relevance` | Régler séparément le texte, les statistiques et la sémantique. L’ordre des propriétés JSON serait sans effet. | [Simulation](V2-Trois-signaux) |
| Changement | Conversation et agents | Donner à l’interface un point d’entrée unique avec un agent facultatif. Définir la transition depuis `POST /chats/{workspace_uid}/chat/completions`. | Orientation pour le choix de l’agent. Routage à préciser. |
| Retrait envisagé | `proximityPrecision: byPosition` | Conserver les mesures et la procédure de migration vers les paires de mots. | [Retrait testé sur une copie locale](Tests-Indexing#19-retire-the-experimental-positional-proximity-mode) |
| Remplacement à décider | `rankingRules`, `hybrid.semanticRatio` et `foreignKeys` | Définir la migration des index, des requêtes et des SDK avant de promettre une suppression. Les jointures et le classement sont deux décisions indépendantes. | Ouvert |

### Les écritures unitaires

LIRA [regroupe déjà certaines tâches compatibles](Tests-Indexing#22-measure-small-writes-with-automatic-batching-and-concurrent-index-batches). La proposition ajoute le contrôle du temps d’attente et de la taille du lot pour un flux de petites requêtes. Il reste à fixer quand le serveur accuse réception, comment retrouver les tâches après une panne et comment un client sait que le document est visible en recherche. Il faut mesurer le délai du premier document, même si le débit moyen du lot augmente.

Pour les résultats groupés, le [cas de deux offres du même produit dont une épinglée](Tests-Search-and-relevance#12-check-pinned-results-against-distinct-groups) fournit un premier test de non-régression. Une jointure résout une autre question, celle de la relation entre les enregistrements. La décision sur le devenir de `foreignKeys` reste ouverte.

### Les agents et MCP

Le développeur crée plusieurs agents, chacun avec ses consignes, ses compétences et une liste d’index accessibles. Le premier agent créé devient automatiquement l’agent par défaut. Cette désignation peut changer. Une requête de conversation qui ne précise aucun agent utilise le défaut courant. L’accès effectif doit respecter les droits du demandeur et ceux de l’agent.

Trois cas restent à préciser avant de figer l’API. Que se passe-t-il sans aucun agent, lors de la suppression de l’agent par défaut et lorsqu’une requête nomme un agent inconnu ? Il faut également décider ce qui relève du moteur et de l’AI Gateway. L’objectif est de limiter les allers-retours nécessaires pour obtenir les données des index et de préserver un seul point d’intégration côté interface.

Le serveur MCP envisagé permettrait aussi d’administrer les index, les documents, les réglages et les tâches. Chaque outil devra respecter des autorisations adaptées à l’opération. Le chemin de conversation doit pouvoir fonctionner sans imposer un détour par MCP.

## Pertinence

La piste actuelle combine **texte, statistiques et sémantique**. Les trois poids seraient réglables par index et, pour certains usages, par requête. La valeur zéro permettrait de désactiver la composante sémantique. Les poids mesurés sont des paramètres d’essai. Aucun jeu de poids par défaut n’a été validé.

- [Comparer le texte et les statistiques sur huit corpus](V2-Sans-vecteurs). Le gain moyen sur BM25 s’explique surtout par la prise en compte des champs. Les préfixes constituent un risque identifié.
- [Ajouter un signal sémantique](V2-Trois-signaux). Mesurer l’apport des vecteurs indépendamment du rang historique de LIRA.
- [Déduire une catégorie](V2-Categories). Tester une bonification limitée et proposer la catégorie à l’utilisateur. Un filtre choisi explicitement reste obligatoire.
- [Compléter le stemming par des formes irrégulières](V2-Formes-irregulieres). Seul le temps de génération des variantes en mémoire a été mesuré. Le bénéfice de pertinence et le coût complet restent inconnus.

## Community Edition et Enterprise Edition

Le principe proposé est de rendre accessibles en Community Edition les capacités dont un développeur a besoin pour son site, son application ou son processus de travail. L’exploitation à grande échelle, le pilotage commercial et certaines politiques d’entreprise relèvent de l’Enterprise Edition. Le tableau est une grille de discussion, sans changement de licence ni d’édition livrée.

| Capacité | Répartition envisagée | État |
|---|---|---|
| Stockage, réglages locaux de performance et recherche parallèle | CE | Proposition. Distinguer les réglages d’une instance de l’exploitation distribuée. |
| Écriture partielle, génération des identifiants et dates, tampon de documents | CE | Proposition |
| Groupes, filtres et jointures | CE | Proposition |
| Texte, BM25F, formes irrégulières, vecteurs et pertinence des catégories déduites | CE | Proposition |
| Conversation, agents et outils MCP pour les opérations disponibles dans l’édition | CE | Proposition. Respecter les permissions et l’édition de chaque opération. |
| Merchandising, promotions commerciales et personnalisation | EE | Orientation, y compris pour une seule règle commerciale |
| Limitation du débit, restrictions d’IP et de l’en-tête HTTP `Referer` | EE | Orientation pour ces contrôles de trafic |
| Supervision et diagnostics | À arbitrer | Préciser quels diagnostics de base restent accessibles en CE et quelles fonctions d’exploitation passent en EE. |

## Prochaines validations

1. Décrire le chemin de migration du stockage et le critère de choix d’un éventuel second moteur.
2. Comparer les variantes de recherche sur des requêtes de saisie, des catalogues supplémentaires et des corpus français jugés. Mesurer aussi la latence et le coût d’indexation dans le moteur.
3. Compléter le diff API lorsque les contrats sont définis. Vérifier la compatibilité des SDK, des réglages existants et des exports.

Le [journal](V2-Journal) conserve les hypothèses remplacées, les raisons des changements et les résultats qui les motivent. Les [études de pertinence](V2-Pertinence) donnent les protocoles et les données de reproduction.
