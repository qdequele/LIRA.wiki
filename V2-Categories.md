# Déduire une catégorie pour mieux classer les produits

[Revue V2](Meilisearch-V2) · [Sept études](V2-Pertinence) · [Mesures CSV](https://raw.githubusercontent.com/wiki/qdequele/LIRA/artifacts/relevance/2026-12-24/07-categories/scores.csv) · [Reproduction](V2-Reproduction#essai-07)

> Essai exploratoire du 24 décembre 2026. Une catégorie déduite automatiquement peut modifier un score. Les filtres explicites et les droits d’accès restent obligatoires.

**Essai exploratoire sur WANDS · 24 décembre 2026**
[Protocole](V2-Categories#protocole) · [Mesures](https://raw.githubusercontent.com/wiki/qdequele/LIRA/artifacts/relevance/2026-12-24/07-categories/scores.csv) · [Par requête](https://raw.githubusercontent.com/wiki/qdequele/LIRA/artifacts/relevance/2026-12-24/07-categories/requetes.csv) · [Écarts appariés](https://raw.githubusercontent.com/wiki/qdequele/LIRA/artifacts/relevance/2026-12-24/07-categories/ecarts.csv) · [Reproduction locale](https://raw.githubusercontent.com/wiki/qdequele/LIRA/artifacts/relevance/2026-12-24/lira-pertinence-2026-12-24.zip)

**Décision proposée pour la V2.** Conserver les filtres explicites comme contraintes obligatoires. Lorsqu’une catégorie est seulement déduite, relever légèrement le score des fiches compatibles et laisser l’utilisateur la confirmer. Commencer par une option par index sur les attributs choisis. La qualité de cette déduction relève de la recherche générale en Community Edition. Les promotions commerciales restent une décision distincte.

## Ce qui a été mesuré

Les 42 994 fiches du catalogue WANDS possèdent 601 valeurs distinctes de `product_class`. Certaines fiches sont multiclasse et 2 852 n’ont aucune classe. Pour chaque classe, la simulation calcule la moyenne normalisée des vecteurs de ses fiches. À la recherche, le vecteur de la requête est comparé à ces 601 moyennes. La classe la plus proche reçoit soit un bonus de 10 % sur le score de chaque fiche correspondante, soit un filtre obligatoire.

Le classement de départ réutilise la simulation précédente de Text + Statistics, avec les poids 3 et 5. Il combine la couverture des mots, les paires de mots adjacents et BM25F. Il ne contient aucun score sémantique par document. Une variante supplémentaire reprend les trois signaux avec les poids 3, 5 et 2. Aucune variante ne modifie la requête, n’en retire les mots reconnus ou ne réintroduit un document sans correspondance dans le classement lexical.

### Résultats sur la même moitié de test que précédemment

Le nDCG@10 tient compte de l’ordre des dix premières fiches. Une fiche exacte vaut 2 et une fiche partielle vaut 1. Le rappel à 100 est la proportion moyenne de produits jugés pertinents retrouvés parmi les cent premiers résultats.

| Variante | nDCG@10 | Produit exact en premier | Rappel à 100 | Requêtes vides |
|---|---:|---:|---:|---:|
| Text + Statistics | 0,7376 | 51,25 % | 37,80 % | 1 |
| Classe sémantique obligatoire | 0,6575 | 40,83 % | 26,05 % | 8 |
| Bonus de 10 % sur la classe sémantique | 0,7473 | 51,67 % | 38,37 % | 1 |
| Même bonus si la meilleure classe se détache | 0,7457 | 52,92 % | 38,28 % | 1 |
| Bonus de 10 % sur la classe la plus fréquente du top 10 lexical | 0,7554 | 52,08 % | 38,40 % | 1 |

La comparaison est appariée sur 240 requêtes. Le bonus sémantique améliore le nDCG@10 de 55 recherches, en dégrade 30 et laisse le score inchangé sur 155. Le gain moyen est de +0,0097, avec un intervalle bootstrap à 95 % de +0,0006 à +0,0189. Le filtre obligatoire perd 0,0801, avec un intervalle de −0,1180 à −0,0429.

Sur 187 requêtes ayant au moins un article jugé exact, la classe prédite ne contient **aucun produit exact pour 48 requêtes**. L’imposer supprimerait tous les bons choix connus dans ces cas. Même en limitant la décision aux 118 requêtes où les deux classes de tête sont les plus éloignées, dix des cent requêtes ayant une correspondance exacte perdraient toutes leurs correspondances exactes. La différence de similarité entre deux catégories ne suffit pas à garantir l’intention.

### La solution la moins coûteuse à évaluer en premier

Le contrôle sans vecteurs compte les occurrences de chaque classe parmi les dix premiers résultats lexicaux, puis applique une seule fois le même bonus de 10 % à cette classe sur les candidats lexicaux. Le vote est calculé avant le bonus. Il n’est pas répété après le reclassement.

| Échantillon | Départ | Classe déduite par vecteurs | Classe du top 10 lexical | Filtre obligatoire déduit par vecteurs |
|---|---:|---:|---:|---:|
| 240 recherches de test | 0,7376 | 0,7473 | 0,7554 | 0,6575 |
| 239 autres recherches | 0,7171 | 0,7321 | 0,7285 | 0,6641 |
| 479 recherches réunies | 0,7274 | 0,7397 | 0,7420 | 0,6608 |

Les deux méthodes de déduction changent d’ordre entre les moitiés. Sur les 479 observations, leur différence moyenne de −0,0023 en faveur du vote lexical a un intervalle de −0,0099 à +0,0056. Aucune des deux méthodes ne gagne clairement. Le vote lexical ne nécessite pas d’embedder, mais peut amplifier une erreur commune aux premières fiches. La méthode sémantique peut détecter une autre catégorie.

### Si la sémantique participe déjà au classement des fiches

Sur les 240 recherches de test, le mélange Text + Statistics + Semantic passe de 0,7551 à 0,7576 avec le bonus sémantique. L’intervalle du gain va de −0,0069 à +0,0115. Le gain supplémentaire reste incertain sur cette moitié. Dans un contrôle exploratoire qui accorde le bonus seulement lorsque les deux méthodes désignent la même classe, on obtient 0,7616. Les deux méthodes concordent sur 135 recherches. Les résultats par sous-groupe sont dans les fichiers détaillés.

## Deux exemples observés

| Recherche | Classe sémantique | Classe dominante du top 10 lexical | Effet observé |
|---|---|---|---|
| `adjustable height artist stool` | Office Stools | Bar Stools | Le bonus sémantique fait passer le tabouret Craine jugé exact devant le Dabbs jugé partiel. Le nDCG@10 passe de 0,884 à 1,000. |
| `entertainment console` | Sofa & Console Tables | TV Stands & Entertainment Centers | La classe sémantique exclurait les 187 produits annotés exacts. La classe dominante du top 10 en contient 181. Le bonus lexical place un meuble TV exact devant une table console partielle. |

Ces exemples ont été sélectionnés après mesure pour montrer les deux situations. Une requête sur un objet peut aussi rechercher ses accessoires. Une couleur, une marque ou une négation peut modifier entièrement le sens. Ces dimensions restent à évaluer.

## Contrat produit proposé

- Le développeur autorise les champs utilisables pour les suggestions, par exemple `category`, `color` et `brand`. Le moteur respecte les droits du demandeur et tous les filtres transmis par l’application avant de calculer les catégories dominantes.
- Un filtre deviné influence uniquement l’ordre. Le moteur peut renvoyer les valeurs retenues dans `suggestedFilters` pour les rendre visibles dans l’interface. Une action explicite les transforme en contraintes dans `filter`. La recherche doit ignorer toute hypothèse qui contredit une contrainte explicite.
- Plafonner le bonus cumulé. La simulation n’a évalué qu’une catégorie et un coefficient de 1,10. Transformer deux ou trois indices corrélés en multiplicateurs successifs risquerait de surpondérer une intuition unique.
- Préserver les mots de départ. À la frappe, le bonus vectoriel n’améliore pas les 237 préfixes synthétiques testés en moyenne, de 0,4475 à 0,4449. Pour un prix ou une taille explicite, traiter les nombres et les unités séparément. Ne pas inventer une borne à partir de « pas cher ».
- Avec des vecteurs, prévoir un coût d’encodage de la requête et de préparation des représentations de classes. La simulation utilise des vecteurs existants des produits pour construire ces classes. Le vote lexical évite ce besoin. La latence n’a pas été mesurée.

## Portée

Cette simulation s’appuie sur un catalogue anglais, un attribut, un modèle d’embedding et des annotations incomplètes. Elle ne constitue pas un essai du serveur LIRA en production. Les intervalles sont descriptifs, sans correction pour essais multiples. L’archive contient les résultats par requête et les calculs, sans les données brutes ni les vecteurs. Le contrôle réplique les scores de départ des expériences antérieures sur 1 006 recherches originales et variantes. Aucun changement dans le dépôt.

## Protocole

**Protocole fixé le 24 décembre 2026 avant le calcul des écarts.** Simulation exploratoire hors ligne sur les mêmes données WANDS que les essais précédents. Les jugements et les résultats des classements de départ avaient déjà été consultés.

1. Reprendre le classement lexical `Text + Statistics` de l’essai précédent (poids 3 et 5, sans proximité vectorielle entre requête et document dans la note de départ). Recalculer les 42 994 scores pour chaque requête. Le volet texte simule la couverture et les paires de mots adjacents. La composante statistique utilise BM25F normalisé, le nom pesant 3.
2. Pour chacune des 601 valeurs de `product_class`, calculer la moyenne des vecteurs unitaires des produits de cette classe, puis la normaliser. Un produit multiclasse contribue à chaque valeur. Les vecteurs préexistants de BGE small en v1.5 représentent le nom, la classe et la description. Aucune annotation de pertinence ne participe à cette déduction. Ces moyennes nécessitent des vecteurs documentaires à la construction. Elles ne constituent pas une mesure de la recherche sur les libellés de classes seuls.
3. Déduire une seule classe par le plus grand cosinus entre la requête et les 601 vecteurs. Conserver tous les mots de la recherche. Comparer à l’identique le classement initial, une multiplication du score par 1,10 pour les produits de cette classe et la restriction obligatoire à cette classe. Aucune restriction sur le nombre de candidats avant filtrage. Dans la voie lexicale, un produit initialement sans correspondance reste à zéro dans les trois cas.
4. Essai secondaire de prudence. Appliquer le bonus ou la restriction seulement si l’écart entre les deux meilleures classes dépasse la médiane des écarts sur les 240 requêtes d’origine de l’autre moitié. Ce seuil est calculé sans les jugements. Cette marge ne représente pas une probabilité. Autre témoin peu coûteux, majorer de 10 % les produits de la classe la plus fréquente parmi les dix premiers résultats lexicaux, sans vecteurs. Départager les égalités sur la classe par ordre alphabétique.
5. Contrôle avec le mélange de scores lexical et vectoriel déjà utilisé (3/5/2). Mesurer si la classe apporte encore quelque chose quand le cosinus requête-produit est déjà dans la note. Les classements doivent reproduire ceux du test antérieur.
6. Mesure principale sur les 240 requêtes originales de test. nDCG@10 linéaire, réponses exactes à 2, partielles à 1, non annotées ou hors sujet à 0. Suivre aussi les premières réponses exactes et le rappel à 100. Comparaison appariée, 10 000 tirages bootstrap par requête. Séparer les 239 requêtes évaluables de l’autre moitié et les variantes artificielles. Aucune optimisation du coefficient, du seuil, du modèle ou du nombre de classes retenues sur les résultats.

---

← [Comparaison sans vecteurs](V2-Sans-vecteurs) · [Toutes les études](V2-Pertinence)
