# Editing DevTheChemist v6.81

## Visual editing (recommended)

1. Extract the website ZIP into a folder. Open a terminal inside it.
2. On Windows run `py serve-editor.py` (or `python serve-editor.py`). On macOS/Linux run `python3 serve-editor.py`.
3. Open `http://127.0.0.1:8000/editor.html` if the browser does not open automatically.
4. Choose Homepage, Curriculum vitae, or Wolff–Kishner reduction, then choose a section. Edit individual text fields and see the live preview on the right. Use the viewport and theme buttons to inspect the layout.
5. For figures, choose a named dark/light pair and add it to the section, move it relative to neighboring blocks, or use the HTML cursor for precise positioning. Replace image keeps the existing figure caption and placement. In the advanced HTML panel, move the complete `<figure>...</figure>` block to any desired position.
6. Click **Save to local files** to update the selected HTML file in the extracted folder. The local server saves a backup in `.editor-backups`. Alternatively **Download edited HTML** and replace the corresponding file manually. Upload the changed file(s) to GitHub and commit to main. Do not upload `.editor-backups`.

The editor can also be opened at `/editor.html` on GitHub Pages, but only the download function is available there. It cannot write to GitHub or other visitors' files. This editor does not change the published site until you commit your edited HTML. Edits to the homepage CV summary, the CV page and print CV are independent. The site's global search index is stored in `site.js`; if you make substantial text changes, update its corresponding entries there as well.

## Plain HTML editing

The three requested pages now have readable block boundaries. Search for the relevant section ID in your code editor; use VS Code Live Server (or the local server above) to preview. Main content sections in `index.html` include `about`, `cv-summary`, `projects`, `resources`, `posts`, `gallery-summary`, and `contact`. CV section IDs start with `cv-`. The Wolff–Kishner article has section IDs including `predicting-product`, `identify-reagents`, `identify-carbonyl`, `identify-scheme`, `apply-scheme`, `mechanism`, `hydrazone`, `methylene`, `summary`, and `references`.

## Wolff–Kishner figures

All 20 supplied files are stored unchanged in `assets/wolff-kishner/`, with descriptive names. The existing reference 5 illustration is also available as a dark/light pair. `figures.json` lists all pairs. The article switches sources using `data-dark-src` and `data-light-src` on one image element, rather than displaying both.

Example placement (replace the figure key and both filenames together):

```html
<figure class="reaction-source-figure reaction-source-figure--theme">
  <img src="assets/wolff-kishner/general-scheme-dark.webp"
       data-dark-src="assets/wolff-kishner/general-scheme-dark.webp"
       data-light-src="assets/wolff-kishner/general-scheme-light.webp"
       alt="General reaction scheme" loading="lazy">
  <figcaption>General reaction scheme</figcaption>
</figure>
```

The two original-paper figures `citation1light.png` and `citation2light.png` were not provided with the new images; their external source links and fallbacks are preserved. Existing desktop styles are retained; responsive improvements apply at widths of 760px or less. The new SVG sun/moon icons do not depend on the device emoji font.
