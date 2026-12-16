# MOVX*i*D: Move with sign extension to a double word

```{instruction} MOVXiD
```

## Description

`MOVXBD` extends a signed byte to a double word, and `MOVXWD` extends a signed word. The new bits are copies of the
sign, so the number keeps its value {src}`ISR 5-109`.

For unsigned numbers, use `MOVZiD`. `MOVi` doesn't extend at all: into a register, it leaves the old upper bits in place.

## Examples

```{example} MOVXBD R1, R0
:values: |
:  R1 | H'000000F0 | H'000000F0
:  R0 | H'AAAAAAAA | H'FFFFFFF0
-16 as a byte becomes -16 as a double word.
```

```{example} MOVXWD 4(R3), R0
:values: |
:  4(R3) | H'1234 | H'1234
:  R0 | H'AAAAAAAA | H'00001234
A positive number gets zeros.
```

## Timing

```{timings}
3 mi-movxbd-a | MOVXBD 4(R3), R0 | Byte from memory
- | MOVXWD 4(R3), R0 | Word from memory, even address
- | MOVXBD R1, R0 | Registers
```

### Cost model

Use 8 clocks for the operation in the [shared model](../timing/cost-model.md) {evidence}`modelled`. We measured it only with
a byte from memory into a register, and assume the same for other operands.

## Uses and pitfalls

- **Extend a subscript before using it.** The [scaled index](../addressing-modes/scaled-index.md) mode uses all 32 bits of its register.
- **Loading a constant from -128 to 127:** `MOVXBD -100, R0` takes four bytes, against six for `MOVD`.
- **It is slower than `MOVZiD`** by about 4 clocks.
- **The source and destination can be the same register,** as in `MOVXBD R0, R0`.
- **No flags change.** To test the number, compare it.

## See also

{insn}`MOVZiD`, {insn}`MOVXBW`, {insn}`MOVi`
