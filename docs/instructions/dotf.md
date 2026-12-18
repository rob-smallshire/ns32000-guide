# DOT*f*: Dot product step

```{instruction} DOTf
```

## Description

`DOTf` multiplies two numbers, and adds the product to F0, or to L0 for `DOTL` {src}`ISM21 5-61`. Repeating it finds the sum of the products of two lists, called their dot
product.

It needs an NS32381 or later. Neither operand changes.

## Examples

```{example} DOTF F2, F3
:values: |
:  F0 | H'C2250000 (-41.25) | H'42E88000 (116.25)
:  F2 | H'418C0000 (17.5) | H'418C0000 (17.5)
:  F3 | H'41100000 (9.0) | H'41100000 (9.0)
```

The dot product of two lists of R0 doubles, at R1 and R2:

```
        MOVL    0.0, F0
loop:   DOTL    0(R1), 0(R2)
        ADDD    8, R1
        ADDD    8, R2
        ACBD    -1, R0, loop
```

## Timing

On an NS32381, National gives 61 clocks for `DOTF` and 68 for `DOTL`, once the FPU has its operands {src}`32381DS pdf 29`. Separate `MULF` and `ADDF` take 31 and 42. We
haven't timed it, as our hardware has an NS32081.

## Uses and pitfalls

- **The sum is always in register 0.** Keep F0 free.
- **On an NS32081 it traps,** through {trap}`FPU` or {trap}`UND`. Use {insn}`MOVf`, {insn}`MULf` and {insn}`ADDf`.
- **Some chips round it wrongly.** See [NS32381 faults](../chips/errata.md#ns32381).
- **The NS32580 has {insn}`MACf` instead,** which adds to register 1.

## See also

{insn}`MACf`, {insn}`POLYf`, {insn}`MULf`, {insn}`ADDf`, [Differences between FPUs](../floating-point/fpus.md)
