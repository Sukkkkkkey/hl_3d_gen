"""Offline audit of checked-in kernels, budgets, links and aggregate results."""
import csv
import hashlib
import json
from pathlib import Path
import re
import statistics
import quickjs
from generate import ROOT, programs, frequencies


def check_links():
    pages = [*ROOT.glob("*.md"), *ROOT.glob("*/*.md"), *ROOT.glob("*/*/*.md")]
    links = []
    for page in pages:
        if any(part.startswith(".") for part in page.relative_to(ROOT).parts):
            continue
        for href in re.findall(r"\]\(([^)]+)\)", page.read_text(encoding="utf-8")):
            if href.startswith(("https://", "http://", "#")):
                continue
            links.append((page, href.split("#")[0]))
    launcher = ROOT / "index.html"
    menu = re.findall(r'<option value="([^"]+)"', launcher.read_text(encoding="utf-8"))
    assert len(menu) == len(set(menu)) >= 18
    links.extend((launcher, href) for href in menu)
    missing = [(str(p.relative_to(ROOT)), href) for p, href in links
               if not (p.parent / href).exists()]
    assert not missing, missing
    print(f"{len(links)} local links checked, {len(menu)} demos")


def check_results():
    assert sum(frequencies()) == 52472
    for path, tag, field, targets in (
        ("dec31/metrics.csv", "generator", "MMD2", dict(hl3=.165176, plus=.138773, candidate=.128556)),
        ("arena31/classes.csv", "entry", "test_mmd2", dict(a3=.091642, b2=.095039)),
        ("struct31/per-class.csv", "program", "mmd2",
         dict(pool=.084282, equal=.078769, parts=.078473, guard=.080181)),
        ("micro31/per-class.csv", "program", "mmd2",
         dict(b1=.279214, b2=.150118, b4=.129877, j1=.169032, j2=.117870, j4=.109303))
    ):
        with (ROOT / "results" / path).open(encoding="utf-8") as stream:
            rows = [r for r in csv.DictReader(stream) if r.get("split", "test") == "test"]
        for name, expected in targets.items():
            group = [r for r in rows if r[tag] == name]
            assert len(group) == len({r["class"] for r in group}) == 55
            score = statistics.mean(float(r[field]) for r in group)
            assert abs(score - expected) < .00000051, (path, name, score)
    print("55 classes and test means verified")


def check_models():
    paths = programs()
    for stage, prefix in (("arena31", "arena-"), ("struct31", ""), ("micro31", "")):
        record = json.loads((ROOT / "results" / stage / "freeze.json").read_bytes())
        for tag, digest in record["sha256"].items():
            source = paths[prefix+tag].read_bytes()
            assert hashlib.sha256(source).hexdigest() == digest, (stage, tag)
            if stage == "micro31":
                assert len(source) <= int(tag[-1]) * 1000, tag
    sizes = {"mini3d.js": 7009, "mini3d.html": 9583, "full55/v2.html": 9799,
             "full55/v3.html": 8088, "full55/hl3.js": 9917, "full55/v2.js": 7117,
             "micro/j1.js": 995, "micro/j2.js": 1994, "micro/j4.js": 3995,
             "micro/series.html": 9448, "micro/trio.html": 9532, "structure/snap.html": 9805}
    for path, size in sizes.items():
        assert (ROOT / path).stat().st_size == size, path
    paths["v1"] = ROOT / "mini3d.js"
    total = 0
    for name, path in paths.items():
        ctx = quickjs.Context()
        ctx.eval(path.read_text(encoding="utf-8"))
        check = ctx.eval("""
            (c => {
                const [v,f] = generate(c,399);
                const triple = a => Array.isArray(a) && a.length === 3;
                return v.length > 0 && f.length > 0 &&
                    v.every(p => triple(p) && p.every(Number.isFinite)) &&
                    f.every(t => triple(t) && new Set(t).size === 3 &&
                        t.every(i => Number.isInteger(i) && i >= 0 && i < v.length)) &&
                    JSON.stringify([v,f]) === JSON.stringify(generate(c,399));
            })
        """)
        for label in range(16 if name == "v1" else 55):
            assert check(label), (name, label)
            total += 1
    print(f"{len(paths)} generators and {total} deterministic meshes checked")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run without -O so checks are enabled")
    check_models()
    check_results()
    check_links()
