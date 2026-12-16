# Object formats

Between a compiler and a running program there are files of *object code*. They hold the bytes, with notes on what must be filled in.

## Acorn Object Format

Acorn's compilers and assembler for the 32016 wrote this {src}`AOF84`. It isn't the same as the format of that name for the ARM.

**To recognise it:** every module begins with the bytes `01 50 62 45 32`, the last four being `PbE2`.

A file is a string of commands. Each is one byte, then its details {src}`AOF84 3-15`:

| Code | Command |
|---|---|
| 1, 2 | Start and end of a module |
| 3 | End of file |
| 4 | Declares an area of code or data |
| 5 | Defines a symbol that others can use |
| 6, 7, 8 | Chooses a place, and stores bytes there, once or repeatedly |
| 9 | Fills an entry of the [link table](../architecture/modules.md) |
| 10 | Asks the linker to check that a symbol has the right type |
| 11 | Fills a double word with an address |
| 12, 13, 14 | Nothing, and comments |
| 15, 16, 17 | Chooses SB, the entry point, and a handler for errors |
| 18 | Describes types |

**A module in the file becomes a module in memory,** with a descriptor, a link table and SB of its own. The architecture is used as National intended.

### Numbers

Most are stored like a [displacement](../encoding/displacements.md), but not quite {src}`AOF84 2`:

| First byte | Length | Value |
|---|---|---|
| `0xxxxxxx` | 1 | 7 bits |
| `10xxxxxx` | 2 | 14 bits, high byte first |
| `110xxxxx` | 4 | 29 bits, high byte first |
| `11100000` | 5 | 32 bits in the next four bytes, *low* byte first |

A program that reads displacements can't be used unchanged. Strings have a byte for their length, then characters.

### Areas

Each area has flags for read-only, position-independent, shared, code and common, and an alignment as a power of two {src}`AOF84 5-7`. Any module has at most one area of code.

### Link entries

The commonest kinds are the address of a symbol, and a [procedure descriptor](../architecture/modules.md) for {insn}`CXP` {src}`AOF84 10-11`. Entry numbers may be negative, so that more of them fit a short displacement.

## Others

| Format | Used by | What we know |
|---|---|---|
| Plain image | Programs under [Pandora](../systems/pandora.md), and panasm | Only bytes. The addresses are in the disc's catalogue |
| COFF | National's GNX tools {src}`DB86 9-7` | The usual format of System V |
| a.out | GENIX | Derived from Berkeley Unix |
| `.E32`, `.O32` | Definicon | Not studied |

## See also

[Modules](../architecture/modules.md), [Recognising compiled code](compiled-code.md)
