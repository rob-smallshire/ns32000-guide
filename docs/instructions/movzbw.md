# MOVZBW: Move byte to word with zero extension

```{instruction} MOVZBW
```

## Description

`MOVZBW` extends an unsigned byte to a word. The new bits are zeros, so the number keeps its value
{src}`ISR 5-111`.

**Only the low 16 bits of a register change.** To fill the whole register, use `MOVZBD`.

For signed bytes, use `MOVXBW`.

## Examples

```{example} MOVZBW -4(FP), R0
:values: |
:  -4(FP) | H'FF | H'FF
:  R0 | H'AAAAAAAA | H'AAAA00FF
255 as a byte stays 255.
```

## Timing

```{timings}
7 simple-movzbw-rr | MOVZBW R1, R0 | Registers
7 simple-movzbw-mr | MOVZBW 4(R3), R0 | Byte from memory
7 simple-movzbw-rm | MOVZBW R1, 4(R3) | To a word in memory, even address
```

From memory or between registers, it takes exactly as long as {insn}`MOVZiD`.

### Cost model

Use the [shared model](../timing/cost-model.md), with these clocks for the operation {evidence}`modelled`:

```{model-clocks}
MOVZiD.register | Register to register
MOVZiD | Memory to register
MOVZiD.memory + register_to_memory | Register to memory
```

## Uses and pitfalls

- **Use it when the result is a word in memory,** or before a word multiplication such as `MULW`.
- **In a register, the double word form is usually better,** because it leaves no old bits behind.

## See also

{insn}`MOVZiD`, {insn}`MOVXBW`, {insn}`MOVi`
