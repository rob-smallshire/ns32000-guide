# MAC*f*: Multiply and accumulate

```{instruction} MACf
```

## Description

`MACf` multiplies two numbers, and adds the product to F1, or to L1 for `MACL`. It exists only on the NS32580, the floating-point controller for the NS32532, which added it
{src}`32580DS pdf 31`.

It does the same as {insn}`DOTf`, but to a different register.

## Examples

```{example} MACL 0(R1), L2
Add to L1 the product of L2 and a double in memory.
```

## Timing

National gives 15 or 16 clocks for `MACF` and 15 or 17 for `MACL`, depending on how the arithmetic chip is clocked. As the FPU can overlap them, one can start every 6 or 8
{src}`32580DS pdf 31`.

## Uses and pitfalls

- **Code for an NS32381 uses `DOTf`,** and won't run on an NS32580, nor the other way about.

## See also

{insn}`DOTf`, {insn}`SQRTf`, {insn}`MULf`, [Differences between FPUs](../floating-point/fpus.md)
