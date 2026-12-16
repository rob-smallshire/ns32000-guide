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
from sphinx import addnodes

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


# Words that mean only one thing in this guide. "Page", "format" or "trap" would catch too much.
TERMS = ("bus cycle", "displacement", "effective address", "instruction queue", "link table",
         "procedure descriptor", "refresh", "scale factor", "slave processor", "supervisor mode", "wait state")
TERM_PATTERN = re.compile(rf"\b({'|'.join(TERMS)})(s|es)?\b", re.IGNORECASE)


def link_terms(app, doctree) -> None:
    """Link the first use of each technical term on a page to the glossary, unless the page already does."""
    docname = app.env.docname
    if docname.startswith(("glossary", "bibliography", "references")):
        return
    seen = {x["reftarget"].lower() for x in doctree.findall(addnodes.pending_xref) if x.get("reftype") == "term"}
    for text in list(doctree.findall(nodes.Text)):
        if _within(text, nodes.reference, addnodes.pending_xref, nodes.title, nodes.term, nodes.literal, nodes.strong,
                   nodes.literal_block, nodes.raw, nodes.comment, nodes.thead, addnodes.toctree):
            continue
        rest, pieces = str(text), []
        while match := next((m for m in TERM_PATTERN.finditer(rest) if m[1].lower() not in seen), None):
            seen.add(match[1].lower())
            pieces += [nodes.Text(rest[:match.start()]), _term(docname, match[1].lower(), match[0])]
            rest = rest[match.end():]
        if pieces:
            text.parent.replace(text, [*pieces, nodes.Text(rest)])


def _term(docname: str, term: str, words: str) -> addnodes.pending_xref:
    return addnodes.pending_xref("", nodes.inline("", words, classes=["std", "std-term"]), refdomain="std", reftype="term",
                                 reftarget=term, refexplicit=True, refdoc=docname, refwarn=True)


def _within(inner: nodes.Node, *kinds: type) -> bool:
    while inner.parent is not None:
        inner = inner.parent
        if isinstance(inner, kinds):
            return True
    return False
