# Your page, from one folder

This repository is a template. Your page is one folder, `person/`, and one GitHub Action builds it with SITE's engine
and publishes it to GitHub Pages. You need nothing but GitHub.

1. **Use this template.** Click *Use this template* → *Create a new repository*.
2. **Name it `<your-login>.github.io`.** That name is your page's address: `https://<your-login>.github.io`.
3. **Edit `person/`.** It is your page, as letters (see below). Commit to `main`.
4. **Publish from Actions.** In *Settings → Pages*, set *Source* to *GitHub Actions*. Every push to `main` builds and
   publishes the page (`.github/workflows/pages.yml`).

A custom domain is yours to set in *Settings → Pages*; never commit a `CNAME` here.

## What `person/` holds

It is a SITE variant, the same shape bootfile.dev's own pages are:

- `PAGE.json`: the page's title, the sources its policy allows, and the files served beside it (`shell-page/1`)
- `DESKTOP.json`: what the desktop shows: your name, then one window for each letter (`ui-gestalt/1`)
- `*.GESTALT.json`: your letters: headings, text, pairs, links (a datum's `ref`), nested letters (`ui-gestalt/1`)
- `bundle.json`: every file the page hands its engine
- `MANIFEST.json`, `ROLES.json`: the desktop's skin and words, and who may do what on it
- `DENIES.json`: words no byte of your page may say; the build refuses a page that says one
- `png/`: images served beside the page, each named in `PAGE.json` `beside`

A letter is data: no HTML and no script. A link is a datum with a `ref`; a link to another of your letters is a nested
letter that shows it (`{"type": "GESTALT", "VERB": "show", "NOUN": "WORK.GESTALT.json"}`).

The page builds before it publishes, and refuses (a 🆘 row naming why) when `bundle.json` lists a file that is missing,
the desktop shows a letter the bundle does not carry, or a shipped byte says a word `DENIES.json` denies.

## The engine

`SITE.json` pins SITE's engine: `site.wasm`, the module the page runs, and `shell-site`, which assembles the page from
`person/`, each by URL and sha256. The Action downloads exactly those bytes and refuses any other. The engine updates
when the pin moves.

**Not yet:** SITE publishes no engine release today, so `SITE.json` is a declared placeholder and the Action fails at
its first step, saying so. It builds the day the pin names that release.

## What is coming

- **GENESIS writes `person/` for you.** Sign in with GitHub on your page, pick your look, and the GITHUB plugin commits
  your variant to `<your-login>.github.io`: you never edit JSON by hand.
- **Renderers the letters wait for.** A timeline, a skill tree, PDFs, a radio and games are apps and renderers that do
  not exist yet; a letter says what it waits for (`NOT YET PAINTED`) rather than faking it.

This repository is also the template's first instance: `person/` is its WITNESS's portfolio, imported from
`Mutilar/mutilar.github.io`.

🐧
