# Addressing modes

Most NS32000 operands are *general*: the same set of modes is open to each of them, whatever the
instruction. {insn}`ADDi`, for example, can add one memory location straight to another.

| Mode | Syntax | Operand |
|---|---|---|
| [Register](register.md) | `R3`, `F2` | The register itself |
| [Immediate](immediate.md) | `1234` | A value in the instruction |
| [Absolute](absolute.md) | `@H'8000` | At a fixed address |
| [Register relative](register-relative.md) | `8(R3)` | At a register plus a displacement |
| [Memory space](memory-space.md) | `8(FP)`, `8(SP)`, `8(SB)`, `*+8` | At a dedicated register plus a displacement |
| [Memory relative](memory-relative.md) | `4(8(FP))` | Through a pointer in memory |
| [External](external.md) | `EXT(2)+4` | Through the module's link table |
| [Top of stack](top-of-stack.md) | `TOS` | On the stack, pushed or popped |
| [Scaled index](scaled-index.md) | `8(R3)[R1:D]` | At the address another mode gives, plus a register times 1, 2, 4 or 8 |

Three of them behave differently depending on whether an operand is read, written or used for its address. See
[access classes](access-classes.md).

## Choosing one

From quickest to slowest, loading a double word at an even address {src}`PROBE`:

| Mode | Example | Clocks {evidence}`measured` |
|---|---|---|
| Register | `MOVD R1, R0` | 4 |
| Immediate | `MOVD H'12345678, R0` | 12 |
| Register relative, memory space or absolute | `MOVD 8(R3), R0` | 16 to 21, with the length of the displacement |
| Scaled index, on register relative | `MOVD 0(R3)[R4:D], R0` | 23 to 28, with the scale |
| Memory relative | `MOVD 4(8(FP)), R0` | 29 |
| External | `MOVD EXT(2), R0` | 41 |

- Keep what you use most in registers.
- Keep displacements from -64 to 63, and operands at even addresses.
- To follow the same pointer twice, load it into a register.

## How they are encoded

Each general operand has a five-bit field in the {term}`basic instruction`:

| Field | Mode |
|---|---|
| `00nnn` | Register *n* |
| `01nnn` | Register relative, on R*n* |
| `10000`, `10001`, `10010` | Memory relative, on FP, SP, SB |
| `10011` | Reserved |
| `10100` | Immediate |
| `10101` | Absolute |
| `10110` | External |
| `10111` | Top of stack |
| `11000`, `11001`, `11010`, `11011` | Memory space: FP, SP, SB, PC |
| `11100`, `11101`, `11110`, `11111` | Scaled index: B, W, D, Q |

Source: {src}`ISR 4-16`. Index bytes, [displacements](../encoding/displacements.md) and immediates follow the basic instruction,
with the first operand's before the second's.

```{toctree}
:hidden:
register
immediate
absolute
register-relative
memory-space
memory-relative
external
top-of-stack
scaled-index
access-classes
```
