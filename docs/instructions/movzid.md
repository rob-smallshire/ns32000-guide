# MOVZ*i*D: Move with zero extension to a double word

```{instruction} MOVZiD
```

## Description

`MOVZBD` extends an unsigned byte to a double word, and `MOVZWD` extends an unsigned word. The new bits are zeros, so the
number keeps its value {src}`ISR 5-111`.

For signed numbers, use `MOVXiD`. `MOVi` doesn't extend at all: into a register, it leaves the old upper bits in place.

## Examples

```{example} MOVZBD R1, R0
:values: |
:  R1 | H'123456F0 | H'123456F0
:  R0 | H'AAAAAAAA | H'000000F0
240 as a byte stays 240.
```

```{example} MOVZBD 0(R1), R0
Fetch a character, clearing the rest of the register.
```

## Timing

```{timings}
7 simple-movzbd-rr | MOVZBD R1, R0 | Registers
7 simple-movzbd-mr | MOVZBD 4(R3), R0 | Byte from memory
7 simple-movzwd-mr | MOVZWD 4(R3), R0 | Word from memory, even address
7 simple-movzbd-rm | MOVZBD R1, 4(R3) | To memory, even address
```

### Cost model

Use the [shared model](../timing/cost-model.md), with these clocks for the operation {evidence}`modelled`:

```{model-clocks}
MOVZiD.register | Register to register
MOVZiD | Memory to register
MOVZiD.memory + register_to_memory | Register to memory
```

## Uses and pitfalls

- **Extend a subscript before using it.** The [scaled index](../addressing-modes/scaled-index.md) mode uses all 32 bits of its register.
- **Push bytes as double words,** with `MOVZBD R0, TOS`, to keep the [stack](../addressing-modes/top-of-stack.md) even.
- **For any other number of bits,** use `EXTi`, or `ANDi` with a mask.
- **The source and destination can be the same register,** as in `MOVZBD R0, R0`.
- **No flags change.** To test the number, compare it.

## See also

{insn}`MOVXiD`, {insn}`MOVZBW`, {insn}`MOVi`, {insn}`EXTi`
