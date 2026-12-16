# Encoding of addressing modes

A general operand is chosen by five bits {src}`ISR 4-16`:

| Bits | Mode | Written | Adds |
|---|---|---|---|
| `00nnn` | {mode}`Register` | `R3` or `F3` | Nothing |
| `01nnn` | {mode}`Register relative` | `8(R3)` | A displacement |
| `10000` | {mode}`Memory relative` | `4(8(FP))` | Two displacements, the inner one first |
| `10001` | | `4(8(SP))` | |
| `10010` | | `4(8(SB))` | |
| `10011` | Reserved | | |
| `10100` | {mode}`Immediate` | `5` | The constant, as long as the operand |
| `10101` | {mode}`Absolute` | `@H'2000` | A displacement |
| `10110` | {mode}`External` | `EXT(2)+4` | Two displacements: the link table entry, then the offset |
| `10111` | {mode}`Top of stack` | `TOS` | Nothing |
| `11000` | {mode}`Memory space` | `8(FP)` | A displacement |
| `11001` | | `8(SP)` | |
| `11010` | | `8(SB)` | |
| `11011` | | `*+8` | |
| `111ss` | {mode}`Scaled index` | `8(FP)[R1:D]` | An index byte, then whatever its base mode adds |

For scaled index, `ss` is the scale: 00 for `:B`, 01 for `:W`, 10 for `:D` and 11 for `:Q`. Note that this isn't the same code as `i`.

## The index byte

```{bit-fields} An index byte
base mode | 5 | operand0
register | 3 | operand1
```

The base can be any mode but immediate or another scaled index.

```{example} MOVD 8(FP)[R1:D], R0
The mode is 11110. The index byte C1 is 11000 for memory space with FP, and 001 for R1.
```

## Whether a register number means R or F

The encoding doesn't say. It depends on the instruction, and so a disassembler needs to know the kind of each operand. {insn}`MOVif` has one of each.

## See also

[Addressing modes](../addressing-modes/index.md), [Displacements](displacements.md), [The parts of an instruction](parts.md)
