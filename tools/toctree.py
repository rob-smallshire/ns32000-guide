"""List every written instruction page in the index's toctree."""
import re
from pathlib import Path

instructions_dirpath = Path(__file__).parents[1] / "docs/instructions"
index_filepath = instructions_dirpath / "index.md"
pages = sorted(p.stem for p in instructions_dirpath.glob("*.md") if p.stem not in ("index", "effects"))
text = index_filepath.read_text(encoding="utf-8")
index_filepath.write_text(re.sub(r"(?s)effects\n.*?```", "effects\n" + "\n".join(pages) + "\n```", text), encoding="utf-8")
