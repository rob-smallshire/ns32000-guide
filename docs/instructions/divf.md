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

National's figures are the worst case {src}`DB88 pdf 832`, and no division between registers took longer.

### Cost model

Start from the time between registers {evidence}`modelled`:

| | `DIVF` | `DIVL` |
|---|---|---|
| Between registers | 79 | 108 |
| The dividend's fraction is smaller than the divisor's | + 2 | + 2 |
| The chip has to [correct the quotient](#the-correction) | + 6 | + 6 |
| The dividend is zero | 32 in all | not measured |

For operands in memory, see [speed](../floating-point/speed.md#operands-in-memory). The CPU waits for the whole of that time. It doesn't run other instructions while the FPU divides
{evidence}`measured`.

Between two numbers from 1 to 2, the dividend's fraction is the smaller when the quotient is below 1.

### The correction

Of two divisions that look alike, one may take 6 clocks more. It depends on how the FPU divides.

**The NS32081 Rev. D behaves exactly as a radix-2 SRT divider would, in every division we timed** {evidence}`measured`. We chose the design from 183 divisions, and it then predicted the other 46 correctly. No other kind of divider that we simulated comes close. So we conclude that it very probably is one {evidence}`inferred`. We can see only its timing, not its circuit, and we've found nothing by National that says.

SRT division is named after Sweeney, Robertson and Tocher, who each devised it in the late 1950s. It works like this:

- **It finds one bit of the quotient at each step.** A step doubles the remainder, then subtracts the divisor, adds it, or does neither.
- **It chooses by a rough estimate.** The remainder is kept as two numbers, a sum and a carry, so that no step waits for a carry to travel along the whole word. Only their top bits are added, to decide what to do.
- **It can go too far.** If the remainder is negative at the end, the quotient is one too high, and has to be corrected. That is when the division takes 6 clocks more.

This predicts it {evidence}`modelled`:

```python
import math

FRACTION = 55                       # bits kept after the point

def corrected(dividend, divisor, steps):
    """Whether a division takes 6 clocks more. Use 26 steps for DIVF, and 55 for DIVL."""
    def fraction(value):            # from 1 to 2, as a whole number
        return int(math.frexp(abs(value))[0] * 2 ** (FRACTION + 1))

    total, carry, d = fraction(dividend) // 2, 0, fraction(divisor)
    for _ in range(steps):
        total, carry = 2 * total, 2 * carry
        estimate = (total >> FRACTION) + (carry >> FRACTION)
        if estimate >= 0:
            change, one = ~d, 1     # subtract the divisor
        elif estimate < -1:
            change, one = d, 0      # add it
        else:
            change, one = 0, 0
        total, carry = (total ^ carry ^ change,
                        (total & carry | total & change | carry & change) << 1 | one)
    return total + carry < 0
```

The dividend mustn't be zero. `corrected(1.5, 1.875, 26)` is `False`, and `corrected(1.5, 1.9375, 26)` is `True`, as we measured.

**How the others did.** The 229 divisions were between registers, 178 in single precision and 51 in double. Non-restoring division, the simpler method that always adds or subtracts, is right about 177 of them. The best of many radix-4 SRT dividers, which find two bits at a time, is right about 173. Always saying "no" is right about 134. `DIVL` also takes 29 more clocks than `DIVF`, and its results have 29 more bits, which suggests one bit a clock.

Another revision may differ. National certainly knew the method later: it applied for a patent on a radix-4 SRT divider, with a priority date in 1989 {src}`EP0431417`. The patent doesn't mention the NS32081.

## Uses and pitfalls

- **Dividing repeatedly by the same number?** Multiply by its reciprocal, if you can accept a slightly
  different rounding. `MULF` takes about 53 clocks between registers {evidence}`measured`.
- **Division by zero always traps,** as does 0 ÷ 0. The FSR can't disable either one {src}`ISR 2-13, 5-57`.
- **Use an even register with `DIVL`.** An odd one doesn't trap, and the result isn't defined.

## See also

{insn}`MULf`, {insn}`ADDf`, {insn}`SUBf`, {insn}`DIVi`, {insn}`LFSR`
