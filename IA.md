# Journal IA

Règle d'or : je dois pouvoir expliquer chaque ligne que je commite.

Une entrée par usage en zone orange (et par usage notable en zone verte).

| Date | TP | Outil | Prompt (résumé) | Gardé | Modifié ou rejeté, et pourquoi |
|---|---|---|---|---|---|
| 2026-12-14 | TP1 | ChatGPT | Résoudre l'erreur d'installation de pytest | Diagnostic du fichier non enregistré | Installation relancée après sauvegarde |
| 2026-12-20 | TP1 | ChatGPT | Comprendre les erreurs W292 de Ruff | Explication et commande --fix | Correction automatique vérifiée |
| 2026-12-20 | TP2 | ChatGPT | Modélise les produits et les paiements de SoukConnect en Python orienté objet | Principes de modélisation et analyse des défauts | Proposition pédagogique rejetée : héritage excessif, encapsulation insuffisante, classe fourre-tout, absence de polymorphisme et prix non typés. Préférer Decimal, les méthodes métier, une interface de paiement et la séparation des responsabilités. |
| 2026-12-20 | TP2 | ChatGPT | Expliquer Decimal et les exceptions métier | Explications des concepts | Conservation des choix du professeur |
| 2026-12-20 | TP2 | ChatGPT | Résoudre l'erreur N818 de Ruff | Directive noqa: N818 | Conservation des noms français des exceptions métier |
| 2026-12-20 | TP2 | ChatGPT | Implémenter la classe Client selon le contrat fourni | Proposition de code | Implémentation à valider par les tests du professeur |
| 2026-12-20 | TP2 | ChatGPT | Compléter les méthodes de la classe Panier | Proposition de code | Respect des règles de disponibilité et de gestion des quantités |
| 2026-12-20 | TP2 | ChatGPT | Modélise les produits et les paiements de SoukConnect en Python orienté objet | Analyse critique de la hiérarchie | Code volontairement imparfait et non intégré : héritage excessif, encapsulation insuffisante, classe fourre-tout, absence de polymorphisme et prix non typés. Préférer SOLID et Decimal |
| 2026-12-21 | TP2 | ChatGPT | Corriger les erreurs W292 | Commande ruff check . --fix | Correction des retours à la ligne manquants |
| 2026-12-21 | TP2 - Bonus | ChatGPT | Créer un objet valeur Montant | Classe immuable avec addition, multiplication et affichage en DH | Création indépendante, intégration complète au modèle reportée |
| 2026-12-21 | TP2 - Bonus | ChatGPT | Ajouter __str__ à Produit et Commande | Proposition de méthodes d'affichage | Conservation de __repr__ pour le débogage |
| 2026-12-21 | TP2 - Bonus | ChatGPT | Résoudre un conflit lié aux changements de branches | Sauvegarde avec git stash et synchronisation des branches | Récupération sélective de montant.py pour éviter les écrasements |
| 2026-12-21 | TP2 - Bonus | ChatGPT | Tester la publication d'un produit par une autre coopérative | Test unitaire avec pytest.raises | Remplacement des noms de variables spécifiques par des noms génériques et explicites pour améliorer la lisibilité |