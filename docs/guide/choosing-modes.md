# Choosing addressing modes

Any general operand can use any of the [nine modes](../addressing-modes/index.md). This page is about which to use for what.

## Where the data is

| Data | Mode | Example |
|---|---|---|
| What you use most | {mode}`Register` | `R4` |
| A small constant | Quick, in {insn}`MOVQi` {insn}`ADDQi` {insn}`CMPQi` | `3` |
| Another constant | {mode}`Immediate` | `1000` |
| A local variable | {mode}`Memory space`, FP | `-4(FP)` |
| An argument | {mode}`Memory space`, FP | `8(FP)` |
| A global variable of this module | {mode}`Memory space`, SB | `12(SB)` |
| A global variable of another module | {mode}`External` | `EXT(2)+4` |
| A constant stored with the program | {mode}`Memory space`, PC | `table` |
| A device's register | {mode}`Absolute` | `@H'FFFFF0` |
| A field of a record, with its address in a register | {mode}`Register relative` | `8(R3)` |
| … with its address in a local variable | {mode}`Memory relative` | `8(-4(FP))` |
| An element of an array | {mode}`Scaled index` on any of these | `-40(FP)[R1:D]` |
| A temporary value | {mode}`Top of stack` | `TOS` |

## Two addresses in one instruction

Both operands of most instructions are general. So there is often no need for a register in between:

```
        ADDD    8(FP), 12(SB)           ; global := global + argument
        MOVD    8(FP), TOS              ; pass an argument on
        CMPD    0(R1)[R2:D], -4(FP)     ; compare an element with a local variable
```

That makes short programs, and leaves registers free. It isn't always the quickest way. If you need a value twice, load it.

## Moving the work into the address

The address calculation is an addition, and perhaps a multiplication, that costs little. {insn}`ADDR` gives its result:

```
        ADDR    4(R1), R2               ; R2 := R1 + 4
        ADDR    0(R1)[R2:D], R3         ; R3 := R1 + 4 * R2
        ADDR    0(R1)[R1:D], R3         ; R3 := 5 * R1
        ADDR    @1000, R0               ; R0 := 1000, in four bytes instead of six
```

## Size and speed

For loading a double word with `MOVD`, from an even address:

| Operand | Bytes | Clocks {evidence}`measured` |
|---|---|---|
| `R1` | 2 | 4 |
| `1000` | 6 | 12 |
| `8(FP)` | 3 | 16 |
| `1000(FP)` | 4 | 17 |
| `100000(FP)` | 6 | 21 |
| `8(FP)[R1:D]` | 4 | 26 |
| `4(8(FP))` | 4 | 29 |
| `EXT(2)` | 4 | 41 |

- **Put the variables you use most near FP and SB,** within 64 bytes. Then their displacements take one byte.
- **Replace a pointer in memory with one in a register** as soon as you use it twice. `4(8(FP))` costs 29 clocks each time. Loading `8(FP)` costs 16, and then each use of `4(R3)` costs 16.
- **Take {mode}`External` addresses once.** `ADDR EXT(2), R3` before a loop saves 25 clocks for each use.
- **Scaled index saves a register and an addition,** but costs about 10 clocks. Moving a pointer with {insn}`ADDQi` costs about 4. In a short loop, the pointer wins.

## Code that can move

A program that uses only registers, FP, SB, TOS and PC works wherever it is loaded. Labels become PC-relative displacements. Avoid {mode}`Absolute`, except for devices and fixed system tables.

National's software relied on this. [Modules](../architecture/modules.md) explains the rest of the scheme.

## See also

[Access classes](../addressing-modes/access-classes.md), [Arrays](arrays.md), [Procedures and stack frames](procedures.md), [Writing fast code](fast-code.md)
