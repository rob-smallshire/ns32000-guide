# SUBC*i*: Subtract with carry

```{instruction} SUBCi
```

## Description

`SUBCi` subtracts the source and the {flag}`C` flag from the destination. It continues a subtraction that is too
long for one instruction: subtract the lowest parts with `SUBi`, then each higher part with `SUBCi`
{src}`ISR 3-4`.

C holds a *borrow*. It is set by one subtraction when the next part up has to give 1.

At the end, C and {flag}`F` describe the whole number, because they come from its highest part.

## Examples

```{example} SUBCB 32, R1
:values: |
:  R1 | H'00000050 | H'0000002F
:  C | 1 | 0
:  F | any | 0
80 - 32 - 1 = 47.
```

```{example} SUBCD R1, R3
:values: |
:  R1 | H'00000000 | H'00000000
:  R3 | H'00000000 | H'FFFFFFFF
:  C | 1 | 1
:  F | any | 0
Borrowing from zero gives -1, and borrows again.
```

[Integers longer than 32 bits](../guide/long-integers.md) puts it to work.

## Timing

National gives the same times as for `ADDi` {src}`ISR B-5, B-10`. We haven't timed it ourselves, so we assume they are
the same on the chip {evidence}`inferred`. See [the cost model for ADDi](addi.md#cost-model).

```{timings}
- | SUBCD R1, R0 | Registers
- | SUBCD 4(R3), R0 | From memory, even address
- | SUBCD R1, 4(R3) | To memory, even address
```

## Uses and pitfalls

- **Don't start with it** unless C is known to be clear. Begin with `SUBi`.
- **Moves keep C,** but `ADDQi` changes it. To step a pointer between subtractions, use `ADDR`.

## See also

{insn}`SUBi`, {insn}`ADDCi`, {insn}`DEIi`, {insn}`NEGi`
