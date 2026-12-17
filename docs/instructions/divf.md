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
7 divide-divf | DIVF F1, F0 | Registers, single precision | 89
7 divide-divl | DIVL F4, F0 | Registers, double precision | 119
3 mf-divf-a | DIVF 4(R3), F0 | Divisor in memory, even address | 101
3 ml-divl-a | DIVL 8(R3), F0 | The same, double precision | 142
7 float-divf-rm | DIVF F1, 4(R3) | Dividend in memory, even address
7 float-divl-rm | DIVL F4, 16(R3) | The same, double precision
```

### Cost model

Start from the time between registers {evidence}`modelled`:

| | `DIVF` | `DIVL` |
|---|---|---|
| Between registers | 79 | 108 |
| The dividend's fraction is smaller than the divisor's | + 2 | + 2 |
| The chip has to correct the quotient | + 6 | + 6 |
| The dividend is zero | 32 in all | not measured |

For operands in memory, see [speed](../floating-point/speed.md#operands-in-memory). The CPU waits for the whole of that time. It doesn't run other instructions while the FPU divides
{evidence}`measured`.

Between two numbers from 1 to 2, the dividend's fraction is the smaller when the quotient is below 1.

### The correction

Of two divisions that look alike, one may take 6 clocks more. It depends on the bits of the quotient beyond those that are kept. To predict it {evidence}`modelled`:

1. Divide the dividend's fraction by the divisor's, both taken from 1 to 2, to many more places than the result has.
2. Multiply by 2²⁵ for `DIVF`, or 2⁵⁴ for `DIVL`.
3. Look at the part after the point. If it is more than about 0.4, add 6.

| The part after the point | Corrected? {evidence}`measured` |
|---|---|
| 0, when the division is exact | Never |
| Below 0.13 | Never |
| Between | Sometimes |
| Above 0.76 | Always |

So the rule is wrong for about one division in five, and then about 6 clocks out. The bounds come from 97 tries of `DIVF`. The 32 of `DIVL` fit within them.

It looks as if the FPU works out several bits at a time from an estimate. If the last step takes too much, it has to add some back {evidence}`inferred`.

## Uses and pitfalls

- **Dividing repeatedly by the same number?** Multiply by its reciprocal, if you can accept a slightly
  different rounding. `MULF` takes about 53 clocks between registers {evidence}`measured`.
- **Division by zero always traps,** as does 0 ÷ 0. The FSR can't disable either one {src}`ISR 2-13, 5-57`.
- **Use an even register with `DIVL`.** An odd one doesn't trap, and the result isn't defined.

## See also

{insn}`MULf`, {insn}`ADDf`, {insn}`SUBf`, {insn}`DIVi`, {insn}`LFSR`
