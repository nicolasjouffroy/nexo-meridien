# NEXO Méridien · Guide de reprise technique

## Reprendre le développement

### Version publiée

**5.0 Bêta 26** · build 26 · branche `main` · [application en ligne](https://nicolasjouffroy.github.io/nexo-meridien/)

Nouveauté Bêta 26 : ajout du thème **Nothing · Dot Matrix** (index `29`, 30 thèmes / 10 systèmes de design), police `Doto` WOFF2 embarquée (SIL OFL 1.1), 1 265 clés i18n (rétrocompatible 1 264 clés).

Le [commit applicatif 3d1f154](https://github.com/nicolasjouffroy/nexo-meridien/commit/3d1f1543b88166ed9a52f28ec2e08e952f6a2b5e) synchronise les langues et le modèle communautaire.

### Vérification des traductions à chaque publication

Exécuter `python3 languages/check.py` depuis la racine du dépôt. Le contrôle compare les cinq fichiers JSON avec les dictionnaires embarqués, vérifie le modèle français, les clés des composants, le catalogue, les packs communautaires et l’empreinte CSP. Il ne juge pas la qualité des traductions.

Les 1 264 clés comprennent 125 libellés de composants. Utiliser `nxLang.group` ou `nxLang.tr` pour ces clés, puis échapper les textes insérés dans du HTML. Ajouter les clés à la fin pour préserver les anciens imports. Tester l’export du modèle, l’import d’un fichier à 1 139 entrées et celui du nouveau modèle avec une traduction personnalisée. Les entrées absentes des anciens packs reprennent le français.

Pour vérifier si ce point de reprise est encore actuel, comparer [version.json](version.json) et le dernier commit qui touche `index.html`. Un commit de documentation peut être plus récent.

```sh
git fetch origin main
git log -1 --oneline origin/main -- index.html
git status --short
git diff HEAD -- index.html
```

### Animation des formes et veille automatique · Bêta 25

- Pour les formes génératives, `wallMotion` accepte `on` (fond et bandeau), `background` (bandeau seul), `radio` (lecture audible) et `pause` (tout figer). Le défaut est `radio` si aucun choix n’est enregistré. Les clés `component_motion_*` sont utilisées par `wallMotionField`.
- `selectedShapeMotion` lit le choix. `radioShapesActive` autorise aussi l’aperçu temporaire « Tester ». `scheduleRibbon` suspend la boucle sans régénérer les formes. Vérifier la pause, le chargement, les erreurs, le volume nul et la reprise.
- Quand le navigateur masque la page, `syncVisibility` suspend les minuteries de l’horloge, des actualités et de la météo. `syncSkyVisibility` gère le ciel et `radioVizSync` les visualisations. La lecture audio reste indépendante.
- Test de reprise sous Chromium avec un flux local et deux cycles de visibilité simulés. Vérifier que les quatre minuteries passent à zéro puis reviennent à quatre, que la lecture avance et que les mêmes éléments de forme sont conservés. Si la radio est arrêtée en arrière-plan, le mode radio doit rester immobile au retour.

### Lune du bandeau météo · Bêta 25

- Chercher `moonForDay(t)`. L’agenda (`astro`) et le bandeau (`skyLayer`) utilisent la même référence quotidienne, à 11 h UTC. Le bandeau choisit la date de la ville météo avec `wxDay(Date.now())`.
- SunCalc calcule la fraction éclairée hors ligne. Le croissant change de côté selon la phase. Le halo varie avec l’éclairement et les étoiles apparaissent par nuit claire. Les pictogrammes de prévision restent indépendants.
- Repère vérifié dans Chromium pour la date du 1er janvier 2027 — dernier croissant, 33,7 % arrondis à 34 %. Les quatre phases principales ont aussi été simulées.

### Expériences et performances

La régénération complète des formes au rythme de la musique a été retirée. Les essais ont provoqué des pics de charge, des saccades et parfois un arrêt de l’effet. Conserver les ondes et l’égaliseur visuel à six bandes, qui modulent le mouvement sans changer le son. Si cette piste est reprise, mesurer le temps de rendu sur une écoute prolongée avant de la proposer par défaut.

Pour tester les performances, comparer une forme simple à Plasma ou Orbital, puis activer Tramage ou Demi-teinte avec la radio. Vérifier la pause et la reprise. Le flou des cinq effets est appliqué une fois sur `#ambient[data-finish]`. Tester à 0, 60 et 160 px.

### Règles pour les prochaines versions

1. Préserver le fichier HTML autonome, la confidentialité et la compatibilité des sauvegardes. Tester une restauration avec des données fictives.
2. Traduire chaque nouveauté dès son ajout en français, anglais, espagnol, allemand et portugais du Brésil. Inclure les infobulles, libellés accessibles, erreurs et aperçus. Synchroniser les clés de `nxLang` avec les fichiers de [languages](languages/) et le modèle communautaire. Vérifier aussi les dictionnaires locaux des composants.
3. Vérifier les thèmes clairs et sombres, le survol, le focus clavier, les fenêtres redimensionnées et les libellés longs. Utiliser la checklist de la section 6 avant de publier.
4. À chaque bêta, synchroniser `version.json`, « À propos », le contrôle de version et les noms des exports. Actualiser les README et journaux en français et en anglais, puis ce guide. Distinguer les changements locaux, les commits sur GitHub et le déploiement vérifié sur Pages.

---

> Document de reprise technique généré en lecture seule depuis `index.html` (~1,38 Mo, application monolithique mono-fichier HTML/CSS/JS, 0 étape de build).
> **Convention** : aucun numéro de ligne n'est utilisé ; toutes les références sont des **ancres exactes recherchables** dans `index.html`.

---

## 1. Carte d'identité technique

### Rôle et fonctionnalités clés
Page de démarrage / poste de travail personnel **hors-ligne d'abord (offline-first)** et **orienté confidentialité**, encapsulé dans un unique fichier HTML autonome :
- **Lanceur d'applications** : vignettes organisées par catégories personnalisables (couleurs, icônes, ordre), 8 vues (`Grille`, `Liste`, `Compact`, `Icônes`, `Grandes`, `Colonnes`, `Minimaliste`, `Bento`), pagination auto par pages de 80 au-delà de 120 vignettes, drag & drop temps réel, dépôt de liens externes, sélection/suppression en masse (`bulkMode`), accès rapide clavier numéroté (`Ctrl + Maj`).
- **Palette de commandes unifiée (`#cmdPalette`)** : recherche floue (Damerau-Levenshtein), commandes `/ …` (thèmes, modes, vues, radio, tâches, notes, Mode Zen, guide), recherche Web `? …`, calculatrice à descente récursive (0 `eval`) et convertisseur d'unités hors-ligne `= …`.
- **Tableau de tâches (`#workBoard`) & Carnet (`#book`)** : onglet dédié `#workTab` avec priorités, échéances, récurrences, sous-étapes, liens cliquables, notes enrichies (`bkFormat`) et annulation temporaire (`#workUndo`).
- **Radio mondiale & Égaliseur visuel** : lecteur audio hybride CORS/fallback (`radioCorsAudio` / `radioPlainAudio`), VU-mètre canvas (`#radioVu`), filigrane typographique géant (`#radioBackdrop`), égaliseur visuel 6 bandes (`cleanEQ` / `updateEQ`) modulant le fond, reprise au retour (`offerRadioReturn`).
- **Mode Zen (`body.zenMode`)** : scène d'ambiance épurée (horloge à chiffres déroulants `#zenClock`, titre radio, VU-mètre miroir, dock, plein écran, masquage auto du curseur et de `#zenHint` après 5 s).
- **Météo, ciel dynamique & calendrier** : météo 7 jours + courbe 96 h interactive (`#trend`), ciel animé sur 2 canvas (`#sky-back`, `#sky-banner`), calculs astronomiques embarqués (`SunCalc`), fêtes du jour (`saints`), jours fériés et vacances scolaires.
- **Fil d'actualités RSS** : bandeau `#newsLine` et vue modale `#pressJournal` (opt-in explicite).
- **Apparence & 29 thèmes / 9 systèmes de design** : thèmes Jour/Nuit automatiques ou solaires (`solarSchedule`), studio couleur (`colorStudio`), fonds génératifs (`shapeFamilies`, `finish`), animations configurables (`motion41`).
- **Internationalisation (`nxLang`)** : 5 langues embarquées (`fr`, `en`, `es`, `de`, `pt-BR`), packs communautaires téléchargeables, import/export de traductions JSON.
- **Sauvegarde, migration & Import IA** : export/import JSON (avec `portable22`), copie HTML vierge ou personnelle (via `#seed`), import favoris navigateur (HTML Chrome/Firefox/Edge + JSON natif Firefox), workflow Import IA sans clé API (`.html/.json` → `.md` → JSON).

### Dépendances externes & mode de fonctionnement
- **Aucune dépendance runtime CDN / npm / framework** : HTML/CSS/JS Vanilla, polices (`Plex`, `PlexMono`, `Outfit`) embarquées en `data:font/woff2;base64`, icônes Lucide / Simple Icons / pictogrammes embarquées en SVG inline dans `const I` et `Object.assign(I, ...)`, moteur astronomique `SunCalc` intégré.
- **Mode hors-ligne strict par défaut** : toutes les connexions externes sont bloquées tant que l'utilisateur ne les active pas par service (`allowed(service)` vérifie `S.network.offline` et les flags `places`, `forecast`, `radio`, `press.on`).
- **CSP stricte** (ancre : `<meta http-equiv="Content-Security-Policy"`) :
  - `default-src 'none'`; `script-src 'sha256-...'`; `script-src-attr 'none'`; `style-src 'unsafe-inline'`; `font-src data:`; `img-src data: blob:`; `media-src https: http:`; `base-uri 'none'`; `object-src 'none'`; `form-action 'none'`.
  - **Domaine(s) autorisés en `connect-src`** :
    - `https://raw.githubusercontent.com/nicolasjouffroy/nexo-meridien/main/version.json` (vérification manuelle de mise à jour dans `about24`)
    - `https://raw.githubusercontent.com/nicolasjouffroy/nexo-meridien/main/languages/` (catalogue/packs langues communautaires dans `nxLang`)
    - `https://www.franceinfo.fr`, `https://www.economie.gouv.fr` (RSS `endpoints.news`)
    - `https://geo.api.gouv.fr`, `https://geocoding-api.open-meteo.com` (recherche de ville `endpoints.places`)
    - `https://api.met.no`, `https://api.open-meteo.com` (prévisions et courbe 96 h `endpoints.forecast`)
    - `https://fr1.api.radio-browser.info`, `https://de1.api.radio-browser.info`, `https://at1.api.radio-browser.info` (annuaire `endpoints.radio`)
  - `meta name="referrer" content="no-referrer"` et `x-dns-prefetch-control: off`.

---

## 2. Cartographie du fichier (ordre d'apparition)

### Découpage séquentiel
1. **En-tête `<head>`** — ancre `<meta charset=utf-8>` : métadonnées, CSP SHA-256, favicon SVG Base64, licences SIL OFL (Plex, Outfit) en commentaires HTML.
2. **Feuille de styles unique `<style>` (~427 Ko)** :
   - Structure & composants de base — ancre `/* NEXO · Structure et composants */`
   - Polices embarquées — ancres `@font-face{font-family:Plex;` et `@font-face{font-family:PlexMono;`
   - Typographie, thèmes & Atlas — ancres `/* Méridien · Typographie, thèmes et finitions */`, `/* Méridien 3 · Atlas */`
   - Sauvegarde, confidentialité, indicateurs nav — ancre `/* Fondation · sauvegarde et confidentialité */`
   - Systèmes de design dédiés : `/* Titanium II — uniquement avec la palette Apple */`, `/* Google · rôles tonals */`, `/* Méridien 3.8 · Atmospheric Glass (Aurora Night & Aurora Day) */`, `/* Microsoft · Fluent 2 (Mica, Solid, Acrylic & Smoke) */`, `/* IBM · Carbon Design System`, `/* Cohérence totale des menus, paramètres et popovers par thème */` (IBM, Fluent, Atmospheric, Apple, Google, AMD, Visa, Facebook, Amazon) + `/* Tokens par design system */` + `/* Signatures de lueur au survol par thème */`
   - Drag & drop temps réel — ancre `/* Méridien 3.8.1 · Réorganisation fluide des tuiles en temps réel */`
   - Radio (dock, panneau, filigrane + police Outfit) — ancres `/* Dock flottant (#radioDock) */`, `/* Filigrane typographique géant de la station en cours (#radioBackdrop) */`, `@font-face{font-family:Outfit;`
   - Raccourcis & accès rapide numéroté — ancres `/* Onglet Raccourcis (#keysPanel)`, `/* Accès rapide numéroté (Ctrl + Maj)`
   - Palette de commandes, Mode Zen, Drop URL, Grandes grilles, Suppression en masse — ancres `/* ═══ NEXO Méridien · Égaliseur · Palette de commandes (#cmdPalette) & Mode Zen ═══ */`, `/* Mode Zen (/ zen) · Option 1 : Scène centrale */`, `/* ─── Glisser-déposer d’un lien externe sur les vignettes ─── */`, `/* ─── Performance grandes grilles (> 120 vignettes affichées) ─── */`, `/* ─── Sélection & suppression en masse des vignettes ─── */`
   - Motion II, sélection custom `#nxList`, tableau `#workBoard` et égaliseur — ancres `/* Méridien 4.4.3 · Motion II */`, `#nxList{`, `#workBoard[hidden]`
3. **Corps HTML statique `<body>`** — ancre `<body><div id=ambient` : squelette minimaliste, licences Lucide / Simple Icons en commentaires, puis `<script id=seed type=application/json>null</script>`.
4. **Script principal unique `<script>` (~922 Ko)** — dans l'ordre exact d'apparition :
   - Utilitaires DOM, icônes de base (`const I={`, `function lucide`) et `defaults` / clé `key`
   - Temps/fuseaux (`validZone`, `frZone`, `wxZone`, `solarNoon`, `regional`)
   - Moteur i18n `const nxLang=(()=>{` (packs embarqués + gestion packs communautaires `local23` / `root23`)
   - Catalogue d'icônes étendu (`const iconMeta=` + `Object.assign(I,{`)
   - Validation, normalisation d'état & persistance (`safe`, `normalizeState`, `logoFromFile`, `initState`, `save`, `portable22`, `download`, `otherProfiles`, `installProfile`, `prepareImport`, `importFile`)
   - Réseau & confidentialité (`const endpoints=`, `allowed`, `external`, `privacyPanel`, `backupPanel`)
   - Table de commandes (`const commands=`), gestionnaire de panneaux/modales (`bindPaneEvents`, `prefsWindow`, `modal`)
   - Thèmes, palettes, générateurs de décors & calculs solaires (`const themes=`, `titaniumArt`…`ibmArt`, `solarSchedule`, `paint`, `syncMode`, `appearance`, `tick`)
   - Ambiance, Studio couleur, Égaliseur visuel & formes génératives (`wallColors`, `colorStudio`, `cleanEQ`, `eqUI`, `updateEQ`, `setAmbient`, `shapeFamilies`, `drift`)
   - Effets optiques / survol (`opticalBeam`, `mountRay`, `surfaceMotion`)
   - Tableau de tâches `#workBoard` (`boardTab`, `boardCard`, `openFloat`, `boardRender`, `boardUndo`, `boardToggle`)
   - Grille principale, recherche, alphabet, FLIP, drag & drop (`captureGrid`, `settleGrid`, `draw`, `refreshResults`, `renderTiles`, `startLiveDrag`)
   - Formulaires, préférences, Guide NEXO & À propos (`iconPanel`, `appForm`, `arrangePrefs`, `openNexoGuide`, `about24`, `settings`, `manageGroups`, `applySettings`)
   - Imports navigateur & Import IA (`parseBrowserBookmarks`, `previewEdge`, `aiParseBookmarksHtml`, `aiBuildMarkdown`, `aiExtractJson`, `openAiImport`)
   - Suppression en masse (`bulkSync`, `toggleBulkMode`), Drop URL externe (`extractDroppedLink`), `<meta name="theme-color">` (`syncThemeColor`)
   - Carnet & éditeur de tâches/notes (`bookSave`, `bookLinks`, `bkFormat`, `jobEditor`, `notes`, `renderBook`)
   - Astronomie (`SunCalc`), fêtes (`const saints=`), calendrier (`holidays`, `calendarView`, `renderMonth`)
   - Accès rapide clavier (`hintOpen`, `hintLaunch`) & `document.onkeydown`
   - Météo, courbe 96 h & géocodage (`wxJSON`, `parseWeather`, `drawTrend`, `openHour`, `syncTrend`, `syncWeather`, `citySearch`, `weatherDetails`, `dailyStrip`)
   - Presse RSS (`const feeds=`, `const beats=`, `collectPress`, `syncPress`, `journal`)
   - Ciel animé 2 canvas (`skyLayer`, `refreshSky`)
   - Radio mondiale & VU-mètre (`radioCfg`, `radioEnsureAnalyser`, `radioVizSync`, `renderRadioBackdrop`, `syncRadioBackdropPos`, `renderRadioDock`, `offerRadioReturn`, `radioPlay`, `openRadio`, `renderRadioPanel`)
   - Micro-animations (`rollValue`, `changeLight`, `installTips`, `const motion41=(()=>{`)
   - **Boot principal** : `initState();draw();initCategoryLine();backupReady=true;trackBackup();syncSkyVisibility();syncVisibility();offerRadioReturn()`
   - Palette de commandes & Mode Zen (`cmdToast`, `zenEnter`, `zenExit`, `CMD_UNITS`, `cmdEvalMath`, `cmdBuildCatalog`, `cmdBuildItems`, `cmdRender`, `cmdRefresh`, `cmdHandleKey`)
   - IIFE de menus `<select>` personnalisés `#nxList` (ancre `list=document.createElement('div');list.id='nxList'`)

### Zones lourdes à ignorer en lecture (économie de contexte)
Ces lignes uniques ou blocs massifs ne contiennent **aucune logique métier** et doivent être sautés lors des recherches/lectures :
- `@font-face{font-family:Plex;` (~61 Ko, WOFF2 Base64 sur 1 ligne)
- `@font-face{font-family:PlexMono;` (~20 Ko, WOFF2 Base64 sur 1 ligne)
- `@font-face{font-family:Outfit;` (~38 Ko, WOFF2 Base64 sur 1 ligne)
- `const packs={"fr":{...` (~257 Ko sur 1 ligne minifiée — dictionnaires i18n `fr`, `en`, `es`, `de`, `pt-BR`)
- `const local23={"entries":` (~3,8 Ko sur 1 ligne — pack italien local exemple)
- `const iconMeta={"ico-google":` (~9 Ko sur 1 ligne) et le bloc `Object.assign(I,{` (~213 icônes SVG inline, dont `ico-huggingface` ~4,8 Ko et `ico-linux` ~5,5 Ko)
- `const saints=[[` (~11,6 Ko sur 1 ligne — calendrier des prénoms par mois/jour)
- Les blocs de licences en commentaires HTML (SIL OFL dans `<head>`, MIT Lucide / CC0 Simple Icons avant `<script id=seed>`).

---

## 3. Interface : DOM statique vs DOM généré en JS

### DOM statique présent dans `<body>`
- **Arrière-plans** : `#ambient` (3 `<span>` de halos), `<canvas id="sky-back">`.
- **Bandeau principal (`main > section`)** :
  - Décors : `#relief`, `#waves` (3 `<span>`), `<canvas id="sky-banner">`.
  - Bloc gauche : `<h1 id=greet>`, `<button id=date data-action="calendar">`, `<button id=dayStrip>`.
  - Bloc central (`#commands`) : `#bar` (`<input id=q>`, `#barChips` avec 3 boutons `data-qprefix="/", "? ", "= "`, `<kbd>Espace</kbd>`), `#actions` (vide en statique, rempli par JS).
  - Bloc droit (`#localInfo`) : `<button id=weather data-action="weather">`, `#time`, `#week`.
  - Courbe météo : `#trend` (`hidden`), `#trendTip` (`hidden`).
- **Bande de lecture (`#readingBand`)** :
  - `#newsLine` (`hidden`) : `#journalBtn`, `#headline`, `#latestNews`, boutons `.stepNews`.
  - `<nav>` (onglets catégories + `#workTab`, remplis en JS).
  - `.toolbar` : `<h2>Applications</h2>`, `#count`, `<aside>` (barre alphabet), `<select id=sort>`, `<select id=view>`, `<button id=viewBtn>`.
- **Zones de contenu principal** : `#anchor`, `#resultInfo`, `#resultVoice`, `#workBoard` (`hidden`), `#grid`, `#workUndo` (`hidden`), `#status`.
- **Popovers, modale unique & couches globales (hors `<main>`)** :
  - `<div popover id=menuView>` (`#layouts`, `#quickCols`, `#colsText`, `#density`, `#gapText`)
  - `<dialog>` unique (`#title`, `#modalCross`, `#content`) — partagée par toutes les fenêtres modales
  - `#cmdPalette` (`hidden`), `#cmdToast` (`hidden`), `#bulkBar` (`hidden`, `#bkCount`, `#bkAll`, `#bkNone`, `#bkDel`, `#bkDone`)
  - `#dropUrlHint` (`hidden`), `#zenHint` (`hidden`, `#zenExitBtn`, `#zenFsBtn`), `#zenClock` (`hidden`, `.zcTime`, `.zcMeta`)
  - `#radioBackdrop`, `<canvas id="radioVu" hidden>`, `#radioDock` (`hidden`).
- **Données embarquées** : `<script id=seed type=application/json>null</script>`.

### DOM généré dynamiquement en JS (fonctions clés → conteneurs cibles)
| Fonction JS | Conteneur cible | Contenu généré |
|---|---|---|
| `draw()` | `nav`, `#actions`, `aside` | Onglets catégories (`Toutes`, `★ Épinglés`, `#workTab`, groupes, `Masquées`), boutons d'action du bandeau, barre alphabétique |
| `renderTiles()` | `#grid`, `#gridMore` | Cartes `<article data-i="...">` (paginées à 80 si `visible.length > 120`), état vide `#edgeStart`, barre de pagination `#gridMore` |
| `boardRender()` / `boardCard()` | `#workBoard`, `#jobFloat` | Cartes tâches `.workCard` avec sous-étapes, priorités, actions ; popover détail `#jobFloat` (`createElement` au boot) |
| `modal(t, h)` | `dialog #title`, `#content` | Toutes les vues modales : `settings()`, `appearance()`, `appForm()`, `manageGroups()`, `notes()` / `renderBook()`, `calendarView()` / `renderMonth()`, `weatherDetails()`, `openHour()`, `journal()`, `openRadio()` / `renderRadioPanel()`, `openAiImport()`, `previewEdge()`, `openNexoGuide()`, `openPrivacy()`, `restoreLocal()`, `prepareImport()` |
| `cmdRender()` | `#cmdPalette` | Sections, items `.cmdItem` (actions, thèmes, calculs, conversions, stations), pied raccourcis |
| `renderRadioDock()` / `renderRadioBackdrop()` | `#radioDock`, `#radioBackdrop` | Barre lecteur radio 3 colonnes, titre géant `.rbTitle` (découpé en `<span class="rbCh">` en mode `rhythm`) |
| `offerRadioReturn()` | `document.body` (`#radioReturn`) | Bannière de reprise d'écoute radio créée dynamiquement via `createElement` |
| `drawTrend()` / `renderWeather()` | `#trend`, `#weather`, `#trendTip` | SVG courbe température 96 h, repères solaires/jours, infobulle horaire |
| `mountRay()` / `opticalBeam()` | `#grid`, `#sampleTiles`, `#workBoard` | Surcouches éphémères `svg.nxRay`, `svg.nxRay.rayOuter`, `canvas.nxOptic` |
| IIFE `#nxList` | `document.body` (`#nxList`) | Menu déroulant custom remplaçant les `<select>` natifs (`role="listbox"` / `[role=option]`) |
| `installTips()` | `document.body` (`#mxTip`) | Popover d'info-bulles stylisées remplaçant les `title` natifs |

### Règles CSS structurantes & classes dynamiques
- **Variables de base (sur `body` / `body.light`, pas `:root`)** : `--bg`, `--panel`, `--line`, `--ink`, `--mut`, `--accent`, `--radius`, `--cols`, `--gap`, `--zoom`, `--mark`, `--c`, `--fog`, `--strength`, `--mx-time`, `--mx-ease`.
- **Tokens unifiés par système de design** (ancre `/* Tokens par design system */`) : `--ui-r-modal`, `--ui-r-panel`, `--ui-r-ctrl`, `--ui-r-btn`, `--ui-r-chk`, `--ui-bg-modal`, `--ui-bg-panel`, `--ui-bg-ctrl`, `--ui-border`, `--ui-border-strong`, `--ui-blur-modal`.
- **Classes de thèmes/langages sur `<body>`** : `light`, `atlas`, `tech`, `mono`, `signature`, `titanium`, `pixel`, `fluent`, `ibm`, `atmospheric`, `ryzen`, `visa`, `facebook`, `amazon`.
- **Classes d'état sur `<body>`** : `workMode`, `zenMode`, `zenIdle`, `radioOn`, `bulkMode`, `urlDragging`, `draggingTile`, `focus`, `finding`, `gridMany`, `asleep`, `live`, `overdue`, `picked`, `preview`, `targetGroup`, `mx-on`, `mx-icons`, `mx-panels`, `mx-nav`, `mx-away`, `mx-depart`.
- **Attributs `data-*` clés** : `#grid[data-hover="beam|classic|satin|signature|magnetic"]`, `#grid[data-skin]`, `#grid[data-shape]`, `#radioBackdrop[data-anim="sheen|breathe|rhythm|still"]`, `#dayStrip[data-backup="due|late"]`.
- **Responsive** : 40 règles `@media` couvrant les breakpoints majeurs (`1550px`, `1250px`, `1150px`, `950px`, `720px`, `660px`, `540px`, `420px`), `pointer: coarse`, `hover: none`, `prefers-reduced-motion: reduce` et `forced-colors`.

---

## 4. État, données & persistance (Contrat critique)

### Variables d'état globales (dans `<script>`)
- `S` (`object`) : **source unique de vérité persistée** (clonée de `defaults` puis normalisée par `normalizeState`).
- Navigation & grille : `cat` (`string`, défaut `'★ Épinglés'`, `''` = Toutes, `'Masquées'` = masquées), `letter` (`string`), `edit` (`boolean`), `visible` (`Array<App>`), `drag` (`number|undefined`), `appIndex` (`Map`), `categoryStyleIndex` (`Map`), `bulkMode` (`boolean`), `bulkSel` (`Set<number>`).
- Radio : `radioCurrent` (`Station|null`), `radioStatus` (`'idle'|'loading'|'playing'|'paused'|'error'`), `radioError` (`string`), `radioQueue` (`Array`), `radioTab` (`string`), `radioPreset` (`string`), `radioChars` (`Array`), `radioVizRaf` (`number`).
- Palette, Zen & Hints : `cmdItems` (`Array`), `cmdIndex` (`number`), `zenEnteredAt` (`number`), `hintActive`/`hintPinned` (`boolean`), `hintBuf` (`string`), `hintCards` (`Array`).
- Carnet & Tâches : `bookTab` (`number`), `bkQuery` (`string`), `board` (`#workBoard`), `floatingJob` (`Task|undefined`), `undoState` (`object|null`).
- **Expositions sur `window`** : `window.SunCalc`, `window.commitTheme`, `window._gridPage`, `window._gridPageSig`, `window._gridShowAll`.

### Persistance (`localStorage` / `sessionStorage` ; 0 `IndexedDB`, 0 cookies)
- **`key` (`localStorage`)** : `'nexo:v3:' + location.pathname.replace(/\/NEXO-Meridien-(?:3|4)(?:\.\d+)+\.html$/i, '/NEXO-Meridien-v3.html')` — stocke l'objet complet `S` sérialisé en JSON.
- **`slot` (`localStorage`)** : `'nexo:preview5:language:' + location.pathname` — `{ choice, installed, formats }` géré par `nxLang`.
- **`backupKey` (`localStorage`)** : `key + ':backup-v1'` — métadonnées de rappel de sauvegarde (`at`, `changes`, `sig`).
- **`wxKey` (`localStorage`)** : `key + '-weather'` — cache météo (`{ id, data }`).
- **`trendKey` (`localStorage`)** : `key + ':trend4'` — cache courbe 96 h (`{ id, stamp, h }`).
- **`pressKey` (`localStorage`)** : `key + ':pressDirect'` — cache articles RSS.
- **`radioOpenKey` (`localStorage`)** : `key + ':radio-open'` — URL de la dernière radio en cours si `S.radio.resumeOnOpen`.
- **Fenêtres flottantes (`localStorage`)** : `'nexo-' + kind + '-window-1'` (position/taille mémorisée par `prefsWindow`).
- **`sessionStorage`** : `'nexo-last-shape'` (dernière forme générative), `radioReturnKey` (`key + ':radio-reload'`, URL radio avant rechargement de page).

### Schéma JSON réel (`S` — validé par `normalizeState` et exporté par `download`)
```json
{
  "name": "string",
  "memo": "string (migré vers pages[] si non vide)",
  "apps": [
    {
      "n": "string (requis)",
      "u": "http(s)://... (requis, validé par safe())",
      "g": "string (catégorie)",
      "icon": "string (clé présente dans I, défaut 'globe')",
      "desc": "string (opt)",
      "tags": "string (opt)",
      "color": "#rrggbb (opt)",
      "ownColor": false,
      "pin": false,
      "hide": false,
      "same": false,
      "pic": "data:image/(png|webp);base64,... (opt, <=128px, validLogo)",
      "hits": 0, "add": 0, "last": 0
    }
  ],
  "categories": ["string"],
  "categoryStyles": [{ "name": "string", "auto": true, "color": "#rrggbb", "icon": "string" }],
  "recentIcons": ["string (max 10)"],
  "tasks": [
    {
      "n": "string", "desc": "string", "repeat": 0,
      "steps": [{ "name": "string", "done": false }],
      "pin": false, "done": false, "priority": 0, "due": "YYYY-MM-DD|''"
    }
  ],
  "pages": [{ "title": "string", "text": "string", "pin": false, "color": "#rrggbb", "updated": 0 }],
  "city": { "name": "string", "dep": "string", "lat": 0, "lon": 0, "tz": "Europe/Paris" },
  "press": { "on": false, "confirmed": false, "ids": [0], "custom": "string", "minutes": 60 },
  "network": { "offline": false, "places": false, "forecast": false, "radio": false },
  "radio": {
    "favs": [{ "id": "", "name": "", "url": "", "country": "", "cc": "", "tag": "", "bitrate": 0, "custom": false }],
    "vol": 0.75, "muted": false, "last": null, "compact": false,
    "backdrop": true, "resumeOnOpen": false, "vu": false, "backdropAnim": "sheen"
  },
  "mode": "auto|solar|day|night|system", "dayTheme": 19, "nightTheme": 19,
  "dayAccent": "#rrggbb", "nightAccent": "#rrggbb", "sunrise": "HH:MM", "sunset": "HH:MM",
  "riseOffset": 0, "setOffset": 0, "margins": { "left": 0, "right": 0, "linked": true },
  "view": 0, "sort": 0, "cols": 5, "gap": 12, "radius": 16, "zoom": 135, "alpha": 1,
  "categoryOrder": "manual", "letterMode": "hybrid", "tileStyle": "adaptive", "tileMotion": "soft",
  "hoverStyle": "beam", "beamStyle": "comet", "beamColor": "auto", "beamPower": 70,
  "beamTail": 45, "beamWidth": 24, "beamSpread": 40, "beamPeriod": 40,
  "pace": "balanced", "motion": "balanced", "motionStyle": "adaptive", "fps": 30,
  "motionIcons": true, "motionPanels": true, "motionNav": true, "jobPulse": true,
  "ambient": true, "followMouse": true, "ribbon": true, "forceRibbon": false, "focus": false,
  "seconds": true, "taskTab": true, "showStrip": true, "weather": true, "zone": "A",
  "fog": 60, "techFog": 0, "strength": 23, "styleGlow": "generated", "wallMotion": "radio",
  "wallPalette": "theme", "wallStops": ["#...", "#...", "#..."], "wallPulse": true,
  "wallSpeed": 100, "wavePower": 65, "finish": "none", "geometry": "random", "varyArt": true,
  "shapeSeed": 0, "layoutStyle": 0, "wallFavorites": [], "studio": { "mode": 0, "rule": 0, "tone": 0, "hue": 0, "locks": 0 },
  "visualEQ": { "mode": 0, "custom": [0,0,0,0,0,0,0,0,0] },
  "skyPower": "soft", "skyZone": "both", "curve": "live", "curveHeight": "dynamic",
  "skyIcons": "dynamic", "chartPast": 48, "chartFuture": 48, "wxCount": 4, "backupDays": 7
}
```
> **Export JSON (`download(false)`)** : ajoute la clé racine `portable22: { version: 1, language: nxLang.snapshot(), resume: boolean }`, restaurée par `installProfile(next, true, portable)` lors de `prepareImport()`.
> **Copie HTML personnelle (`download(true, false)`)** : injecte `JSON.stringify(S)` dans `#seed` (sans `portable22`).

---

## 5. Logique métier & flux clés

### Regroupement des fonctions structurantes par domaine
- **Boot, état & persistance** : `initState`, `normalizeState`, `save`, `commit`, `installProfile`, `undoImport`, `download`, `prepareImport`, `importFile`, `otherProfiles`, `trackBackup`, `portable22`.
- **Grille & navigation** : `draw`, `refreshResults`, `renderTiles` (pagination 80 cartes + `body.gridMany`), `arrangeCards`, `captureGrid`, `settleGrid`, `choose`, `filterLetter`, `reset`, `returnToPins`, `startLiveDrag`, `toggleBulkMode` / `bulkSync`.
- **Thèmes, décors & égaliseur visuel** : `paint`, `syncMode`, `solarSchedule`, `setAmbient`, `colorStudio`, `cleanEQ`, `updateEQ`, `eqTransform`, `drift`, `moveBackground`, `mountRay`, `opticalBeam`, `surfaceMotion`, `refreshSky`, `skyLayer`, `syncThemeColor`.
- **Tâches & Carnet** : `boardRender`, `boardCard`, `boardToggle`, `boardUndo`, `openFloat`, `notes`, `renderBook`, `jobEditor`, `bkFormat`, `bookLinks`, `attachBookDrops`, `bookSave`.
- **Palette de commandes & Mode Zen** : `cmdBuildCatalog`, `cmdBuildItems`, `cmdRender`, `cmdRefresh`, `cmdExec`, `cmdHandleKey`, `cmdEvalMath`, `cmdTryConvert`, `zenEnter`, `zenExit`, `zenSyncClock`, `zenBumpHint`, `zenSyncFs`.
- **Radio mondiale** : `radioPlay`, `radioEnsureAnalyser`, `radioVizSync`, `renderRadioDock`, `renderRadioBackdrop`, `syncRadioBackdropPos`, `openRadio`, `renderRadioPanel`, `offerRadioReturn`, `loadRadioExplore`, `loadRadioSearch`.
- **Météo, calendrier & presse** : `syncWeather`, `syncTrend`, `drawTrend`, `openHour`, `citySearch`, `weatherDetails`, `dailyStrip`, `calendarView`, `renderMonth`, `syncPress`, `collectPress`, `journal`.
- **Imports & i18n** : `parseBrowserBookmarks`, `previewEdge`, `aiParseBookmarksHtml`, `aiBuildMarkdown`, `aiExtractJson`, `openAiImport`, `nxLang` (IIFE), `openNexoGuide`, `about24`.

### Flux d'exécution des 5 actions utilisateur majeures
1. **Recherche / Commande dans `#q` (Palette de commandes)**
   Saisie dans `#q` (`q.oninput`) → `cmdRefresh()` → `cmdBuildItems(q.value)` (détecte `/`, `?`, `=` ou math) → `cmdRender()` remplit `#cmdPalette` ; simultanément `refreshResults()` appelle `cmdSuppressGrid(rawQ)` pour ne pas perturber les vignettes pendant une commande/calcul → `Entrée` ou clic déclenche `cmdExec(idx)` → exécute `item.run()` (ex. `cmdSetTheme`, `zenEnter`, `cmdAddTask`, `radioPlay`) + `cmdClose(true)` + `cmdToast(...)`.
2. **Changement de catégorie ou de vue (`choose` / `showLayout`)**
   Clic sur un bouton `data-action="choose:i"` → délégation `document.addEventListener('click')` → `commands.choose(i)` → `choose(i)` met à jour `cat` et `letter=''` → `refreshResults()` → `captureGrid()` → `renderTiles()` filtre `visible`, applique la pagination (80 cartes si `> 120`), met à jour `#grid` et `body.gridMany` → `arrangeCards()` → `settleGrid()` (animation FLIP si `<= 120` cartes) → `syncRadioBackdropPos()`.
3. **Lancement d'une station radio (`radioPlay`)**
   Clic station dans `#radioPanel` ou palette → `radioPlay(st, queue)` vérifie `allowed('radio')` → tente `radioCorsAudio` (pour `AudioContext` + `AnalyserNode` réels) avec bascule silencieuse vers `radioPlainAudio` si CORS bloqué → met à jour `radioCurrent`, `S.radio.last`, `save(false)` → `renderRadioDock()` + `renderRadioBackdrop()` + `radioVizSync()` (boucle `requestAnimationFrame` alimentant `#radioVu`, `.rbCh` et `updateEQ()`).
4. **Création / édition d'une vignette (clic `+`, clic droit ou glisser-déposer d'URL)**
   Déclencheur (`newApp` / `appForm:j` / événement `drop` via `extractDroppedLink`) → `appForm(j)` ouvre `<dialog>` avec `#linkForm` + `setupIcons()` → soumission `#linkForm.onsubmit` valide `safe(u)`, convertit un éventuel logo via `logoFromFile()` → met à jour `S.apps` + `S.recentIcons` → `dlg.close()` → `resetAfterChange()` → `commit()` (`draw()` + `save()`).
5. **Import IA ou sauvegarde JSON (`openAiImport` / `prepareImport`)**
   Fichier `.html`/`.json` → `parseBrowserBookmarks()` → `aiBuildMarkdown()` génère le `.md` (avec `groups()` + clés `iconMeta`) → retour JSON collé → `aiExtractJson()` valide/normalise → prévisualisation à cases à cocher → clic `#aiApplyBtn` clone `S`, fusionne/ajoute les vignettes → `installProfile(next)` (valide par `normalizeState`, sauvegarde `undoState`, écrit `localStorage`, rappelle `draw()`/`paint()`).

### Raccourcis clavier, listeners globaux & délégation d'actions
- **Aucun `onclick="..."` inline dans le HTML** (interdit par la CSP `script-src-attr 'none'`). Toute l'interface repose sur `data-action="nom"` ou `data-action="nom:index"` intercepté par le listener global `document.addEventListener('click')` via la table fixe `const commands={...}`.
- **Raccourcis clavier globaux (`document.onkeydown` & listeners dédiés)** :
  - `Espace` ou `Ctrl + K` : sort du Mode Zen si actif, focus `#q`, ouvre la palette (`cmdRefresh`).
  - `Échap` : ferme la palette / quitte le Mode Zen / quitte `bulkMode` / annule le drag / ferme `#menuView` ou `#nxList` / revient aux épinglés (`returnToPins`).
  - `Ctrl + Maj` (maintenu ou tapé) + chiffres `1..N` : ouvre les badges numérotés (`hintOpen`) et lance la vignette (`hintLaunch`).
  - `R` : ouvre la Radio (`openRadio`) ; `M` : coupe/rétablit le son radio (`radioToggleMute`).
  - `Alt + E` : bascule le mode édition (`edit`) ; `Alt + A` : ouvre `appForm(-1)`.
  - `←` / `→` / `Début` / `Fin` / `Entrée` sur `#trend` (au survol ou au focus) : parcourt heure par heure la courbe météo 96 h (`showTrend` / `openHour`).
  - `←` / `→` / `↑` / `↓` dans `#q` (avec recherche active hors palette) : sélectionne une vignette résultat (`selectResult`) puis `Entrée` l'ouvre.
- **Listeners globaux critiques** : `pagehide` & `visibilitychange` (`flushNote`, `syncVisibility`, `scheduleRibbon`, `syncSkyVisibility`, `radioVizSync`, `mx-away`), `online` (re-tente météo), `fullscreenchange` (`zenSyncFs`), `dragenter`/`dragover`/`dragleave`/`drop` (dépôt URL externe), `pointermove` (halo ambiant, suivi souris Atlas/Tech, réapparition `#zenHint`, `surfaceMotion` sur `#grid`).

---

## 6. Zones fragiles & règles pour l'IA qui reprendra le code

### Pièges critiques & dépendances cachées
1. **CSP SHA-256 stricte (cause #1 de « page blanche »)** :
   - Tout octet modifié entre `<script>` et `</script>` invalide immédiatement la balise `<meta http-equiv="Content-Security-Policy" ... script-src 'sha256-...'>` et bloque 100 % du JS au chargement.
   - Le hash doit être calculé sur les **octets UTF-8 bruts** entre `<script>` et `</script>` en **LF pur (`\n`)**, jamais CRLF.
   - `script-src-attr 'none'` interdit tout attribut inline (`onclick=`, `onchange=`, `onerror=`).
2. **Ne jamais utiliser d'édition fragile ou de regex gloutonnes sur tout le fichier** :
   - Le fichier fait ~1,38 Mo avec des lignes uniques de 257 Ko (`const packs=`) et 61 Ko (WOFF2 Base64). Une regex avec backtracking (`[^\n\{]*`) peut figer l'outil. Toujours cibler des ancres exactes uniques (`count === 1`) et vérifier la syntaxe JS (`node --check`).
3. **Clone `cleanShell` capturé au démarrage** :
   - `const cleanShell=document.documentElement.cloneNode(true)` s'exécute au tout début de `<script>` avant les mutations DOM. Toute modification du DOM exécutée **avant** cette ligne polluerait les exports HTML vierges.
4. **Clé `localStorage` et renommage de fichier (`const key=`)** :
   - La regex actuelle ne normalise que `NEXO-Meridien-(?:3|4)(?:\.\d+)+\.html` (et `otherProfiles()` ne scanne que `[34]`). Si le fichier est renommé en `NEXO-Meridien-5.x.html`, il créera un profil isolé tant que cette regex n'inclut pas `5`.
5. **Noeuds détachés & `e.composedPath()`** :
   - Cliquer sur un bouton dans `#radioDock`, `#cmdPalette` ou `#zenHint` qui re-rend son parent (`innerHTML = ...`) détache `e.target` avant que le clic n'atteigne `document`. Les listeners globaux (notamment la sortie du Mode Zen) doivent toujours tester `e.composedPath()` et/ou `e.stopPropagation()`.
6. **Sécurité / `innerHTML` & `nxLang`** :
   - Toujours passer les chaînes utilisateur et traductions par `esc(...)` et toute URL par `safe(...)` avant injection dans `innerHTML`. Note : dans `renderBook`, le bandeau `#stored` injecte `nxLang.text(...)` sans `esc()` (à protéger si l'on touche cette zone).
7. **Performances grandes grilles & Firefox** :
   - Ne pas réactiver `perspective: 2800px` ou `rotate: var(--angle)` sur `#grid` au-delà de 120 cartes (provoque une bascule 3D déformée à 10 000 px de point de fuite et du texte flou au survol).
   - Ne pas supprimer la pagination (`GRID_PAGE_SIZE=80`) ni la garde `cards.length>120||before.size>120` dans `settleGrid()`, sous peine de saturer Firefox WebRender dès ~1 000 liens.
8. **Boîte englobante `position: fixed` & centrage** :
   - Ne pas mélanger `left: 50%` avec `getBoundingClientRect().left` sur les éléments fixes (`#radioDock`, `#radioVu`, `#zenClock`). `#zenClock .zcTime > span` (secondes) est en `position: absolute; left: 100%` pour maintenir les `:` de `HH:MM` exactement centrés.
9. **Double audio radio & CORS** :
   - Ne jamais forcer `crossOrigin="anonymous"` sur le lecteur de repli `radioPlainAudio` : de nombreux flux Shoutcast/Icecast n'envoient pas d'en-tête CORS et deviendraient muets si l'on retirait la bascule vers le signal simulé.

### Checklist courte : « Avant de modifier X, vérifie Y »
- **Avant de modifier n'importe quel JS dans `<script>`** → recalcule le SHA-256 UTF-8 (LF pur) dans `<meta http-equiv="Content-Security-Policy">` et valide par `node --check`.
- **Avant d'ajouter un bouton ou un formulaire dans du HTML généré** → utilise `data-action="..."` + `commands` ou `addEventListener` (jamais `onclick=`), et échappe toute valeur dynamique avec `esc()`.
- **Avant d'ajouter un champ persisté dans `S`** → déclare sa validation/valeur par défaut dans `normalizeState()` (et `defaults` si nécessaire), sinon il sera silencieusement supprimé à l'import/sauvegarde.
- **Avant d'ajouter une requête `fetch()` externe** → ajoute le domaine dans la CSP `connect-src`, déclare le service dans `endpoints` et protège l'appel par `allowed(service)` / `external(...)`.
- **Avant de modifier `#grid`, `.byLetter` ou `#gridMore`** → vérifie le rendu en CSS Grid (`Toutes`) **et** en Flexbox (`#grid.byLetter:not(.list)`), ainsi qu'en mode > 120 vignettes (pagination + `bulkMode`).
- **Avant de modifier les styles d'une modale, d'un `<select>` ou d'une checkbox** → vérifie la compatibilité avec les 9 langages de design (`body:is(.ibm,.fluent,.atmospheric,.titanium,.pixel,.ryzen,.visa,.facebook,.amazon)`) et le menu custom `#nxList`.
- **Avant de publier sur GitHub** → relis les URLs `raw.githubusercontent.com/...` et le lien `github.com/...` dans `nxLang` / `about24` et teste l'export *Application vierge* (`cleanShell` CSP match).
