"""Bring the guide's data up to date from the projects beside it.

Run by tools/refresh.sh, which makes panasm and ns32k-probe importable. The site itself builds from the
results, so it needs none of this.
"""
from __future__ import annotations

import csv
import json
import re
import shutil
import subprocess
import sys
from collections import defaultdict
from pathlib import Path

from ns32000_guide import cost
from ns32000_guide.isa import DATA_DIRPATH

DOCS_DIRPATH = DATA_DIRPATH.parent / "docs"
EXAMPLE = re.compile(r"^`{3,}\{example\}[ \t]+(.+?)[ \t]*$", re.MULTILINE)
PROBES = ("2", "3", "4", "7", "9")


def _first_set_bit(row: dict) -> int | None:
    value = int(row["r1"], 16)
    return (value & -value).bit_length() - 1 if value else None


def _count(row: dict) -> int:
    value = int(row["r1"], 16)
    return value - (1 << 32) if value >> 31 else value


# Cases to plot point by point: how to find each row's place on the x axis, and which places are
# allowed. None is off the axis.
SWEEPS = {("2", "ffsd"): (_first_set_bit, [None, *range(32)]), ("2", "ashd"): (_count, range(-31, 32))}


def example_sources(docs_dirpath: Path = DOCS_DIRPATH) -> list[str]:
    """Every instruction shown by an example directive."""
    return sorted({" ".join(source.split()) for page in docs_dirpath.rglob("*.md")
                   for source in EXAMPLE.findall(page.read_text(encoding="utf-8"))})


def assemble(source: str) -> str:
    """The bytes of some source, for the original chips if they have all of its instructions, or else for
    the first later processor set that does."""
    from panasm import isa
    from panasm.assembler import Assembler
    first = None
    for cpu in [isa.DEFAULT_PROCESSOR_SET, *(c for c in isa.PROCESSOR_SETS if c != isa.DEFAULT_PROCESSOR_SET)]:
        assembler = Assembler(cpu, load_address=0x1000)
        assembly = assembler.assemble_text(source + "\n")
        if assembly is not None:
            return assembly.image.hex(" ").upper()
        first = first or assembler
    raise SystemExit(f"panasm rejects {source!r}:\n" + "\n".join(d.message for d in first.sink.diagnostics))


def timing_rows(results_dirpath: Path) -> tuple[list[dict], list[dict]]:
    """Each timed case's clocks for one instruction, less its baseline, measured and modelled;
    and the same for every point of the cases in SWEEPS."""
    manifests = {p: json.loads(next(results_dirpath.rglob(f"manifest{p}-*.json")).read_text()) for p in PROBES}
    loops, unroll, places = defaultdict(list), {}, defaultdict(list)
    with open(results_dirpath / "timing-oracle.tsv", encoding="utf-8", newline="") as f:
        for row in csv.DictReader(f, delimiter="\t"):
            loops[row["probe"], row["case"]].append((float(row["measured"]), float(row["model_no_refresh"])))
            key = row["probe"], row["case"]
            unroll[key] = int(row["unroll"])
            if key in SWEEPS:
                places[key].append(SWEEPS[key][0](row))

    def mean(key: tuple, column: int) -> float:
        return sum(r[column] for r in loops[key]) / len(loops[key])

    out, points = [], []
    for (probe, name), rows in loops.items():
        case = manifests[probe]["cases"][name]
        base = (probe, case["baseline"])
        if base not in loops:
            continue
        net = [[(r[column] - mean(base, column)) / unroll[probe, name] for r in rows] for column in (0, 1)]
        points += [{"probe": probe, "case": name, "x": "" if x is None else x,
                    "measured": f"{measured:.2f}", "model": f"{model:.2f}"}
                   for x, measured, model in zip(places.get((probe, name), []), *net)
                   if x in SWEEPS[probe, name][1]]
        out.append({"probe": probe, "case": name, "body": _source(case["body"]),
                    "baseline": case["baseline"], "rows": len(rows),
                    "measured_min": f"{min(net[0]):.2f}", "measured_max": f"{max(net[0]):.2f}",
                    "model_min": f"{min(net[1]):.2f}", "model_max": f"{max(net[1]):.2f}"})
    return out, points


def _source(body: str) -> str:
    """A case's instructions, without the labels that its program gave some of them."""
    statements = (re.sub(r"^\{k\}\w+:\s*", "", line.strip()) for line in body.split("\n"))
    return "; ".join(s.replace("{k}", "") for s in statements if s)


def _write_table(filename: str, rows: list[dict]) -> None:
    with open(DATA_DIRPATH / filename, "w", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(f, rows[0], delimiter="\t", lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)


def _commit(dirpath: Path) -> str:
    def git(*arguments: str) -> str:
        return subprocess.run(["git", "-C", str(dirpath), *arguments], check=True, capture_output=True,
                              text=True).stdout.strip()
    return git("rev-parse", "--short", "HEAD") + (" with uncommitted changes" if git("status", "--porcelain") else "")


def main(projects_dirpath: Path) -> None:
    research, probe, panasm = (projects_dirpath / n for n in ("ns32k-research", "ns32k-probe", "panasm"))
    shutil.copyfile(research / "docs/spec/instructions.tsv", DATA_DIRPATH / "instructions.tsv")
    assembled = {source: assemble(source) for source in example_sources()}
    (DATA_DIRPATH / "examples.json").write_text(json.dumps(assembled, indent=2) + "\n", encoding="utf-8")
    results_dirpath = probe / "results"
    rows, points = timing_rows(results_dirpath)
    _write_table("timings.tsv", rows)
    _write_table("sweeps.tsv", points)
    from ns32k_probe.timing.timings import TIMINGS
    (DATA_DIRPATH / "cost-model.json").write_text(json.dumps(
        {"clocks": TIMINGS, "accuracy": cost.check(results_dirpath)}, indent=2) + "\n", encoding="utf-8")
    (DATA_DIRPATH / "origins.json").write_text(json.dumps(
        {p.name: _commit(p) for p in (research, probe, panasm)}, indent=2) + "\n", encoding="utf-8")
    print(f"{len(assembled)} examples assembled, {len(rows)} timed cases")


if __name__ == "__main__":
    main(Path(sys.argv[1]))
