# CLAUDE.md

A website about the NS32000 family, built with Sphinx and MyST. `README.md` explains the layout,
the build and the markup.

## Rules for content

- **Retell, don't copy.** National's and Acorn's manuals are in copyright. Write in our own words,
  redraw diagrams, invent our own examples, and cite with `{src}` by printed page.
- **Never add scans, ROMs, GENIX source or transcripts** to this repository. They stay in ns32k-research.
- **Say how we know.** Mark measured, modelled and inferred claims with `{evidence}`. Measurements
  cover one NS32016 Rev. K with an NS32081 Rev. D, and, for timing, one Rev. R with a Rev. E.
- **Keep chip facts apart from board facts.** Anything about Acorn's board, such as DRAM refresh, goes under
  `docs/systems/`.
- **Assemble every snippet** with panasm before publishing it, including those in plain code blocks.
- **Write reference pages for every reader.** State the fact under a neutral heading, such as "Cost model",
  never one for a single use, such as "For emulators". Only the home page and `docs/guide/`,
  `docs/software/` and `docs/emulation/` address particular activities.
- **An instruction's Timing section** gives the figures, then a "Cost model" where we have one, then the
  reason for any disagreement with National, then what we haven't tested.
- Syntax is National's, as panasm accepts it.
- Credit people as "Cruxinc (Elliot)", "Kortink" and "fesh0r".

## Conventions

- Branch `master`. Never push.
- A family's placeholder letters are italic: DIV*f*. Code such as `` `DIVf` `` is set that way
  automatically; write page titles as `# DIV*f*: Divide floating`.
- Instruction pages are named after the family in lower case: `docs/instructions/addi.md`.
- Name suffixes are `_filepath`, `_dirpath`, `_filename` and `_dirname`, never `_dir` or `_file`.
- Don't hand-edit the files that `tools/refresh.sh` writes.
- The build must pass with `-W`, without panasm or the sibling projects.
