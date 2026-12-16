"""The sources: one BibTeX file behind citations, references and the annotated bibliography."""
from __future__ import annotations

from functools import cache

from pybtex.database import parse_file
from pybtex.plugin import register_plugin
from pybtex.style.formatting.plain import Style as PlainStyle
from pybtex.style.labels import BaseLabelStyle

from ns32000_guide.isa import DATA_DIRPATH

BIBLIOGRAPHY_FILEPATH = DATA_DIRPATH / "sources.bib"


class KeyLabelStyle(BaseLabelStyle):
    """Label each source with its short name, such as ISR."""

    def format_labels(self, sorted_entries):
        return [entry.key for entry in sorted_entries]


class ShortNameStyle(PlainStyle):
    default_label_style = KeyLabelStyle
    default_sorting_style = "author_year_title"


register_plugin("pybtex.style.formatting", "ns-short-name", ShortNameStyle)


@cache
def entries():
    return parse_file(str(BIBLIOGRAPHY_FILEPATH)).entries
