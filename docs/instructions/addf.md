# ADD*f*: Add floating

```{instruction} ADDf
```

## Description

`ADDF` adds in single precision and `ADDL` in double. Each adds the source to the destination {src}`ISR 5-13`. If the sum can't be represented exactly, it is rounded
as the [FSR](../floating-point/registers.md#the-status-register) directs.

## Examples

```{example} ADDF F0, F7
:values: |
:  F0 | H'40840000 (4.125) | H'40840000 (4.125)
:  F7 | H'41D40000 (26.5) | H'41F50000 (30.625)
```

```{example} ADDL F2, 16(SB)
Add the double in F2 and F3 to one in memory.
```

```{example} ADDF 0.5, F0
Add a constant.
```

## Timing

```{timings}
3 addf | ADDF F1, F0 | Registers, two numbers that aren't zero | 74
3 addl | ADDL F4, F0 | Registers, double precision | 74
3 mf-addf-a | ADDF 4(R3), F0 | Source in memory, even address | 86
3 ml-addl-a | ADDL 8(R3), F0 | The same, double precision | 97
7 float-addf-rm | ADDF F1, 4(R3) | Destination in memory, even address
7 float-addl-rm | ADDL F4, 16(R3) | The same, double precision
7 float-addf-mm | ADDF 4(R3), 8(R3) | Both in memory
```

**The time depends on the numbers,** and National's single figure is nearly the worst case. Double precision takes no longer.

### Cost model

To add two numbers, the FPU first shifts the smaller one right until their exponents agree. Afterwards it may have to shift the answer. Take *a* as the difference between
the exponents, and [shift(*a*)](../floating-point/speed.md#shifting) as the cost of shifting by that many places {evidence}`modelled`:

| Between registers | Clocks |
|---|---|
| The signs agree | 56 + shift(*a*) |
| … and the sum carries into the next power of two | 3 fewer |
| The signs differ, and the answer needs no more shifting | 64 + shift(*a*) |
| The signs differ, the exponents are equal, and the answer is shifted left by *n* | 62 + shift(*n*) |
| The signs differ, and both shifts are needed, one by 1 and the other by *s* | 66 + shift(*s*) |
| Either number is zero | 31 |
| The answer is exactly zero | 46 |

For operands in memory, see [speed](../floating-point/speed.md#operands-in-memory).

## Uses and pitfalls

- **Adding is slower than multiplying,** more often than not. `MULF` takes 53 clocks whatever the numbers are.
- **To double a number, add it to itself:** `ADDF F0, F0` takes 53 clocks, because the sum always carries.
- **To add many numbers, start with the smallest.** Each rounding then loses less.
- **The sum of a number and its negative is +0** {src}`ISR 5-13`, except when rounding towards negative infinity.

## See also

{insn}`SUBf`, {insn}`MULf`, {insn}`DOTf`, [Floating point](../floating-point/index.md)
