project = "NS32000 Guide"
author = "Robert Smallshire and contributors"
extensions = ["myst_parser", "sphinxcontrib.bibtex", "ns32000_guide"]
myst_enable_extensions = ["attrs_inline", "colon_fence", "deflist"]
myst_heading_anchors = 3
root_doc = "index"
exclude_patterns = ["_build"]
nitpicky = True

copyright = "2026, Robert Smallshire and contributors. Text CC BY 4.0, code and data MIT"
highlight_language = "none"

html_theme = "furo"
html_baseurl = "https://rob-smallshire.github.io/ns32000-guide/"
html_title = "NS32000 Guide"
html_static_path = []
html_show_sphinx = False
html_copy_source = False

bibtex_bibfiles = ["../data/sources.bib"]
bibtex_default_style = "ns-short-name"
bibtex_reference_style = "label"
