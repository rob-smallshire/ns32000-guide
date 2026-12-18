# NS32000 Guide

The source of a website: a guide and reference to National Semiconductor's NS32000 family, for
people writing software for these machines, studying old programs, or building emulators.

Read it at <https://rob-smallshire.github.io/ns32000-guide/>.

Every instruction, addressing mode and chip has been written up. The pages are a first draft.

## Building it

    uv sync
    uv run sphinx-build -W -b dirhtml docs docs/_build
    python3 -m http.server -d docs/_build 8000

Then open <http://localhost:8000/>. Run the tests with `uv run pytest`.

Each push to `master` runs the tests, then builds and publishes the site (`.github/workflows/publish.yml`).

## How it fits together

- `docs/` holds the pages, in MyST Markdown.
- `src/ns32000_guide/` is the Sphinx extension that draws the tables and diagrams.
- `data/` holds what the pages are generated from:

| File | Contents | Changed by |
|---|---|---|
| `semantics.toml` | Operations, flags and traps of every instruction, checked against both manuals by `tests/test_semantics.py` | Hand |
| `sources.bib` | Every source, with our notes on it | Hand |
| `instructions.tsv` | Encodings, copied from ns32k-research | `tools/refresh.sh` |
| `examples.json` | The bytes of every example, from panasm | `tools/refresh.sh` |
| `timings.tsv` | Measured and modelled times, from [ns32k-probe](https://github.com/rob-smallshire/ns32k-probe) | `tools/refresh.sh` |
| `national.tsv` | National's own timing table, from which its estimates are worked out | Hand |
| `sweeps.tsv` | Single measurements, for plotting | `tools/refresh.sh` |
| `cost-model.json` | The model's internal clocks, and how accurate the cost model is | `tools/refresh.sh` |
| `origins.json` | The commits those came from | `tools/refresh.sh` |

The tests run the arithmetic in the examples and the guide's programs, assemble every program, and follow
every internal link.

After adding or changing an `example`, run `tools/refresh.sh`. It needs `ns32k-research`,
`ns32k-probe` and `panasm` beside this directory. The site itself builds without them.

## Markup

| Write | For |
|---|---|
| ```` ```{instruction} ADDi ```` | The reference panel at the head of an instruction's page |
| ```` ```{example} ADDB R0, R1 ```` | An instruction with its bytes taken apart; `:values:` adds before and after |
| ```` ```{timings} ```` | Rows of `probe case \| instruction \| operands`. Write `-` for the case if we haven't timed it. A fourth cell replaces National's figure |
| ```` ```{sweep} 2 ffsd ```` | A plot of measured clocks against National's range |
| ```` ```{two-limits} ```` | Execution and bus time side by side: `instruction \| execution \| bus` |
| ```` ```{operand-costs} address ````, ```` ```{cost-accuracy} ```` | The cost model's tables |
| ```` ```{all-timings} ````, ```` ```{model-clocks} ```` | Every measurement; the full model's internal clocks, as `key \| meaning` |
| ```` ```{instruction-format} 4 ````, ```` ```{first-byte-map} ```` | The layout of a format; the map of all 256 first bytes |
| ```` ```{memory-picture} Title ```` | Memory, highest address first: `address \| contents \| role` |
| ```` ```{effects-table} ```` | Every family's operation, flags and traps |
| ```` ```{bit-fields} Title ```` | A register's layout: `name \| width \| role` |
| ```` ```{address-sum} ```` | How an effective address is formed |
| ``{insn}`ADDD` `` | A link to the instruction's page, or to its row in the effects table until it is written |
| `` `ADDD` `` | The same, where a section first mentions it. Plain code links itself |
| ``{mode}`register relative` ``, ``{flag}`C` ``, ``{trap}`DVZ` `` | A link to where each is described |
| ``{anchor}`flag-c` `` | A place to link to |
| ``{src}`ISR 5-15` `` | A citation, by short name and printed page, or `pdf` and the PDF page |
| ``{evidence}`measured` `` | How we know: documented, measured, modelled or inferred |

The first use on each page of certain technical terms, listed in `links.py`, links itself to the glossary.

## Licence

The text and diagrams are under [CC BY 4.0](LICENSE-CC-BY-4.0.txt). The code, the examples in the pages and
the files in `data/` are under the [MIT licence](LICENSE-MIT.txt).
