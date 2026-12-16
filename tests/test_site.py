"""The built site."""
import shutil
import subprocess
import sys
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
