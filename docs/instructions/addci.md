# ADDC*i*: Add with carry

```{instruction} ADDCi
```

## Description

`ADDCi` adds the source and the {flag}`C` flag to the destination. It continues an addition that is too long for
one instruction: add the lowest parts with `ADDi`, then each higher part with `ADDCi`
{src}`ISR 3-4`.

Moves don't change C, so you can load and store the parts between additions.

At the end, C and {flag}`F` describe the whole number, because they come from its highest part.

## Examples

```{example} ADDCB 32, R0
:values: |
:  R0 | H'AAAAAA0F | H'AAAAAA30
:  C | 1 | 0
:  F | any | 0
15 + 32 + 1 = 48.
```

```{example} ADDCD 8(SB), R0
:values: |
:  8(SB) | H'FFFFFFFF | H'FFFFFFFF
:  R0 | H'00000030 | H'00000030
:  C | 1 | 1
:  F | any | 0
Adding -1 and the carry leaves R0 as it was, and carries out again.
```

[Integers longer than 32 bits](../guide/long-integers.md) puts it to work.

## Timing

```{timings}
7 simple-addcd-rr | ADDCD R1, R0 | Registers
7 simple-addcd-mr | ADDCD 4(R3), R0 | From memory, even address
7 simple-addcd-rm | ADDCD R1, 4(R3) | To memory, even address
7 simple-addcd-mm | ADDCD 4(R3), 8(R3) | Memory to memory, both even
```

It takes exactly as long as {insn}`ADDi` in every form {evidence}`measured`, so use [the cost model for ADDi](addi.md#cost-model).

## Uses and pitfalls

- **Watch what sits between the additions.** `ADDQi` and `CMPi` are the usual culprits: the first changes C, and
  the second doesn't. To step a pointer without disturbing C, use `ADDR`.
- **To add only the carry,** use `ADDCD 0, R1`. The zero is a six-byte instruction's {mode}`immediate`, so if you
  have a register that holds zero, use that.

## See also

{insn}`ADDi`, {insn}`SUBCi`, {insn}`MEIi`
