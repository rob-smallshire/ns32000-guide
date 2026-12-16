"""The built site."""
import re
import shutil
import subprocess
import sys
from html import unescape
from pathlib import Path

import pytest

from ns32000_guide.extension import examples
from ns32000_guide.refresh import assemble, example_sources

DOCS_DIRPATH = Path(__file__).parents[1] / "docs"


@pytest.fixture(scope="module")
def site_dirpath(tmp_path_factory) -> Path:
    out = tmp_path_factory.mktemp("site")
    subprocess.run([sys.executable, "-m", "sphinx", "-q", "-W", "--keep-going", "-b", "dirhtml",
                    str(DOCS_DIRPATH), str(out)], check=True)
    shutil.rmtree(out / ".doctrees", ignore_errors=True)
    return out


def test_an_instruction_has_its_own_url(site_dirpath):
    page = (site_dirpath / "instructions/addi/index.html").read_text()
    assert "dest ← dest + src" in page
    assert "Encoding of ADDi" in page


def test_a_mnemonic_redirects_to_its_family(site_dirpath):
    assert "url=../addi/" in (site_dirpath / "instructions/addd/index.html").read_text()


def test_a_citation_gives_its_page(site_dirpath):
    assert "p. 5-15" in (site_dirpath / "instructions/addi/index.html").read_text()


def test_examples_are_exactly_those_in_the_pages():
    assert sorted(examples()) == example_sources()


def test_panasm_still_gives_the_same_bytes():
    pytest.importorskip("panasm")
    for source, data in examples().items():
        assert assemble(source) == data


def test_a_family_is_told_apart_from_its_members(site_dirpath):
    page = (site_dirpath / "instructions/divf/index.html").read_text()
    assert "<h1>DIV<em>f</em>: Divide floating" in page
    assert "<title>DIVf: Divide floating" in page
    assert "<em>F</em>" not in page


def test_a_link_to_a_family_keeps_its_italics(site_dirpath):
    for page, target in (("instructions", "addi/"), ("architecture/processor-status-register", "../../instructions/addi/")):
        html = (site_dirpath / page / "index.html").read_text()
        link = html[html.index(f'<a class="reference internal" href="{target}"><code'):]
        assert '<em><span class="pre">i</span></em>' in link[:link.index("</a>")]


def test_every_internal_link_leads_somewhere(site_dirpath):
    pages = {p: p.read_text() for p in site_dirpath.rglob("index.html")}
    ids = {p: set(re.findall(r'\bid="([^"]+)"', html)) for p, html in pages.items()}
    broken = []
    for page, html in pages.items():
        for target in re.findall(r'<a [^>]*?href="([^"]+)"', html):
            path, _, anchor = unescape(target).partition("#")
            if re.match(r"[a-z]+:", path):
                if path.startswith("ns:"):
                    broken.append((page.parent.name, target))
                continue
            found = (page.parent / path).resolve() if path else page
            found = found / "index.html" if found.is_dir() else found
            if not found.exists() or anchor and anchor not in ids.get(found, {anchor}):
                broken.append((str(page.relative_to(site_dirpath)), target))
    assert not broken


def test_links_go_to_a_page_or_else_to_a_table(site_dirpath):
    page = (site_dirpath / "instructions/addi/index.html").read_text()
    assert 'href="../../addressing-modes/register-relative/"' in page
    assert 'href="../../architecture/processor-status-register/#flag-c"' in page
    assert 'href="../effects/#trap-ovf"' in page


def test_first_use_of_a_term_is_linked_once(site_dirpath):
    page = (site_dirpath / "timing" / "boards" / "index.html").read_text()
    assert len(re.findall(r'href="[^"]*glossary/#term-wait-state"', page)) == 1


def test_citations_of_named_parts_have_no_page_prefix(site_dirpath):
    page = (site_dirpath / "systems" / "pandora" / "index.html").read_text()
    assert "Pandora 2.1" in page and "p. Pandora" not in page and "p. F00000" not in page


def test_nothing_is_left_to_write():
    for filepath in DOCS_DIRPATH.rglob("*.md"):
        assert "Not written yet" not in filepath.read_text(), filepath
