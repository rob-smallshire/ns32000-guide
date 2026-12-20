# MOVLF: Move long to floating

```{instruction} MOVLF
```

## Description

`MOVLF` converts a double-precision number to single precision, and rounds it if necessary {src}`ISR 5-100`.

A number too large for a single causes an overflow, which traps. One too small underflows: it becomes zero, or traps if the FSR says so.

## Examples

```{example} MOVLF F0, 12(SB)
Round the double in F0 and F1, and store it.
```

```{example} MOVLF F2, F0
:values: |
:  F2 | H'400921FB54442D18 (3.14159265358979…) | H'400921FB54442D18 (3.14159265358979…)
:  F0 | H'AAAAAAAA | H'40490FDB (3.1415927)
```

## Timing

```{timings}
3 movlf | MOVLF F2, F0 | Registers
7 float-movlf-mr | MOVLF 8(R3), F0 | Source in memory
7 float-movlf-rm | MOVLF F4, 16(R3) | Destination in memory
```

### Cost model

Between registers it takes 33 clocks {evidence}`modelled`. For operands in memory, see [speed](../floating-point/speed.md#operands-in-memory).

## What we learnt by measuring

**On an NS32081 Rev. D, converting zero reports an underflow.** The result is right, but UF is set in the FSR, and if UEN is set it traps. National's list of errors says
so {src}`UI85 pdf 8`, and we have confirmed it {evidence}`measured`.

So don't leave underflow traps on when using `MOVLF`.

**Nor does it recognise [reserved operands](../floating-point/numbers.md#reserved-operands).** They should all trap as an invalid operation {src}`ISR 3-13`. Instead {evidence}`measured` {src}`PROBE`:

| Source | What happened |
|---|---|
| Infinity, or not a number, of either sign | Traps, but as an overflow |
| A denormalised number | Becomes zero, with the same sign, and reports an underflow. It traps only if UEN is set |

It seems to look only at whether the exponent is too large or too small for a single {evidence}`inferred`. That would explain the fault with zero too. This one isn't on National's list.

So a trap handler that finds an overflow from `MOVLF` should look at the source before it assumes a large number.

## Uses and pitfalls

- **Do sums in double precision, and round once at the end** with this instruction.

## See also

{insn}`MOVFL`, {insn}`MOVf`, [Exceptions](../floating-point/exceptions.md)
