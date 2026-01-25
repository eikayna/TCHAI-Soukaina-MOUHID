\# Projet Crypto — Tchaî



\## Description

Ce projet a pour objectif de concevoir un système de transactions électroniques

avec une intégrité garantie, accessible via une API HTTP.



Projet réalisé dans le cadre du TP de cryptographie à Polytech Dijon.



\## Technologies

\- Git

\- Python

\- Flask



\## Exercice 4 — Attaque par modification des données



Dans cette version du système (Tchaî v1), les transactions sont stockées

dans un fichier JSON sans mécanisme de protection.



Il est possible de modifier directement le fichier `transactions.json`

et de changer le montant d’une transaction.



Après modification du champ `a`, le système accepte les données falsifiées

et calcule les soldes sans détecter l’attaque, ce qui montre l’absence

de mécanisme d’intégrité.

## Exercice 7 — Vérification de l’attaque

Après l’ajout du mécanisme de hachage et de la vérification d’intégrité,
la modification manuelle du fichier `transactions.json` est détectée.

Toute tentative de falsification entraîne un échec de la vérification
d’intégrité via l’action API A5.
## Exercice 8 — Attaque par suppression (double dépense)

Même avec l’utilisation d’un hash par transaction, le système reste
vulnérable à la suppression directe d’une transaction dans le fichier
de données.

La vérification d’intégrité ne détecte pas cette suppression, ce qui
peut entraîner une double dépense. Cette attaque montre la limite du
hachage simple et motive l’utilisation d’un chaînage des transactions.
## Exercice 9 — Chaînage des transactions

Le hash de chaque transaction dépend désormais du hash de la transaction
précédente. Toute modification ou suppression dans l’historique casse
la chaîne et est détectée lors de la vérification d’intégrité.

Ce mécanisme est similaire à celui utilisé dans une blockchain.
## Exercice 10 — Vérification des attaques

Lorsque des transactions chaînées existent dans le système,
toutes les attaques précédentes échouent.

La modification, la suppression ou l’ajout d’une transaction
cassent la chaîne des hashs et sont détectées par la vérification
d’intégrité.
## Exercice 11 — Attaque par ajout frauduleux

L’ajout manuel d’une transaction dans le fichier de données permet de simuler
une création frauduleuse de fonds. Cette attaque est détectée par la vérification
d’intégrité grâce au chaînage des transactions.
## Exercice 12 — Bitcoin et cryptographie

Le papier de Satoshi Nakamoto présente un système de monnaie électronique
pair-à-pair permettant d’éliminer le problème de la double dépense sans
recourir à une autorité centrale.

Le système repose sur l’utilisation de fonctions de hachage cryptographiques,
d’un chaînage des transactions et d’un mécanisme de validation distribué.
Ces principes ont été progressivement introduits dans le projet Tchaî,
notamment à travers l’ajout du hash, de la vérification d’intégrité et du
chaînage des transactions.


