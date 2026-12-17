"""Directives and roles for the guide's technical tables and diagrams.

Directives: instruction, example, flags, timings, sweep, two-limits, operand-costs,
cost-accuracy, effects-table, bit-fields, memory-picture, address-sum, instruction-index,
annotated-bibliography. Roles: insn, mode, flag, trap, src, evidence, anchor.
"""
from __future__ import annotations

import csv
import json
import re
import tomllib
from functools import cache
from html import escape
from pathlib import Path

from docutils import nodes
from docutils.parsers.rst import directives
from sphinx import addnodes
from sphinx.util import logging
from sphinx.util.docutils import SphinxDirective, SphinxRole
from sphinxcontrib.bibtex.roles import CiteRole

from ns32000_guide import cost, diagrams, isa, links, national, sources

logger = logging.getLogger(__name__)

EVIDENCE = {
    "documented": "Stated by National Semiconductor",
    "measured": "Observed on real hardware",
    "modelled": "Calculated by our timing model, which is fitted to measurements",
    "inferred": "Our conclusion, not directly stated or observed",
}
ACCESS = {"read": "read", "write": "written", "rmw": "read, then written", "addr": "its address is used",
          "regaddr": "its address or register is used"}
KINDS = {"bit": "0 or 1", "cond": "condition", "disp": "displacement", "disp.cxp": "link table entry, EXT(n)",
         "disp.movm": "number of elements", "disp.pc": "label", "imm.offlen": "two constants", "imm.reglist.restore": "register list",
         "imm.reglist.save": "register list", "opts.bb": "options", "quick": "constant, -8 to 7", "reg": "general register",
         "short.cfglist": "list of names", "short.cinv": "options", "short.mmureg": "MMU register",
         "short.options": "options", "short.procreg": "processor register"}
LENGTHS = {"B": "byte, 8 bits", "W": "word, 16 bits", "D": "double word, 32 bits",
           "F": "single precision, 32 bits", "L": "double precision, 64 bits"}
PSR_BITS = ("I", "P", "S", "U", "N", "Z", "F", "", "", "L", "T", "C")


@cache
def _semantics_file() -> dict:
    return tomllib.loads((isa.DATA_DIRPATH / "semantics.toml").read_text(encoding="utf-8"))


@cache
def semantics() -> dict:
    """What each family does, with the shared phrases written out."""
    phrases = _semantics_file()["_phrases"]

    def spell_out(value):
        if isinstance(value, dict):
            return {k: spell_out(v) for k, v in value.items()}
        return phrases[value[1:]] if value.startswith("@") else value

    return {name: spell_out(meaning) for name, meaning in _semantics_file().items() if not name.startswith("_")}


def semantics_groups() -> dict[str, str]:
    return _semantics_file()["_groups"]


@cache
def examples() -> dict:
    return json.loads((isa.DATA_DIRPATH / "examples.json").read_text(encoding="utf-8"))


@cache
def timings() -> dict:
    with open(isa.DATA_DIRPATH / "timings.tsv", encoding="utf-8", newline="") as f:
        return {(r["probe"], r["case"]): r for r in csv.DictReader(f, delimiter="\t")}


@cache
def cost_model() -> dict:
    return json.loads((isa.DATA_DIRPATH / "cost-model.json").read_text(encoding="utf-8"))


@cache
def sweeps() -> dict[tuple[str, str], list[tuple[int | None, float]]]:
    out = {}
    with open(isa.DATA_DIRPATH / "sweeps.tsv", encoding="utf-8", newline="") as f:
        for r in csv.DictReader(f, delimiter="\t"):
            out.setdefault((r["probe"], r["case"]), []).append((int(r["x"]) if r["x"] else None, float(r["measured"])))
    return out


def raw(html: str) -> nodes.raw:
    return nodes.raw("", html, format="html")


def badge(kind: str) -> str:
    return f'<span class="ns-evidence ns-{kind}" title="{EVIDENCE[kind]}">{kind}</span>'


class GuideDirective(SphinxDirective):
    """A directive whose mistakes are reported at its own line, and which depends on the data."""

    def run(self) -> list[nodes.Node]:
        for filepath in isa.DATA_DIRPATH.iterdir():
            self.env.note_dependency(str(filepath))
        try:
            return self.build()
        except (KeyError, ValueError) as exc:
            raise self.error(f"{self.name}: {exc}") from exc

    def rows(self, count: int) -> list[list[str]]:
        """The content as rows of cells separated by |."""
        out = []
        for line in self.content:
            if line.strip():
                cells = [c.strip() for c in line.split("|")]
                if len(cells) != count:
                    raise ValueError(f"expected {count} cells separated by |: {line}")
                out.append(cells)
        return out


def definition(family: isa.Family) -> str:
    """Where a family is defined, as the src role takes it. A bare page is in the ISR, or in ISM21
    for an instruction that came later."""
    if re.match(r"\w+DS ", family.page):
        return family.page
    return f"{'ISR' if family.since == '32016' else 'ISM21'} {family.page}"


def family_html(name: str) -> str:
    return "<code>" + "".join(f"<em>{escape(piece)}</em>" if stands_in else escape(piece)
                              for piece, stands_in in isa.placeholders(name)) + "</code>"


def italicise_placeholders(app, doctree) -> None:
    """Set the placeholder letters of every family named in code, such as the f of DIVf."""
    names = {f.name for f in isa.families() if not f.name.isupper()}
    for literal in list(doctree.findall(nodes.literal)):
        name = literal.astext()
        if name in names:
            literal.children = []
            for piece, stands_in in isa.placeholders(name):
                literal += nodes.emphasis("", piece) if stands_in else nodes.Text(piece)


def family_note(family: isa.Family) -> str:
    """Says that the page's title is a family, not something to write in a program."""
    names = [f"<code>{escape(name)}</code>" for name in family.members]
    if len(names) < 2:
        return ""
    if "cond" in family.suffixes:
        length = ", and <code><em>i</em></code> for a length" if "i=" in family.suffixes else ""
        return (f'<p class="ns-family">{family_html(family.name)} names a family of instructions: '
                f"<code><em>cond</em></code> stands for one of the conditions below{length}. "
                f"<code>{names[0]}</code> is one.</p>")
    letters = " and ".join(f"<code><em>{part.split('=')[0]}</em></code>" for part in family.suffixes.split())
    return (f'<p class="ns-family">{family_html(family.name)} names a family of instructions: {letters} '
            f"stands for a length. In a program, write {', '.join(names[:-1])} or {names[-1]}.</p>")


def operand_length(family: isa.Family, operand: isa.Operand) -> str:
    """How long an operand is: whatever the suffix says, or fixed by the instruction."""
    attribute = operand.access.partition(".")[2] if operand.access else ""
    if attribute in ("i", "f"):
        return "operation length"
    return f"always a {LENGTHS[attribute].split(',')[0]}" if attribute in LENGTHS else "–"


def flag_strip(flags: dict[str, str], srcdir: Path) -> str:
    unknown = set(flags) - set(PSR_BITS) - {"*"}
    if unknown:
        raise ValueError(f"not PSR flags: {sorted(unknown)}")
    head = "".join(f"<th>{name or '–'}</th>" for name in PSR_BITS)
    changed = {f for f in PSR_BITS if f and (f in flags or "*" in flags)}
    cells = "".join(f'<td class="{"ns-changed" if f in changed else ""}">'
                    f'{"↕" if f in changed else ""}</td>' for f in PSR_BITS)
    strip = (f'<table class="ns-flags"><caption>PSR flags</caption><thead><tr>{head}</tr></thead>'
             f"<tbody><tr>{cells}</tr></tbody></table>")
    if not flags:
        return strip + '<p class="ns-none">No PSR flags change.</p>'
    return strip + effects(flags, srcdir, "flag")


def effects(what: dict[str, str], srcdir: Path | None = None, kind: str = "") -> str:
    """Each flag, field or trap with its explanation; * stands for all of them. Those of a linked
    `kind` lead to where it is described."""
    def term(name: str) -> str:
        return "All" if name == "*" else links.html(srcdir, kind, name) if kind else escape(name)
    return '<dl class="ns-effects">' + "".join(
        f"<dt>{term(name)}</dt><dd>{escape(text)}</dd>" for name, text in what.items()) + "</dl>"


class Instruction(GuideDirective):
    """The reference panel at the head of an instruction's page."""
    required_arguments = 1

    def build(self) -> list[nodes.Node]:
        family = isa.family(self.arguments[0])
        meaning = semantics()[family.name]
        forms = self.conditions(family) if "cond" in family.suffixes else "".join(
            f"<tr><td><code>{escape(name)} {', '.join(family.operand_names)}</code></td>"
            f"<td>{', '.join(LENGTHS[v] for v in chosen.values()) or '–'}</td></tr>"
            for name, chosen in family.members.items())
        general = f'<a href="{links.SCHEME}addressing-modes/index">general</a>'
        operands = "".join(
            f'<tr><td><span class="ns-key ns-{diagrams.operand_role(family, o.name)}"></span>'
            f"<code>{o.name}</code></td><td>{general if o.kind == 'gen' else KINDS[o.kind]}</td>"
            f"<td>{ACCESS.get(o.access_class, '–')}</td><td>{operand_length(family, o)}</td></tr>" for o in family.operands)
        html = [
            f'<p class="ns-operation"><code>{escape(meaning["operation"])}</code></p>',
            family_note(family),
            '<div class="ns-tables"><table><thead><tr><th>Syntax</th>'
            f'<th>{"Condition" if "cond" in family.suffixes else "Operation length"}</th></tr></thead>'
            f"<tbody>{forms}</tbody></table>",
            "<table><thead><tr><th>Operand</th><th>Kind</th>"
            f'<th><a href="{links.SCHEME}addressing-modes/access-classes">Access</a></th>'
            "<th>Length</th></tr></thead>"
            f"<tbody>{operands}</tbody></table></div>",
            f'<p class="ns-label">Encoding: format {family.format}, {family.width // 8}-byte basic instruction</p>',
            diagrams.encoding(family),
            flag_strip(meaning.get("flags", {}), self.env.srcdir),
        ]
        if "fsr" in meaning:
            html.append('<p class="ns-label">FSR fields</p>' + effects(meaning["fsr"]))
        html.append('<p class="ns-label">Traps</p>' + (
            effects(meaning["traps"], self.env.srcdir, "trap") if meaning.get("traps") else '<p class="ns-none">None of its own.</p>'))
        index = addnodes.index(entries=[
            ("single", f"{name} (instruction)", f"insn-{family.slug}", "", None)
            for name in (*family.members, *([] if family.name in family.members else [family.name]))])
        cite = nodes.paragraph()
        cite += nodes.Text("Definition: ")
        cites, messages = self.parse_inline(f"{{src}}`{definition(family)}`")
        cite += cites
        return [index, raw(f'<div class="ns-panel" id="insn-{family.slug}">{"".join(html)}</div>'), cite, *messages]


    @staticmethod
    def conditions(family: isa.Family) -> str:
        """A row for each condition, with the mnemonics that test it."""
        rows = ""
        for condition, (meaning, test) in isa.CONDITIONS.items():
            names = ", ".join(name for name, chosen in family.members.items() if chosen["cond"] == condition)
            rows += (f"<tr><td><code>{names} {', '.join(family.operand_names)}</code></td>"
                     f"<td>{meaning} <small>({test})</small></td></tr>")
        return rows


class Example(GuideDirective):
    """One instruction, its bytes taken apart, and what it does to its operands."""
    required_arguments = 1
    final_argument_whitespace = True
    option_spec = {"values": directives.unchanged}
    has_content = True

    def build(self) -> list[nodes.Node]:
        source = " ".join(self.arguments[0].split())
        if source not in examples():
            raise ValueError(f"{source!r} has not been assembled: run tools/refresh.sh")
        mnemonic = isa.mnemonic_of(source)
        family = isa.family(mnemonic)
        strip = []
        for segment in isa.split(mnemonic, bytes.fromhex(examples()[source])):
            role = "literal" if segment.role == "basic" else diagrams.operand_role(family, segment.role)
            label = segment.label if segment.role == "basic" else f"{segment.role}: {segment.label}"
            strip.append(f'<span class="ns-segment ns-{role}"><code>{segment.data.hex(" ").upper()}</code>'
                         f"<small>{escape(label)}</small></span>")
        html = (f'<div class="ns-example-code"><code>{escape(source)}</code></div>'
                f'<div class="ns-bytes">{"".join(strip)}</div>')
        modes = [f"{operand}: {self.mode(name)}" + (f" on {self.mode(base)}" if base else "")
                 for operand, name, base in isa.operand_modes(mnemonic, bytes.fromhex(examples()[source]))]
        if modes:
            html += f'<p class="ns-modes">Addressing modes: {"; ".join(modes)}</p>'
        if "values" in self.options:
            rows = ""
            for line in self.options["values"].splitlines():
                if line.strip():
                    cells = [c.strip() for c in line.split("|")]
                    if len(cells) != 3:
                        raise ValueError(f"a value needs operand | before | after: {line}")
                    changed = ' class="ns-changed"' if cells[1] != cells[2] else ""
                    rows += (f"<tr{changed}><td><code>{escape(cells[0])}</code></td>"
                             f"<td>{escape(cells[1])}</td><td>{escape(cells[2])}</td></tr>")
            html += ('<table class="ns-values"><thead><tr><th>Operand</th><th>Before</th><th>After</th></tr>'
                     f"</thead><tbody>{rows}</tbody></table>")
        box = nodes.container(classes=["ns-example"])
        box += raw(html)
        box += self.parse_content_to_nodes()
        return [box]

    def mode(self, name: str) -> str:
        return links.html(self.env.srcdir, "mode", name)


class Flags(GuideDirective):
    """A strip of PSR flags, for prose outside an instruction's page. Content: flag | effect."""
    has_content = True

    def build(self) -> list[nodes.Node]:
        return [raw(flag_strip(dict(self.rows(2)), self.env.srcdir))]


def _clocks(low: str, high: str) -> str:
    a, b = f"{float(low):.1f}", f"{float(high):.1f}"
    return a if a == b else f"{a} to {b}"


class Timings(GuideDirective):
    """Measured clocks beside the model's and National's.
    Content: PROBE number and case, or - if we haven't timed it | instruction | operands. National's
    figure is worked out from its table, unless a fourth cell gives it."""
    has_content = True

    def build(self) -> list[nodes.Node]:
        body = ""
        for line in filter(str.strip, self.content):
            key, instruction, note, *given = (c.strip() for c in line.split("|"))
            if given:
                estimate, = given
            else:
                low, high = national.estimate(instruction)
                estimate = str(low) if low == high else f"{low} to {high}"
            modelled = measured = "–"
            if key != "-":
                row = timings()[tuple(key.split())]
                if instruction not in row["body"]:
                    raise ValueError(f"case {key} timed {row['body']}, not {instruction}")
                modelled = _clocks(row["model_min"], row["model_max"])
                measured = _clocks(row["measured_min"], row["measured_max"])
            body += (f"<tr><td><code>{escape(instruction)}</code></td><td>{re.sub(r"`(.+?)`", r"<code>\1</code>", escape(note))}</td>"
                     f"<td>{modelled}</td><td>{measured}</td><td>{escape(estimate)}</td></tr>")
        return [raw(
            '<div class="ns-scroll"><table class="ns-timings"><thead><tr><th>Instruction</th><th>Operands</th>'
            f"<th>Chip alone {badge('modelled')}</th><th>On the test board {badge('measured')}</th>"
            f"<th>National's estimate {badge('documented')}</th></tr></thead><tbody>{body}</tbody></table></div>"),
            self.how_to_read()]

    def how_to_read(self) -> nodes.paragraph:
        out = nodes.paragraph()
        out += nodes.reference("", "", nodes.Text("How to read these figures"), internal=True,
                               refuri=f"{links.SCHEME}timing/index#reading-the-timing-tables")
        return out


class Sweep(GuideDirective):
    """A plot of measured clocks as one operand varies, against National's range."""
    required_arguments = 2
    option_spec = {"x-label": directives.unchanged_required, "national": directives.unchanged_required,
                   "off-axis": directives.unchanged_required}

    def build(self) -> list[nodes.Node]:
        points = sweeps()[tuple(self.arguments)]
        low, high = (float(v) for v in self.options["national"].split())
        x_label, off_axis = self.options["x-label"], self.options.get("off-axis", "none")
        rows = "".join(f"<tr><td>{off_axis if x is None else x}</td><td>{y:.1f}</td></tr>" for x, y in points)
        return [raw(f'<p class="ns-label">Clocks {badge("measured")}</p>'
                    + diagrams.sweep(points, (low, high), x_label, off_axis)
                    + f'<details class="ns-data"><summary>The same figures as a table</summary><table><thead><tr>'
                    f"<th>{escape(x_label)}</th><th>Clocks</th></tr></thead><tbody>{rows}</tbody></table></details>")]


def plain_table(head: list[str], rows: list[list[str]]) -> nodes.raw:
    """A table whose cells are HTML already."""
    cells = "".join("<tr>" + "".join(f"<td>{c}</td>" for c in row) + "</tr>" for row in rows)
    return raw('<div class="ns-scroll"><table class="ns-plain"><thead><tr>' + "".join(f"<th>{h}</th>" for h in head)
               + f"</tr></thead><tbody>{cells}</tbody></table></div>")


class TwoLimits(GuideDirective):
    """Execution and bus time side by side. Content: instruction | execution | bus."""
    has_content = True

    def build(self) -> list[nodes.Node]:
        return [raw(diagrams.two_limits([(name, int(a), int(b)) for name, a, b in self.rows(3)]))]


class OperandCosts(GuideDirective):
    """What operands add to execution time: `address` by mode, or `transfer` by size."""
    required_arguments = 1

    def build(self) -> list[nodes.Node]:
        if self.arguments[0] == "transfer":
            return [plain_table(["Data moved", "Even address", "Odd address"], [
                [name, str(cost.transfer_clocks(size, False)), str(cost.transfer_clocks(size, True))]
                for name, size in (("Byte", 1), ("Word", 2), ("Double word, or a single-precision number", 4),
                                   ("Double-precision number", 8))])]
        c = cost.address_clocks(cost_model()["clocks"])
        rows = [("Register", "<code>R3</code>", c["register"]),
                ("Immediate byte or word", "<code>5</code>", c["immediate"]),
                ("Immediate double word", "<code>H'12345678</code>", c["immediate.4"]),
                ("Register relative, memory space or absolute", "<code>8(R3)</code>, <code>8(FP)</code>, "
                 "<code>@H'2000</code>", c["displacement"]),
                ("Memory relative", "<code>4(8(FP))</code>", c["memory_relative"]),
                ("External", "<code>EXT(2)+4</code>", c["external"]),
                ("Top of stack, popped", "<code>TOS</code>", c["tos.read"]),
                ("Top of stack, pushed", "<code>TOS</code>", c["tos.write"]),
                ("Each 4-byte displacement", "", f"+ {c['displacement.4']}"),
                ("Scaled index, by B, W, D or Q", "<code>…[R1:D]</code>",
                 "+ " + ", ".join(str(c[f"index.{n}"]) for n in (1, 2, 4, 8)))]
        return [plain_table(["Addressing mode", "Example", "Clocks"], [[a, b, str(n)] for a, b, n in rows])]


class CostAccuracy(GuideDirective):
    """How close the cost model and the full model come to the measurements."""

    def build(self) -> list[nodes.Node]:
        accuracy = cost_model()["accuracy"]
        rows = [[name, f"{a['mean']}%", f"{a['median']}%", f"{a['within_5']}%", f"{a['worst']}%"]
                for name, a in (("This cost model", accuracy["rule"]), ("Full timing model", accuracy["full"]))]
        return [plain_table([f"Against {accuracy['loops']:,} measured loops", "Mean error", "Median error",
                             "Loops within 5%", "Worst error"], rows)]


class ModelClocks(GuideDirective):
    """Constants of the full timing model. Content: key | what it is for. `a + b` adds keys, for tables that
    don't need the model's finer divisions."""
    has_content = True

    def build(self) -> list[nodes.Node]:
        clocks = cost_model()["clocks"]
        rows = [[re.sub(r"`(.+?)`", r"<code>\1</code>", escape(meaning)), str(sum(clocks[k.strip()] for k in keys.split(" + "))).replace("-", "−")]
                for keys, meaning in self.rows(2)]
        return [plain_table(["For", "Clocks"], rows)]


def timed_statements(row: dict) -> list[str]:
    """The instructions that a case's net time is for: its body, without its baseline's."""
    def statements(text: str) -> list[str]:
        return [s.strip() for s in text.split(";") if s.strip()]
    left, base = statements(row["body"]), timings().get((row["probe"], row["baseline"]))
    for statement in statements(base["body"]) if base else []:
        if statement in left and len(left) > 1:
            left.remove(statement)
    return left


class AllTimings(GuideDirective):
    """Every timed case, in the groups that the instructions are in."""

    def build(self) -> list[nodes.Node]:
        srcdir, groups = Path(self.env.srcdir), {key: {} for key in semantics_groups()}
        for row in timings().values():
            left = timed_statements(row)
            # The set-up of a string or block comes first, so the last instruction is the subject.
            instructions = [s for s in left if not s.startswith(".")]
            if not instructions:
                continue                    # bytes that are no instruction, timed for their trap
            family = isa.family(instructions[-1].split()[0])
            groups[semantics()[family.name]["group"]].setdefault(family.name, []).append((left, row))
        out = []
        for key, heading in semantics_groups().items():
            if not groups[key]:
                continue
            section = nodes.section(ids=[f"timed-{key}"], names=[heading.lower()])
            section += nodes.title("", heading)
            for name, cases in sorted(groups[key].items()):
                rows = [[self.source(left), _clocks(row["model_min"], row["model_max"]),
                         _clocks(row["measured_min"], row["measured_max"]), row["rows"], f"PROBE{row['probe']} <code>{row['case']}</code>"]
                        for left, row in sorted(cases, key=lambda c: "; ".join(c[0]))]
                title = nodes.paragraph(classes=["ns-label"])
                title += links.node(srcdir, "insn", name, nodes.literal("", name))
                section += [title, plain_table(["Timed", "Chip alone", "On the board", "Values tried", "Case"], rows)]
            out.append(section)
        return out

    @staticmethod
    def source(left: list[str]) -> str:
        if len(left) > 1 and len(set(left)) == 1:
            return f"{len(left)} × <code>{escape(left[0])}</code>"
        return "<br>".join(f"<code>{escape(s)}</code>" for s in left)


class BitFields(GuideDirective):
    """A register's layout. Content, most significant first: name | width | role. The role is
    one of operand0 to operand3, size, literal or reserved."""
    required_arguments = 1
    final_argument_whitespace = True
    has_content = True

    def build(self) -> list[nodes.Node]:
        fields = [(name, int(width), role) for name, width, role in self.rows(3)]
        spoken = ", ".join(f"{name or 'reserved'} ({width})" for name, width, _ in fields)
        return [raw(diagrams.bit_fields(fields, f"{self.arguments[0]}, most significant bit first: {spoken}"))]


class AddressSum(GuideDirective):
    """Terms added to make an effective address. Content: name | value; the last two lines are
    the result and the operand."""
    has_content = True

    def build(self) -> list[nodes.Node]:
        *terms, (_, result), (_, operand) = self.rows(2)
        return [raw(diagrams.address_sum([tuple(t) for t in terms], result, operand))]


class MemoryPicture(GuideDirective):
    """A region of memory as a column of boxes, such as a stack frame. Content: place | contents | role,
    where the role colours the box. The optional argument says which way the rows run."""
    optional_arguments = 1
    final_argument_whitespace = True
    has_content = True

    def build(self) -> list[nodes.Node]:
        caption = f"<caption>{escape(self.arguments[0])}</caption>" if self.arguments else ""
        rows = "".join(f"<tr><th>{escape(place)}</th><td class=\"ns-{escape(role or 'reserved')}\">{escape(contents)}</td></tr>"
                       for place, contents, role in self.rows(3))
        return [raw(f'<div class="ns-scroll"><table class="ns-memory-picture">{caption}{rows}</table></div>')]


class EffectsTable(GuideDirective):
    """Every family with its operation, and the flags, FSR fields and traps it affects."""

    def build(self) -> list[nodes.Node]:
        families = {f.name: f for f in reversed(isa.families())}        # SETCFG's first row wins
        out = []
        for key, heading in semantics_groups().items():
            section = nodes.section(ids=[f"group-{key}"], names=[heading.lower()])
            section += nodes.title("", heading)
            table = nodes.table(classes=["ns-index", "ns-effects-table"])
            group = nodes.tgroup(cols=4)
            group += [nodes.colspec(colwidth=w) for w in (14, 54, 16, 16)]
            head, body = nodes.thead(), nodes.tbody()
            head += self.row("Family", "Operation", "PSR flags", "Traps")
            for name, meaning in semantics().items():
                if meaning["group"] == key:
                    body += self.row(written_link(name, self.env), meaning["operation"],
                                     self.letters(meaning.get("flags", {})), self.traps(meaning.get("traps", {})))
                    body[-1]["ids"].append(links.row_id(families[name]))
            group += [head, body]
            table += group
            section += table
            out.append(section)
        return out

    @staticmethod
    def letters(flags: dict[str, str]) -> str:
        return "any" if "*" in flags else " ".join(f for f in PSR_BITS if f and f in flags) or "–"

    @staticmethod
    def traps(traps: dict[str, str]) -> str:
        return ", ".join(name + ("*" if why.startswith("On the NS32532") else "") for name, why in traps.items()) or "–"

    @staticmethod
    def row(*cells) -> nodes.row:
        out = nodes.row()
        for cell in cells:
            entry = nodes.entry()
            paragraph = nodes.paragraph()
            paragraph += cell if isinstance(cell, nodes.Node) else nodes.Text(cell)
            entry += paragraph
            out += entry
        return out


class InstructionIndex(GuideDirective):
    """Every instruction family, linked where its page has been written."""

    def build(self) -> list[nodes.Node]:
        table = nodes.table(classes=["ns-index"])
        group = nodes.tgroup(cols=4)
        table += group
        group += [nodes.colspec(colwidth=w) for w in (18, 46, 12, 24)]

        row = EffectsTable.row
        head = nodes.thead()
        head += row("Family", "Mnemonics", "Format", "First appears in")
        body = nodes.tbody()
        seen = set()
        for family in sorted(isa.families(), key=lambda f: f.slug):
            if family.name not in seen:
                seen.add(family.name)
                body += row(written_link(family.name, self.env),
                            "one for each condition" if "cond" in family.suffixes else ", ".join(family.members), family.format,
                            f"NS{family.since}")
        group += [head, body]
        return [table]


class InstructionFormat(GuideDirective):
    """A format's layout, and the instructions that each of its operation codes stands for."""
    required_arguments = 1

    def build(self) -> list[nodes.Node]:
        number, srcdir = self.arguments[0], Path(self.env.srcdir)
        rows = []
        for op, fixed, family in isa.operations(number):
            only = ", ".join(f"{name} = {bits}" for name, bits in fixed.items())
            rows.append([f"<code>{op}</code>" if op else "The rest", links.html(srcdir, "insn", family.name, family_html(family.name)), only,
                         "" if family.since == "32016" else f"NS{family.since}"])
        columns = [n for n, name in enumerate(("op", "Instruction", "Only with", "Needs")) if any(row[n] for row in rows)]
        head = ["<code>op</code>", "Instruction", "Only with", "Needs"]
        return [raw(diagrams.format_layout(number)),
                plain_table([head[n] for n in columns], [[row[n] for n in columns] for row in rows])]


class FirstByteMap(GuideDirective):
    """What each of the 256 first bytes begins: an instruction where the byte settles it, or else a format."""

    def build(self) -> list[nodes.Node]:
        srcdir = Path(self.env.srcdir)
        head = "".join(f"<th>{low:X}</th>" for low in range(16))
        rows = "".join(f"<tr><th>{high:X}</th>{''.join(self.cell(16 * high + low, srcdir) for low in range(16))}</tr>"
                       for high in range(16))
        return [raw(f'<div class="ns-scroll"><table class="ns-byte-map"><tr><th></th>{head}</tr>{rows}</table></div>')]

    @staticmethod
    def cell(byte: int, srcdir: Path) -> str:
        number, found = isa.format_of(byte), isa.starting_with(byte)
        if len(found) == 1:
            (name, family), = found
            return f'<td class="ns-format-{number}">{links.html(srcdir, "insn", family.name, escape(name))}</td>'
        if len({family.name for _, family in found}) == 1:      # Scondi and ACBi: the condition comes later
            return f'<td class="ns-format-{number if len(number) == 1 and number < "5" else "many"}">{links.html(srcdir, "insn", found[0][1].name, family_html(found[0][1].name))}</td>'
        if number == "15":
            return '<td class="ns-format-many"><a href="../custom-slaves/">15</a></td>'
        if not found:
            return '<td class="ns-format-none">–</td>'
        return f'<td class="ns-format-many"><a href="../formats/#format-{number}">{number}</a></td>'


class AnnotatedBibliography(GuideDirective):
    """Everything read for the guide, with what each is good for."""

    def build(self) -> list[nodes.Node]:
        out = nodes.definition_list()
        for key, entry in sorted(sources.entries().items(), key=lambda e: e[1].fields["title"].lower()):
            item = nodes.definition_list_item()
            title = re.sub(r"[{}]", "", entry.fields["title"])
            term = nodes.term()
            term += [nodes.Text(title + " ("), nodes.literal("", key), nodes.Text(")")]
            about = entry.fields.get("annotation")
            if not about:
                raise ValueError(f"{key} has no annotation")
            item += [term, nodes.definition("", nodes.paragraph("", " ".join(re.sub(r"[{}]", "", about).split())))]
            out += item
        return [out]


# --- roles ------------------------------------------------------------------------------------

def written_link(name: str, env) -> nodes.Node:
    """A family's name, linked only if it has a page: for the tables that show which do."""
    literal = nodes.literal("", name)
    return links.node(env.srcdir, "insn", name, literal) if links.page_exists(env.srcdir, isa.family(name)) else literal


class SubjectRole(SphinxRole):
    """{insn}`ADDD`, {mode}`register relative`, {flag}`C` or {trap}`DVZ`: a link to where the subject is
    described. Mnemonics in plain code are linked without this, once in each section."""

    def __init__(self, kind: str):
        self.kind = kind

    def run(self):
        inner = nodes.literal("", self.text) if self.kind == "insn" else nodes.Text(self.text)
        try:
            return [links.node(self.env.srcdir, self.kind, self.text, inner)], []
        except KeyError:
            message = self.inliner.reporter.error(f"no such {self.kind}: {self.text}", line=self.lineno)
            return [inner], [message]


class AnchorRole(SphinxRole):
    """{anchor}`flag-c`: a place to link to, where Markdown gives no other way to mark one."""

    def run(self):
        return [nodes.target("", "", ids=[self.text])], []


class SourceRole(SphinxRole):
    """{src}`ISR 5-15`: cite a source by short name and printed page."""

    def run(self):
        key, _, page = self.text.partition(" ")
        if key not in sources.entries():
            message = self.inliner.reporter.error(f"no such source: {key}", line=self.lineno)
            return [nodes.Text(self.text)], [message]
        pdf, page = page.startswith("pdf "), page.removeprefix("pdf ")     # for a book without printed pages
        pages = f"{'PDF ' if pdf else ''}{'pp.' if ',' in page or ' to ' in page else 'p.'} {page}"
        if re.match(r"[A-Z][a-z]+ |F0[0-9A-F]{4}$", page):      # a named part of a document, or an address in a ROM
            pages = page
        text = f"{key}{{{pages}}}" if page else key
        return CiteRole()("cite:p", f":cite:p:`{text}`", text, self.lineno, self.inliner, {}, [])


class EvidenceRole(SphinxRole):
    """{evidence}`measured`: how we know the claim beside it."""

    def run(self):
        if self.text not in EVIDENCE:
            message = self.inliner.reporter.error(f"evidence is one of {', '.join(EVIDENCE)}", line=self.lineno)
            return [nodes.Text(self.text)], [message]
        return [raw(badge(self.text))], []


# --- redirects --------------------------------------------------------------------------------

def write_redirects(app, exception) -> None:
    """Send /instructions/addd/ to /instructions/addi/, and so on for every written page."""
    if exception or app.builder.name != "dirhtml":
        return
    root = Path(app.outdir) / "instructions"
    for family in isa.families():
        if links.page_exists(app.srcdir, family):
            for name in family.members:
                target = root / name.lower()
                if name.lower() != family.slug:
                    target.mkdir(exist_ok=True)
                    (target / "index.html").write_text(
                        f'<!doctype html><meta charset="utf-8"><title>{name}</title>'
                        f'<link rel="canonical" href="../{family.slug}/">'
                        f'<meta http-equiv="refresh" content="0; url=../{family.slug}/">'
                        f'<a href="../{family.slug}/">{name} is described with {family.name}</a>\n', encoding="utf-8")


def setup(app) -> dict:
    for name, directive in {"instruction": Instruction, "example": Example, "flags": Flags, "timings": Timings,
                            "sweep": Sweep, "two-limits": TwoLimits, "operand-costs": OperandCosts,
                            "cost-accuracy": CostAccuracy, "all-timings": AllTimings, "model-clocks": ModelClocks, "effects-table": EffectsTable,
                            "bit-fields": BitFields, "memory-picture": MemoryPicture, "address-sum": AddressSum,
                            "instruction-index": InstructionIndex,
                            "instruction-format": InstructionFormat, "first-byte-map": FirstByteMap,
                            "annotated-bibliography": AnnotatedBibliography}.items():
        app.add_directive(name, directive)
    for name, role in {"src": SourceRole, "evidence": EvidenceRole, "anchor": AnchorRole}.items():
        app.add_role(name, role())
    for kind in links.KINDS:
        app.add_role(kind, SubjectRole(kind))
    static_dirpath = str(Path(__file__).parent / "static")
    app.connect("builder-inited", lambda app: app.config.html_static_path.append(static_dirpath))
    app.add_css_file("guide.css")
    app.connect("doctree-read", links.link_mnemonics)
    app.connect("doctree-read", links.link_terms)
    app.connect("doctree-read", italicise_placeholders)
    app.connect("doctree-resolved", links.resolve)
    app.connect("build-finished", write_redirects)
    return {"version": "0.1", "parallel_read_safe": True, "parallel_write_safe": True}
