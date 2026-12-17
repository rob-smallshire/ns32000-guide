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
7 simple-movxbd-rr | MOVXBD R1, R0 | Registers
7 simple-movxbd-mr | MOVXBD 4(R3), R0 | Byte from memory
7 simple-movxwd-mr | MOVXWD 4(R3), R0 | Word from memory, even address
7 simple-movxbd-rm | MOVXBD R1, 4(R3) | To memory, even address
```

### Cost model

Use the [shared model](../timing/cost-model.md), with these clocks for the operation {evidence}`modelled`:

```{model-clocks}
MOVXiD.register | Register to register
MOVXiD | Memory to register
MOVXiD.memory + register_to_memory | Register to memory
```

## Uses and pitfalls

- **Extend a subscript before using it.** The [scaled index](../addressing-modes/scaled-index.md) mode uses all 32 bits of its register.
- **Loading a constant from -128 to 127:** `MOVXBD -100, R0` takes four bytes, against six for `MOVD`.
- **It is slower than `MOVZiD`** by about 4 clocks.
- **The source and destination can be the same register,** as in `MOVXBD R0, R0`.
- **No flags change.** To test the number, compare it.

## See also

{insn}`MOVZiD`, {insn}`MOVXBW`, {insn}`MOVi`
