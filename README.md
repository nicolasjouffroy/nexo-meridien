# NEXO Méridien

NEXO Méridien est une page d’accueil personnalisable qui réunit favoris, notes et agenda. Son code a été généré à 100 % par IA, à partir de choix de conception et de tests réalisés par une personne.

Le projet repose sur un principe simple. **Un seul fichier HTML** doit suffire pour ouvrir NEXO dans un navigateur, sans installation ni compte. Les données personnelles restent enregistrées dans le navigateur et peuvent être exportées pour changer de poste. La météo et la radio sont des services en ligne facultatifs.

[![Visa · Infinite de jour avec la radio et les deux VU-mètres](captures/visa-jour.png)](captures/visa-jour.png)

*Démonstration avec des favoris fictifs, une radio simulée et des prévisions fictives pour Paris. Clique sur une image pour l’agrandir.*

| Agenda | Météo détaillée |
| --- | --- |
| [![Calendrier et tâches du jour](captures/agenda.png)](captures/agenda.png) | [![Prévisions à quatre jours](captures/meteo.png)](captures/meteo.png) |

<details>
<summary>Comparer 10 thèmes de jour et de nuit</summary>

#### Apple · Titanium II

| Jour | Nuit |
| --- | --- |
| [![Apple · Titanium II de jour](captures/apple-jour.png)](captures/apple-jour.png) | [![Apple · Titanium II de nuit](captures/apple-nuit.png)](captures/apple-nuit.png) |

#### Google · Material 3 Expressive

| Jour | Nuit |
| --- | --- |
| [![Google · Material 3 Expressive de jour](captures/google-jour.png)](captures/google-jour.png) | [![Google · Material 3 Expressive de nuit](captures/google-nuit.png)](captures/google-nuit.png) |

#### Amazon · Prime

| Jour | Nuit |
| --- | --- |
| [![Amazon · Prime de jour](captures/amazon-jour.png)](captures/amazon-jour.png) | [![Amazon · Prime de nuit](captures/amazon-nuit.png)](captures/amazon-nuit.png) |

#### Facebook · Social

| Jour | Nuit |
| --- | --- |
| [![Facebook · Social de jour](captures/facebook-jour.png)](captures/facebook-jour.png) | [![Facebook · Social de nuit](captures/facebook-nuit.png)](captures/facebook-nuit.png) |

#### Microsoft · Fluent 2

| Jour | Nuit |
| --- | --- |
| [![Microsoft · Fluent 2 de jour](captures/microsoft-jour.png)](captures/microsoft-jour.png) | [![Microsoft · Fluent 2 de nuit](captures/microsoft-nuit.png)](captures/microsoft-nuit.png) |

#### AMD · Ryzen

| Jour | Nuit |
| --- | --- |
| [![AMD · Ryzen de jour](captures/amd-jour.png)](captures/amd-jour.png) | [![AMD · Ryzen de nuit](captures/amd-nuit.png)](captures/amd-nuit.png) |

#### Visa · Infinite

| Jour | Nuit |
| --- | --- |
| [![Visa · Infinite de jour](captures/visa-jour.png)](captures/visa-jour.png) | [![Visa · Infinite de nuit](captures/visa-nuit.png)](captures/visa-nuit.png) |

#### IBM · Carbon

| Jour | Nuit |
| --- | --- |
| [![IBM · Carbon de jour](captures/ibm-jour.png)](captures/ibm-jour.png) | [![IBM · Carbon de nuit](captures/ibm-nuit.png)](captures/ibm-nuit.png) |

#### Atmospheric Glass

| Jour | Nuit |
| --- | --- |
| [![Atmospheric Glass de jour](captures/glass-jour.png)](captures/glass-jour.png) | [![Atmospheric Glass de nuit](captures/glass-nuit.png)](captures/glass-nuit.png) |

#### Atlas

| Jour | Nuit |
| --- | --- |
| [![Atlas de jour](captures/atlas-jour.png)](captures/atlas-jour.png) | [![Atlas de nuit](captures/atlas-nuit.png)](captures/atlas-nuit.png) |

</details>

| Zen · Jour | Zen · Nuit |
| --- | --- |
| [![Zen clair](captures/zen-clair.png)](captures/zen-clair.png) | [![Zen sombre](captures/zen-sombre.png)](captures/zen-sombre.png) |

## Personnalisation

| Mode clair | Mode sombre |
| --- | --- |
| [![Apparence · Thèmes de jour et de nuit, flou et intensité](captures/parametres-apparence.png)](captures/parametres-apparence.png) | [![Vignettes · Formes, espacement et aperçu](captures/parametres-vignettes.png)](captures/parametres-vignettes.png) |
| **Apparence** · Visa Infinite | **Vignettes** · Google Material 3 |
| [![Météo · Courbe et simulation de pluie](captures/parametres-meteo.png)](captures/parametres-meteo.png) | [![Graphismes · Profils de performance et animations](captures/parametres-graphismes.png)](captures/parametres-graphismes.png) |
| **Météo** · Apple Titanium II | **Graphismes** · Atmospheric Glass |

## Démarrer en une minute

1. Sur GitHub, ouvre [index.html](index.html) et clique sur **Download raw file**. Tu peux aussi choisir **Code → Download ZIP** et extraire l’archive.
2. Ouvre le fichier HTML dans ton navigateur. Garde-le au même emplacement pour retrouver plus facilement tes réglages.
3. Fais glisser un lien depuis une autre fenêtre sur NEXO. Vérifie le nom et l’adresse, coche **Épingler**, puis clique sur **Enregistrer**.
4. Appuie sur **Espace**, tape quelques lettres, choisis une vignette avec les flèches et valide avec **Entrée**.

Le bouton **?** sous la recherche ouvre le guide. Tu peux aussi saisir `/ guide`.

## À essayer

| Pour… | Essaie… |
| --- | --- |
| Retrouver tes favoris existants | Paramètres → Sauvegarde → Importer favoris |
| Revenir aux épinglés | Clique dans le vide sous la grille |
| Changer la présentation | Choisis parmi huit vues, dont Liste, Colonnes et Bento |
| Adapter les couleurs au soleil | Choisis une ville puis Apparence → Automatique · Soleil |
| Ajouter un rappel au carnet | Saisis `/ tâche Rendre les livres` |
| Calculer sans connexion | Saisis `20% de 85` ou `100 km en mi` |
| Afficher l’horloge en grand | Saisis `/ zen`, puis Échap pour revenir |

## Données et confidentialité

Les favoris, notes, tâches et préférences sont conservés dans le stockage local du navigateur. Il n’y a pas de synchronisation automatique entre appareils. Avec un fichier local, le comportement du stockage peut varier selon le navigateur et le chemin du fichier.

**Avant toute mise à jour**, utilise **Paramètres → Sauvegarde → Sauvegarder en JSON**. Pour restaurer tes données, choisis **Importer un JSON**. La restauration remplace les données locales. L’import de favoris, lui, ajoute des liens.

Les sauvegardes JSON et les copies HTML personnelles contiennent des données en clair. Garde-les privées. Pour partager NEXO, choisis **Exporter la version vierge**.

### Services en ligne

Dans **Paramètres → Confidentialité**, tu peux suspendre les services intégrés avec le mode hors ligne ou gérer leurs autorisations séparément.

| Fonction | Services contactés |
| --- | --- |
| Recherche de commune | geo.api.gouv.fr |
| Prévisions et courbe météo | MET Norway et Open-Meteo, avec les coordonnées de la commune |
| Radio mondiale | Radio Browser pour l’annuaire et les stations pour l’audio |
| Actualités | Franceinfo et ministère de l’Économie |

Les liens et recherches Web que tu ouvres contactent les sites choisis. L’import assisté par IA est facultatif. Si tu transmets le fichier préparé à un assistant externe, tu lui communiques les favoris qu’il contient.

## Repères techniques

Le fichier HTML contient les styles, le JavaScript, les icônes et les polices. Aucun outil de compilation requis. Si tu modifies le script intégré, recalcule son empreinte SHA-256 dans la politique de sécurité du contenu (CSP) avant de tester.

Les notices de licence d’IBM Plex, Outfit, Lucide, Feather et SunCalc figurent dans le fichier HTML. Les noms des thèmes désignent des inspirations graphiques sans affiliation avec les marques citées.
