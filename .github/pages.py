"""A person's page, built from SITE's engine at the pin (`SITE.json`) over their variant (`person/`).

    python3 .github/pages.py fetch <engine>                 the pin's artifacts into <engine>, each sha256 verified
    python3 .github/pages.py build <engine> <person> <out>  the variant's laws, then the engine's `shell-site` over it

Standard library only, so a runner needs nothing but Python. Every refusal is a 🆘 row and a nonzero exit: a page is
never published from an engine that is not the pinned one, nor from a variant that breaks its own laws.
"""

import hashlib
import json
import os
import subprocess
import sys
import tarfile
import urllib.request
from pathlib import Path

PIN = Path(__file__).resolve().parent.parent / "SITE.json"


def refuse(*atoms):
    print("🆘 · " + " · ".join(str(a) for a in atoms), file=sys.stderr)
    sys.exit(1)


def say(*atoms):
    print("🆗 · " + " · ".join(str(a) for a in atoms), flush=True)


def load(path):
    try:
        return json.loads(Path(path).read_text(encoding="utf-8"))
    except (OSError, ValueError) as e:
        refuse(path, e)


def download(name, url, sha256, into):
    if not url or not sha256:
        refuse("SITE.json", f"{name} is not pinned", "the pin names no URL and sha256 for it")
    with urllib.request.urlopen(url) as r:
        body = r.read()
    got = hashlib.sha256(body).hexdigest()
    if got != sha256:
        refuse("SITE.json", name, f"sha256 {got}", f"the pin says {sha256}", url)
    (into / name).write_bytes(body)
    say(name, sha256[:12], url)
    return into / name


def fetch(engine):
    pin = load(PIN)
    engine = Path(engine)
    engine.mkdir(parents=True, exist_ok=True)
    if not pin.get("release"):
        refuse("SITE.json", "the engine is not published yet",
               "SITE publishes no release of site.wasm and shell-site: its source is private and QUINE ships only "
               "attested heads", "this page builds the day SITE.json names that release")
    for a in pin["artifacts"]:
        download(a["name"], a.get("url"), a.get("sha256"), engine)
    runner = pin.get("runner")
    if runner:
        archive = download(Path(runner["url"]).name, runner["url"], runner["sha256"], engine)
        with tarfile.open(archive) as t:
            member = t.getmember(runner["path"])
            member.name = runner["name"]
            t.extract(member, engine, filter="data")
        os.chmod(engine / runner["name"], 0o755)
        archive.unlink()


def laws(person):
    """What a variant holds before the engine sees it: its page, its bundle's files, the letters its desktop shows."""
    page = load(person / "PAGE.json")
    if page.get("schema") != "shell-page/1" or not page.get("title"):
        refuse(person / "PAGE.json", "a page is shell-page/1 with a title")
    for name, path in (page.get("beside") or {}).items():
        if "/" in name or not (person / path).is_file():
            refuse(person / "PAGE.json", f"beside {name}", f"{path} is no file of the variant, or {name} is a path")
    files = load(person / "bundle.json").get("files") or refuse(person / "bundle.json", "it lists no files")
    for f in files:
        if not (person / f).is_file():
            refuse(person / "bundle.json", f"{f} is listed and missing")
    if "DESKTOP.json" not in files:
        refuse(person / "bundle.json", "DESKTOP.json is not bundled", "the desktop is the page")
    shown = [d["NOUN"] for d in load(person / "DESKTOP.json").get("DATA", []) if d.get("type") == "GESTALT"]
    for noun in shown:
        if noun not in files:
            refuse(person / "DESKTOP.json", f"it shows {noun}", "which bundle.json does not carry")
    say("person", f"{len(files)} files bundled", f"{len(shown)} letters on the desktop")


def denies(person, out):
    """No byte the page ships says a word the variant denies (`DENIES.json`)."""
    words = load(person / "DENIES.json").get("denies") or []
    for at in sorted(p for p in out.rglob("*") if p.is_file()):
        body = at.read_bytes()
        for w in words:
            if w.encode() in body:
                refuse(at.relative_to(out), f"says {w!r}", "which DENIES.json denies")
    say("denies", f"{len(words)} words", "none shipped")


def build(engine, person, out):
    engine, person, out = (Path(p).resolve() for p in (engine, person, out))
    laws(person)
    module = engine / "site.wasm"
    if (engine / "shell-site.wasm").is_file():
        # WASI sees only what it is handed: the engine, the variant and where the page goes, each at its own path.
        out.parent.mkdir(parents=True, exist_ok=True)
        dirs = [a for d in (engine, person, out.parent) for a in ("--dir", f"{d}::{d}")]
        argv = [str(engine / "wasmtime"), "run", *dirs, str(engine / "shell-site.wasm")]
    else:
        argv = [str(engine / "shell-site")]
    done = subprocess.run(argv + [str(person), str(out), f"--module={module}"])
    if done.returncode:
        refuse("shell-site", f"exit {done.returncode}")
    denies(person, out)


def main(args):
    match args:
        case ["fetch", engine]:
            fetch(engine)
        case ["build", engine, person, out]:
            build(engine, person, out)
        case _:
            refuse("pages.py", "fetch <engine> · build <engine> <person> <out>")


if __name__ == "__main__":
    main(sys.argv[1:])
