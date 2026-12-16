# Operands that aren't general

Some operands can't use the addressing modes. They are either in the basic instruction, or come after everything else.

## In the basic instruction

| Operand | Bits | Values |
|---|---|---|
| `reg` | 3 | R0 to R7 |
| Quick constant | 4 | −8 to 7 |
| Condition | 4 | See [below](#conditions) |
| Processor register | 4 | See [below](#processor-registers) |
| MMU register | 4 | See [MMU registers](../memory-management/registers.md) |
| Configuration | 4 | `C`, `M`, `F`, `I`, from high to low. See {insn}`SETCFG` |
| String options | 4 | See [below](#string-options) |

### Conditions

| | | | |
|---|---|---|---|
| 0000 | `EQ` | 1000 | `FS` |
| 0001 | `NE` | 1001 | `FC` |
| 0010 | `CS` | 1010 | `LO` |
| 0011 | `CC` | 1011 | `HS` |
| 0100 | `HI` | 1100 | `LT` |
| 0101 | `LS` | 1101 | `GE` |
| 0110 | `GT` | 1110 | Always |
| 0111 | `LE` | 1111 | Never |

Each pair differs only in the lowest bit, and has opposite meanings. {insn}`Bcond` explains them.

### Processor registers

For {insn}`LPRi` and {insn}`SPRi`:

| | | | |
|---|---|---|---|
| 0000 | `UPSR` | 1000 | `FP` |
| 0001 | `DCR` * | 1001 | `SP` |
| 0010 | `BPC` * | 1010 | `SB` |
| 0011 | `DSR` * | 1011 | `USP` * |
| 0100 | `CAR` * | 1100 | `CFG` * |
| 0101 | Reserved | 1101 | `PSR` |
| 0110 | Reserved | 1110 | `INTBASE` |
| 0111 | Reserved | 1111 | `MOD` |

Those with a star need an NS32532 or an NS32GX32. They are reserved on others {src}`32532DS pdf 86`.

### String options

| Bits | Meaning |
|---|---|
| 18 and 17 | 00: none. 01: `W`. 11: `U`. 10 is reserved |
| 16 | 1: `B`, backward |
| 15 | 1: translated, as in {insn}`MOVST`. Then `i` must be 00 |

## After the other parts

| Instructions | Operand | Stored as |
|---|---|---|
| {insn}`Bcond` {insn}`BR` {insn}`BSR` {insn}`ACBi` | Target | Displacement from the *start* of the instruction |
| {insn}`CXP` | Entry of the link table | Displacement |
| {insn}`RET` {insn}`RXP` {insn}`RETT` | Bytes to remove | Displacement |
| {insn}`ENTER` | Registers, then the size of the frame | A byte, then a displacement |
| {insn}`SAVE` {insn}`EXIT` {insn}`RESTORE` | Registers | A byte |
| {insn}`MOVMi` {insn}`CMPMi` | How many | Displacement: the number of *bytes*, less the size of one element |
| {insn}`EXTi` {insn}`INSi` | Length in bits | Displacement |
| {insn}`EXTSi` {insn}`INSSi` | Offset and length | A byte: the offset in bits 7 to 5, and the length less one in bits 4 to 0 |

### Lists of registers

The byte has a bit for each register. **The order is reversed between saving and restoring:**

| Bit | 7 | 6 | 5 | 4 | 3 | 2 | 1 | 0 |
|---|---|---|---|---|---|---|---|---|
| {insn}`SAVE`, {insn}`ENTER` | R7 | R6 | R5 | R4 | R3 | R2 | R1 | R0 |
| {insn}`RESTORE`, {insn}`EXIT` | R0 | R1 | R2 | R3 | R4 | R5 | R6 | R7 |

So the processor always works from bit 0 up. It saves R0 first, and restores it last.

```{example} SAVE [R0, R1, R7]
The list is H'83.
```

```{example} RESTORE [R0, R1, R7]
The same list is H'C1.
```

## See also

[The parts of an instruction](parts.md), [Formats](formats.md), [Displacements](displacements.md)
