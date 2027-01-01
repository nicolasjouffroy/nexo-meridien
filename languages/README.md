# NEXO language catalogue
[Français](README.fr.md)
The five built-in dictionaries ship inside the HTML. The community folder contains extra languages. Italian is an early preview with 123 entries and French fallback. New contributions should use the complete template. See ../CONTRIBUTING.md.

Maintainers should review the translation and test a local import before listing a file. Add an entry to catalog.json using the Italian example. The locale must match the file name and dictionary. Set count to the number of supplied translations, keys to the current template length (1264), schema to 1 and nexo to 5.0. Increase the positive integer revision with every update. The percentage measures supplied entries, not linguistic accuracy. Publish both files on main. Keep the catalogue nonempty. The online version is read on demand from raw.githubusercontent.com. Offline users can still import a downloaded file.

Keep the keys in order. For `component_palette_channels`, use three Latin initials in red, green, blue order (RGB or RVB). Before publishing, run `python3 languages/check.py` from the repository root.
