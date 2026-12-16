# Assembly languages

Everyone used National's names for the instructions. Nearly everything else differs.

**This guide uses National's syntax,** as in the *Instruction Set Reference Manual* {src}`ISR` and the GENIX assembler {src}`GENIXAS`.

## Side by side

| | National | Acorn | GNU |
|---|---|---|---|
| Comment | `;` | `;` | `#` |
| Label | `name:` | `name` in the first column | `name:` |
| Hexadecimal | `H'1F` | `#X1F` or `:1F` | `0x1F` |
| This address | `*` | `$` | `.` |
| A constant | `MOVD 100, R0` | `MOVD =100,R0` | `movd 100, r0` |
| Absolute address | `@100` | `@100` | `@100` |
| External | `EXT(1)` | `EXTERNAL(1)` | `EXT(1)` |
| String options | `MOVSB B, U` | `MOVSB [B,U]` | `movsb [b,u]` |
| Directives | `.byte`, `.double` | `DCB`, `DCD` | `.byte`, `.long` |
| Forcing a length | `BR x:W` | none | |

Sources: {src}`GENIXAS` {src}`ACASM 8`, and the source of GNU's assembler.

## A number alone

**This is the difference that bites.** `MOVD 100, R0` loads 100 in National's language. In Acorn's, it loads from *memory* at address 100, and the constant needs `=` {src}`ACASM 11`.

For the quick instructions, such as {insn}`MOVQi`, Acorn's `=` is optional.

## A name alone

In National's language a name remembers *how* to reach the thing it names {src}`GENIXAS`:

| Defined in | `MOVD name, R0` becomes |
|---|---|
| The program section | `name(PC)` |
| The static section | `name(SB)` |
| Another module | `EXT(n)` |
| A `.equ` with `8(FP)` | `8(FP)` |

Acorn's works in much the same way.

## Arithmetic

| | National | Acorn |
|---|---|---|
| And, or, exclusive or | `AND` `OR` `XOR` | `&` `\|` `~` |
| Shift | `SHL` `SHR` | `<<` `>>` |
| Remainder | `MOD` | `%` |
| `-7 / 2` | −4, rounding down | −3, towards zero |
| `A * B`, then *and* with `C`, without brackets | `(A * B) AND C` | `A * (B & C)` |

In National's, `AND` and the shifts bind like `*`, and `OR` and `XOR` like `+`. In Acorn's, logic binds *tighter* than `*` {src}`ACASM 10`.

## The assemblers

**National's GENIX assembler** (1983) set the syntax. Its manual is the fullest account {src}`GENIXAS`. **National's later GNX tools** may have changed some of it. We haven't found their manual. One sample, in a later manual, has `$` before constants as in Unix {src}`CG16PRS 2-38`.

**TDS** was in the ROM of National's [boards](../systems/db32016.md). It is a small subset: names have two characters, and floating-point registers are written `R0` to `R7` {src}`TDS A-6`.

**Acorn's assembler** ran under [Panos](../systems/pandora.md#panos). Its files call it ZASM {src}`MARTIN87 12`. It has macros and conditional assembly, and its strings come in two kinds: `'plain'`, and `"counted"` with a length in front.

**CSD's assembler** was sold with Definicon's DSI-32 board. It is a separate program that follows GENIX closely, with leading dots optional. It has a fault: its table gives the wrong first byte for `IBITW` {evidence}`inferred`.

**Edinburgh University's** was for boards attached to its own workstations {src}`APMASM`. **GNU's** was dropped from later versions with the rest of NS32000 support.

## See also

[panasm](panasm.md), [Addressing modes](../addressing-modes/index.md), [Object formats](object-formats.md)
