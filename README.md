# Your page, from one folder

This repository is a template. Your page is one folder, `person/`, and one GitHub Action builds it with SITE's engine
and publishes it to GitHub Pages. You need nothing but GitHub.

1. **Use this template.** Click *Use this template* → *Create a new repository*.
2. **Name it `<your-login>.github.io`.** That name is your page's address: `https://<your-login>.github.io`.
3. **Edit `person/`.** It is your page, as letters (see below). Commit to `main`.
4. **Publish from Actions.** In *Settings → Pages*, set *Source* to *GitHub Actions*. Every push to `main` builds and
   publishes the page (`.github/workflows/pages.yml`).

A custom domain is yours to set in *Settings → Pages*; never commit a `CNAME` here.

## Checking presentation

The working-tree portfolio now selects SHELL's canonical composition web host. Assemble
the whole `person/` folder with a compatible `shell-site` and browser core built from the
same shared dependency graph, then serve that artifact with `shell web`:

```
shell-site person <assembled-site> --module=<compatible-core.wasm>
shell web <assembled-site> 7213
python3 -B .github/rust-portfolio-check.py http://127.0.0.1:7213 <capture-folder> --smoke
python3 -B .github/rust-portfolio-check.py http://127.0.0.1:7213 <capture-folder>
```

The check enables the canonical host's bootstrap, WebAssembly and service worker; layout and
operations remain Rust-owned. Smoke mode checks actual core startup, painted portrait/images,
section navigation, biography selection and return, an ordinary detail and the previous WebGL
frontier, browser history/reload and focus restoration at 1440×1000 and 390×844. The default opens
every source detail and additionally checks PDF/audio transport. Failures save the actual URL,
HTML, screenshot and browser errors. A passing run attests those checks, not complete visual
parity, all rich-surface interactions, audio playback or publication.

The earlier `shell presentation` pixel inspection server has been retired. Its
`rust-presentation-check.py` and `biography-ab-check.py` scripts retain historical biography
evidence but are not acceptance tools for this canonical route. Likewise, `presentation-check.py`
targets the superseded JavaScript folio. Do not start either old server to manufacture a passing
portfolio check. Snapshot/export remains available through `shell snapshot`.

The canonical assembled portfolio has not yet passed end-to-end acceptance. These are execution
instructions, not a claim that a compatible released engine or running preview already exists.
`python3 .github/reference-check.py <reference-source>` checks the selected introduction words,
entry identities/order, complete entry/biography image order and alt text, image bytes, accents, playlist and PDFs against an explicitly supplied
source checkout, with the Python standard library. Neither check publishes the site or claims
complete visual/interactive equivalence.

## What `person/` holds

It is a SITE variant, the same shape bootfile.dev's own pages are:

- `PAGE.json`: the page's title, the sources its policy allows, and the files served beside it (`shell-page/1`)
- `FOLIO.json`: the ordered sections, personal appearance values and hero references for SHELL's continuous-page
  composition projector (`shell-folio/1`). `PAGE.json` selects `"presentation": "composition"` and
  names `PORTFOLIO.COMPOSITION.json` as its entry; the shared engine implements the renderer.
- `DESKTOP.json`: what the desktop shows: your name, then one window for each letter (`ui-gestalt/1`)
- `*.GESTALT.json`: your letters: headings, text, pairs, links (a datum's `ref`), nested letters (`ui-gestalt/1`)
- `bundle.json`: every file the page hands its engine
- `MANIFEST.json`, `ROLES.json`: the desktop's skin and words, and who may do what on it
- `DENIES.json`: words no byte of your page may say; the build refuses a page that says one
- `png/`: images served beside the page, each named in `PAGE.json` `beside`
- `icons/`: Font Awesome Free 6.7.2 SVGs (CC BY 4.0, `icons/LICENSE.md`), rasterized by `.github/icons.py` into
  `png/fa-<name>.png`, the white masks the page's badges, pills and card lines wear as `look.icon`

A letter is data: no HTML and no script. A link is a datum with a `ref`; a link to another of your letters is a nested
letter that shows it (`{"type": "GESTALT", "VERB": "show", "NOUN": "WORK.GESTALT.json"}`).

The page builds before it publishes, and refuses (a 🆘 row naming why) when `bundle.json` lists a file that is missing,
the desktop shows a letter the bundle does not carry, or a shipped byte says a word `DENIES.json` denies.

## The engine

`SITE.json` pins SITE's engine: `site.wasm`, the module the page runs, and `shell-site`, which assembles the page from
`person/`, each by URL and sha256. The Action downloads exactly those bytes and refuses any other. The engine updates
when the pin moves.

This checkout's `SITE.json` is still a declared placeholder: its Action refuses to build until the artifacts are
pinned. A working development preview does not qualify a release; the selected engine must include the shared
folio host and document painter, and the actual assembled page must pass its presentation checks before publication.

## What is coming

- **GENESIS writes `person/` for you.** Sign in with GitHub on your page, pick your look, and the GITHUB plugin commits
  your variant to `<your-login>.github.io`: you never edit JSON by hand.
- **Remaining rich views.** Interactive timelines, skill trees, diagrams, inline PDFs and games remain incomplete.
  The web folio already paints images, provides explicit-start audio playback and links to the real PDFs; those
  working surfaces are not claims of richer renderer parity. Letters name remaining gaps rather than fake them.

This repository is also the template's first instance: `person/` is its WITNESS's portfolio, imported from
`Mutilar/mutilar.github.io`.

🐧
