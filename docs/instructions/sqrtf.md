# SQRT*f*: Square root

```{instruction} SQRTf
```

## Description

`SQRTf` finds the square root of a number. It exists only on the NS32580, the floating-point controller for the NS32532 {src}`32580DS pdf 31`.

A negative number is an invalid operation, which traps unless the FSR says otherwise {src}`32580DS pdf 7`.

## Examples

```{example} SQRTL 8(FP), F0
```

## Timing

National gives 41 or 65 clocks for `SQRTF` and 69 or 123 for `SQRTL`, depending on how the arithmetic chip is clocked {src}`32580DS pdf 31`.

## Uses and pitfalls

- **On every other FPU, write a routine.** There is one in [floating-point programs](../guide/floating-point.md#square-root).

## See also

{insn}`MACf`, {insn}`DIVf`, [Differences between FPUs](../floating-point/fpus.md)
