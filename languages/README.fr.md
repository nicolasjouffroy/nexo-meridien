# Catalogue des langues de NEXO

[English](README.md) · [Contribuer](../CONTRIBUTING.fr.md)

Le HTML contient les cinq langues intégrées. Le dossier community accueille les autres traductions. L’italien est une ébauche de 123 entrées avec le français en complément. Pour une nouvelle langue, utilise le modèle complet.

Avant publication, relis la traduction et teste l’import local. Ajoute une entrée dans catalog.json sur le modèle de l’italien. Le code locale doit correspondre au nom du fichier et au dictionnaire. Indique le nombre de traductions dans count, la taille du modèle dans keys (1 264), la valeur 1 dans schema et 5.0 dans nexo. Augmente revision à chaque mise à jour. Le pourcentage indique la couverture, sans évaluer la qualité linguistique.

Publie les deux fichiers sur main et garde au moins une entrée. NEXO consulte raw.githubusercontent.com sur demande. L’import manuel reste disponible hors ligne.

Conserve les clés et leur ordre. Pour `component_palette_channels`, utilise trois initiales latines dans l’ordre rouge, vert, bleu (RVB ou RGB). Avant publication, lance `python3 languages/check.py` depuis la racine du dépôt.
