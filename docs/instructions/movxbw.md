# MOVXBW: Move byte to word with sign extension

```{instruction} MOVXBW
```

## Description

`MOVXBW` extends a signed byte to a word. The new bits are copies of the sign, so the number keeps its value
{src}`ISR 5-109`.

**Only the low 16 bits of a register change.** To fill the whole register, use `MOVXBD`.

For unsigned bytes, use `MOVZBW`.

## Examples

```{example} MOVXBW 2(SB), R0
:values: |
:  2(SB) | H'F0 | H'F0
:  R0 | H'AAAAAAAA | H'AAAAFFF0
-16 as a byte becomes -16 as a word.
```

## Timing

```{timings}
7 simple-movxbw-rr | MOVXBW R1, R0 | Registers
7 simple-movxbw-mr | MOVXBW 4(R3), R0 | Byte from memory
7 simple-movxbw-rm | MOVXBW R1, 4(R3) | To a word in memory, even address
```

From memory or between registers, it takes exactly as long as {insn}`MOVXiD`.

### Cost model

Use the [shared model](../timing/cost-model.md), with these clocks for the operation {evidence}`modelled`:

```{model-clocks}
MOVXiD.register | Register to register
MOVXiD | Memory to register
MOVXiD.memory + register_to_memory | Register to memory
```

## Uses and pitfalls

- **Use it when the result is a word in memory,** or before a word multiplication such as `MULW`.
- **In a register, the double word form is usually better,** because it leaves no old bits behind.

## See also

{insn}`MOVXiD`, {insn}`MOVZBW`, {insn}`MOVi`
