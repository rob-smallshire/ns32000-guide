# DIV*f*: Divide floating

```{instruction} DIVf
```

## Description

`DIVF` divides in single precision and `DIVL` in double. Both divide the destination by the source and
leave the quotient in the destination. Note the order: `DIVF F1, F0` computes F0 ÷ F1.

A double-precision operand in registers takes
a pair, named by its even register, so `DIVL F2, F0` divides F0/F1 by F2/F3 {src}`ISR 4-18`.

If the quotient can't be represented exactly, it is rounded as the {term}`FSR` directs, and IF is set.

## Examples

```{example} DIVF F1, F0
:values: |
:  F1 | H'40800000 (4.0) | H'40800000 (4.0)
:  F0 | H'41200000 (10.0) | H'40200000 (2.5)
Exact, so IF doesn't change.
```

```{example} DIVL -8(FP), F2
Divide the double in F2 and F3 by a local variable.
```

## Timing

```{timings}
3 divf | DIVF F1, F0 | Registers, single precision | 89
3 divl | DIVL F4, F0 | Registers, double precision | 119
3 mf-divf-a | DIVF 4(R3), F0 | Divisor in memory, even address | 101
3 ml-divl-a | DIVL 8(R3), F0 | Divisor in memory, even address | 142
```

[How to read these figures](addi.md#timing) is explained with `ADDi`.

- **The time depends on the numbers.** A quotient below 1 takes about 2 clocks more than one of 1 or above
  {evidence}`measured`. Zero divided by anything else takes only about 32.
- **Some divisions take 6 clocks longer than others,** depending on the operands' bits. We haven't found
  the rule {evidence}`measured`. The model doesn't include this step, so it can be about 5% out.
- **The CPU waits.** It doesn't run other instructions while the FPU divides {evidence}`measured`.

## Uses and pitfalls

- **Dividing repeatedly by the same number?** Multiply by its reciprocal, if you can accept a slightly
  different rounding. `MULF` takes about 53 clocks between registers {evidence}`measured`.
- **Division by zero always traps,** as does 0 ÷ 0. The FSR can't disable either one {src}`ISR 2-13, 5-57`.
- **Use an even register with `DIVL`.** An odd one doesn't trap, and the result isn't defined.

## See also

{insn}`MULf`, {insn}`ADDf`, {insn}`SUBf`, {insn}`DIVi`, {insn}`LFSR`
