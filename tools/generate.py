"""Export 55-class synthetic meshes using only released source and class counts."""
import argparse
import csv
import hashlib
import os
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(ROOT / "full55"), str(ROOT)]
# base55 also supports training. This command never opens the reference corpus.
os.environ.setdefault("CORE", str(ROOT / ".work" / "data" / "core-6305b350"))
import synthetic
from base55 import Model, NAMES, SYN


def programs():
    paths = {"v2": "full55/v2.js", "v3": "full55/hl3.js",
             "plus": "refine/plus.js", "agent": "discovery/candidate.js",
             "detail": "refine/detail.js"}
    for group in ("a", "b", "c", "ref"):
        for i in range(4):
            paths[f"arena-{group}{i}"] = f"arena/{group}{i}.js"
    paths["arena-shuffle"] = "arena/shuffle.js"
    for name in "mono pool first parts tight equal guard safe joint snap".split():
        paths[name] = f"structure/{name}.js"
    for group in "abcjr":
        for i in (1, 2, 4):
            folder = f"micro/{group}" if group in "abc" else "micro"
            paths[f"{group}{i}"] = f"{folder}/{group}{i}.js"
    paths["q1"] = "micro/q1.js"
    return {k: ROOT / v for k, v in paths.items()}


def frequencies():
    with (ROOT / "results/classes.csv").open(encoding="utf-8") as stream:
        rows = list(csv.DictReader(stream))
    expected = [(str(i), s, n) for i, (s, n) in enumerate(zip(SYN, NAMES))]
    if [(r["label"], r["synset"], r["name"]) for r in rows] != expected:
        raise ValueError("class mapping mismatch")
    counts = [int(r["count"]) for r in rows]
    if len(counts) != 55 or min(counts) <= 0 or sum(counts) != 52472:
        raise ValueError("invalid class counts")
    return counts


def main():
    choices = programs()
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("version", choices=choices)
    parser.add_argument("output", type=Path, help="new output directory")
    size = parser.add_mutually_exclusive_group()
    size.add_argument("--count", type=int, default=1, help="meshes per class (default 1)")
    size.add_argument("--full", action="store_true", help="use all 52,472 class slots")
    parser.add_argument("--points", type=int, default=0, help="optional surface points per mesh")
    parser.add_argument("--seed", type=int, default=10000, help="seed of the first class")
    args = parser.parse_args()
    args.stride = 10000
    if args.full:
        args.count = None
    elif not 1 <= args.count <= args.stride:
        parser.error("--count must be in 1..10000")
    if args.points < 0 or not 0 <= args.seed <= 2**31 - len(SYN)*args.stride:
        parser.error("negative point count or seed outside supported range")
    source = choices[args.version].read_bytes()
    compiled = Model(source.decode("utf-8")), hashlib.sha256(source).hexdigest()
    synthetic.main(args, generator=compiled, frequencies=frequencies())


if __name__ == "__main__":
    main()
