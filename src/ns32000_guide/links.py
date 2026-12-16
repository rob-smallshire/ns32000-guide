"""Links between the guide's pages, by what they are about rather than where it is written.

A link names a subject: an instruction, an addressing mode, a flag or a trap. It goes to the subject's
own page if there is one, and otherwise to its row in a table, so links can be written before their
pages are, and improve by themselves.
"""
from __future__ import annotations

import re
from html import escape
from pathlib import Path

from docutils import nodes

from ns32000_guide import isa

SCHEME = "ns:"              # marks a link, in raw HTML or a reference, whose address isn't known yet
EFFECTS = "instructions/effects"
MODES = ("register", "immediate", "absolute", "register-relative", "memory-space", "memory-relative",
         "external", "top-of-stack", "scaled-index")


def instruction(srcdir: Path, name: str) -> str:
    family = isa.family(name)
    if page_exists(srcdir, family):
        return f"instructions/{family.slug}"
    return f"{EFFECTS}#{row_id(family)}"


def page_exists(srcdir: Path, family: isa.Family) -> bool:
    return (Path(srcdir) / "instructions" / f"{family.slug}.md").exists()


def row_id(family: isa.Family) -> str:
    return f"effects-{family.slug}"


def mode(srcdir: Path, name: str) -> str:
    slug = name.lower().replace(" ", "-")
    if slug not in MODES:
        raise KeyError(f"no such addressing mode: {name}")
    written = (Path(srcdir) / "addressing-modes" / f"{slug}.md").exists()
    return f"addressing-modes/{slug}" if written else f"addressing-modes/index#mode-{slug}"


def flag(srcdir: Path, name: str) -> str:
    if not re.fullmatch("[CTLFZNUSPIV]", name):
        raise KeyError(f"no such PSR flag: {name}")
    return f"architecture/processor-status-register#flag-{name.lower()}"


def trap(srcdir: Path, name: str) -> str:
    return f"{EFFECTS}#trap-{name.lower()}"


KINDS = {"insn": instruction, "mode": mode, "flag": flag, "trap": trap}


def html(srcdir: Path, kind: str, name: str, inner: str | None = None) -> str:
    """A link for raw HTML. Its address is filled in when the page is written."""
    return f'<a href="{SCHEME}{KINDS[kind](srcdir, name)}">{escape(name) if inner is None else inner}</a>'


def node(srcdir: Path, kind: str, name: str, *inner: nodes.Node) -> nodes.reference:
    # Not a pending_xref: Sphinx would flatten the contents to plain text, losing their type and italics.
    return nodes.reference("", "", *(inner or [nodes.Text(name)]), internal=True,
                           refuri=SCHEME + KINDS[kind](srcdir, name))


def resolve(app, doctree, docname: str) -> None:
    """Turn each subject's page into an address relative to this one."""
    def address(target: str) -> str:
        page, hash_mark, anchor = target.partition("#")
        relative = "" if page == docname and anchor else app.builder.get_relative_uri(docname, page)
        return relative + hash_mark + anchor

    for link in doctree.findall(nodes.reference):
        if link.get("refuri", "").startswith(SCHEME):
            link["refuri"] = address(link["refuri"].removeprefix(SCHEME))
    for block in doctree.findall(nodes.raw):
        text = block.astext()
        if f'href="{SCHEME}' in text:
            text = re.sub(f'href="{SCHEME}([^"]+)"', lambda m: f'href="{address(m[1])}"', text)
            block.children = [nodes.Text(text)]
            block.rawsource = text


def link_mnemonics(app, doctree) -> None:
    """Link an instruction's name, set in code, where a section first mentions it. A page doesn't link
    to itself, and neither headings nor links are touched."""
    docname = app.env.docname
    if docname == EFFECTS:
        return
    seen: dict[nodes.Node | None, set[str]] = {}
    for literal in list(doctree.findall(nodes.literal)):
        name = literal.astext()
        if not re.fullmatch("[A-Z]{2,}[A-Za-z]*", name) or _within(literal, nodes.reference, nodes.title, nodes.term):
            continue
        try:
            family = isa.family(name)
        except KeyError:
            continue
        section = literal
        while section is not None and not isinstance(section, nodes.section):
            section = section.parent
        already = seen.setdefault(section, set())
        if family.name in already or docname == f"instructions/{family.slug}":
            continue
        already.add(family.name)
        literal.replace_self(node(app.srcdir, "insn", family.name, literal.deepcopy()))


def _within(inner: nodes.Node, *kinds: type) -> bool:
    while inner.parent is not None:
        inner = inner.parent
        if isinstance(inner, kinds):
            return True
    return False
