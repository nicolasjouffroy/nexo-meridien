# NEXO Méridien 5.0 · Bêta 26

[English](CHANGELOG.md) · [Accueil](README.fr.md)

## Bêta 26

- **Nouveau thème : Nothing · Dot Matrix** (dans *Inspirations Tech*, 30 thèmes au total) — modes Nuit charbon et Jour papier minéral, vignettes en verre fumé mat (`18 px`), barres et onglets en pilules (`999 px`) avec inversion noir ↔ blanc sur les états actifs, micro-signaux rouge `#D71921`, police matricielle `Doto` embarquée hors-ligne (SIL OFL 1.1) sur les chiffres clés, et décor architectural SVG original NEXO (`nothingArt`) compatible avec les fonds génératifs animés et le ciel météo du bandeau.
- **Langues** — Synchronisation des 5 langues intégrées et du modèle communautaire (1 265 clés, rétrocompatible avec les packs à 1 264 clés).

## Bêta 25

Le modèle communautaire passe de 1 139 à 1 264 entrées. Il inclut le Studio couleur, les formes, l’égaliseur, les fenêtres, la météo et la rubrique À propos. Le guide météo décrit les durées réglables. Les anciens packs restent importables.

Dans **Apparence → Animation des formes**, choisis **Animation uniquement avec la radio** pour figer les formes en pause, en sourdine ou si la station est indisponible. Quand tu changes d’onglet, NEXO suspend les animations et le VU-mètre. La radio continue de jouer.

Le bandeau météo affiche la même phase lunaire que l’agenda, avec un halo variable et des étoiles par nuit claire.


- **Studio couleur** — Compose un dégradé à trois couleurs en mode Manuel, choisis une harmonie ou explore Inspiration. Verrouille une couleur pour conserver son code exact en générant d’autres palettes.
- **Fonds et bandeau** — Essaie Plasma, Orbital ou Soie avec les effets Verre, Grain, Tramage, Demi-teinte et Dégradé. Ajuste la vitesse ou mets le mouvement en pause.
- **Radio** — L’égaliseur visuel répartit les réactions sur six bandes, des graves aux aigus. Règle la sensibilité, l’attaque et le relâchement sans modifier le son.
- **Météo** — Choisis le nombre de jours de prévision et règle séparément les heures passées et futures sur la courbe.
- **Fenêtres** — Déplace et redimensionne la fenêtre de personnalisation pour voir le fond pendant tes réglages.

Les formes complexes et les effets tramés ont été optimisés. Les curseurs sont alignés et les pistes verticales de l’égaliseur sont visibles. La régénération automatique au rythme de la musique a été retirée pour préserver la fluidité. Les ondes musicales restent disponibles.

## Bêta 24
La nouvelle rubrique À propos réunit le logo, les crédits, les liens de contribution et la vérification manuelle de version. Cette dernière consulte version.json sur GitHub à la demande. Elle est désactivée hors ligne. La documentation est maintenant disponible en anglais et en français.

## Jusqu’à la Bêta 23

Avant la mise à jour, sauvegarde tes données en JSON depuis ton ancienne version. Garde cette copie privée. Dans la nouvelle version, ouvre **Personnalisation → Sauvegarde → Importer un JSON**. L’import remplace le profil local.

## Langues et formats
- Français, anglais, espagnol, allemand et portugais du Brésil intégrés. Certains textes peuvent encore apparaître en français.
- Température, horloge 12 ou 24 heures, date, vent, précipitations et premier jour de la semaine se règlent indépendamment de la langue.
- Recherche de villes à l’international. Les prévisions suivent le fuseau de la ville. L’horloge principale garde celui de l’ordinateur. Les vacances scolaires restent françaises.
- La Bêta 23 permet de conserver plusieurs langues communautaires. Le catalogue indique le contributeur, la couverture et la compatibilité. Une révision plus récente propose une mise à jour. L’italien est une ébauche de 123 entrées sur 1 139. Les textes manquants utilisent le français.

## Tâches et notes
- Dépose un lien dans la barre de recherche pour créer une tâche. Les adresses deviennent des liens cliquables dans le carnet.
- L’onglet Tâches regroupe les priorités, échéances, répétitions, descriptions, liens et étapes. Les filtres distinguent les tâches en retard et celles à venir.
- Épingle une tâche à côté de tes applications. En Bento, coche les étapes directement sur une colonne. Dans les sept autres vues, ouvre le panneau de la vignette. À la dernière étape, choisis de terminer la tâche ou de la laisser ouverte.
- Enregistrer et fermer conserve le statut de la tâche. Les urgences disposent d’un signal lumineux désactivable dans Graphismes.
- Recherche dans le carnet, notes colorées, mise en forme, agrandissement et copie vers une tâche. Les champs et boutons de fermeture ont été réalignés.

## Sauvegarde et confidentialité
- Depuis la Bêta 22, la sauvegarde inclut la langue, les formats et la demande de reprise radio. La Bêta 23 y ajoute les dictionnaires installés. Une ancienne sauvegarde sans réglages linguistiques conserve ceux du navigateur de destination.
- L’import accepte des fichiers jusqu’à 20 Mo. Certains logos incompatibles peuvent être remplacés. Jusqu’à 120 favoris radio valides sont restaurés. Les caches temporaires restent sur l’appareil.
- Après import, les actualités restent désactivées. Vérifie les autorisations météo. La reprise radio demande une action avant la lecture.
