# SUB*i*: Subtract

```{instruction} SUBi
```

## Description

`SUBi` subtracts the source from the destination, and leaves the difference in the destination. Note the order:
`SUBD R1, R0` computes R0 - R1.

As with `ADDi`, the subtraction is the same for signed and unsigned numbers, and only the flags differ. {flag}`C` is
set if an unsigned subtraction had to borrow, so that the true answer is below zero. {flag}`F` is set if a signed one
overflowed {src}`ISR 3-6`.

**C is a borrow, not a carry.** Some processors, such as the 6502 and the ARM, clear their carry to show a borrow.
The NS32000 sets it.

Neither {flag}`Z` nor {flag}`N` changes. See
[the PSR](../architecture/processor-status-register.md#arithmetic-doesnt-set-z-or-n).

## Examples

```{example} SUBB R1, R0
:values: |
:  R1 | H'00000001 | H'00000001
:  R0 | H'AAAAAA7F | H'AAAAAA7E
:  C | any | 0
:  F | any | 0
127 - 1 = 126. The top three bytes of R0 are untouched.
```

```{example} SUBD R1, R0
:values: |
:  R1 | H'00000005 | H'00000005
:  R0 | H'00000003 | H'FFFFFFFE
:  C | any | 1
:  F | any | 0
As signed numbers 3 - 5 = -2, which fits, so F is clear. As unsigned numbers it would be below zero, so C is set.
```

## Timing

```{timings}
7 simple-subd-rr | SUBD R1, R0 | Registers
7 simple-subd-mr | SUBD 4(R3), R0 | From memory, even address
7 simple-subd-rm | SUBD R1, 4(R3) | To memory, even address
7 simple-subd-mm | SUBD 4(R3), 8(R3) | Memory to memory, both even
```

It takes exactly as long as {insn}`ADDi` in every form {evidence}`measured`, so use [the cost model for ADDi](addi.md#cost-model).

## Uses and pitfalls

- **To subtract 1 to 8,** use `ADDQi` with a negative constant. It's shorter, but leaves the opposite C.
- **To compare without changing anything,** use `CMPi`, which does set Z and N.
- **To subtract the other way round,** as in R1 - R0 into R0, do `SUBD R1, R0` then `NEGD R0, R0`.

## See also

{insn}`SUBCi`, {insn}`ADDi`, {insn}`ADDQi`, {insn}`NEGi`, {insn}`CMPi`, {insn}`SUBPi`, {insn}`SUBf`
