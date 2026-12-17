# REM*i*: Remainder, rounding towards zero

```{instruction} REMi
```

## Description

`REMi` divides the destination by the source as `QUOi` does, rounding towards zero, and leaves the remainder in the
destination. Both are signed.

The remainder has the sign of the **dividend**, the destination, or is zero {src}`ISR 5-124`. `MODi` gives one with the sign
of the divisor. [Dividing integers](../guide/integer-division.md) compares them.

**Division by zero traps,** and the destination keeps its old value {src}`ISR 3-6`.

## Examples

```{example} REMB R0, R7
:values: |
:  R0 | H'00000010 | H'00000010
:  R7 | H'BBBBBBE1 | H'BBBBBBF1
-31 ÷ 16 is -1, remainder -15.
```

```{example} REMD R1, R0
:values: |
:  R1 | H'FFFFFFFD | H'FFFFFFFD
:  R0 | H'00000064 | H'00000001
100 ÷ -3 is -33, remainder 1. The sign of the divisor makes no difference to the result.
```

## Timing

```{timings}
3 remb | REMB R1, R0 | Byte, registers
3 remw | REMW R1, R0 | Word, registers
3 remd | REMD R1, R0 | Double word, registers
7 multiply-remd-mr | REMD 0(R3), R0 | Divisor in memory, even address
7 multiply-remd-rm | REMD R1, 4(R3) | Dividend in memory, even address
```

### Cost model

In the [shared model](../timing/cost-model.md), the operation takes 16 clocks for each byte of length, plus 62, or 60 if both
operands are negative {evidence}`modelled`.

Add 1 if the divisor is in memory. If the dividend is in memory, take off 7 instead.

## Uses and pitfalls

- **This is the `%` of C, Java and Fortran's `MOD`.**
- **To test whether one number divides another,** either remainder will do: both are zero at the same time. Compare the
  result with zero using `CMPQi`, because no flags change.
- **Wrapping a subscript?** -1 `REM` 8 is -1, not 7. Use `MODi`, or `ANDD 7, R0`.
- **For unsigned numbers,** use `DEIi`.

## See also

[Dividing integers](../guide/integer-division.md), {insn}`QUOi`, {insn}`MODi`, {insn}`DIVi`, {insn}`DEIi`
