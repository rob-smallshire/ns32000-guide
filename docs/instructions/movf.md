# MOV*f*: Move floating

```{instruction} MOVf
```

## Description

`MOVF` copies 32 bits and `MOVL` copies 64, to or from floating-point registers or memory {src}`ISR 5-95`.

It looks at nothing on the way. It can carry infinities and other [reserved operands](../floating-point/numbers.md#reserved-operands) without a trap.

## Examples

```{example} MOVF F0, 8(SB)
Store a single-precision number.
```

```{example} MOVL 8(FP), F2
Load a double into F2 and F3.
```

```{example} MOVF 1.0, F0
:values: |
:  F0 | H'AAAAAAAA | H'3F800000 (1.0)
Load a constant.
```

## Timing

```{timings}
2 movf | MOVF F1, F0 | Between registers | 27
3 ml-movl-r | MOVL F4, F0 | Double precision | 27
3 mf-movf-ld-a | MOVF 4(R3), F0 | Load, even address | 39
3 mf-movf-st-a | MOVF F1, 4(R3) | Store, even address | 38
3 ml-movl-ld-a | MOVL 8(R3), F0 | Load a double, even address | 50
3 ml-movl-st-a | MOVL F4, 8(R3) | Store a double, even address | 49
```

### Cost model

Between registers it takes 26 clocks, for either length {evidence}`modelled`. For operands in memory, see
[speed](../floating-point/speed.md#operands-in-memory).

## Uses and pitfalls

- **From memory to memory, use {insn}`MOVi`.** `MOVD 0(R1), 0(R2)` copies a single in 27 clocks, without troubling the FPU. `MOVF` would take about twice that.
- **`MOVF F0, R0` isn't possible.** In a floating-point operand, `R0` isn't allowed: registers are always F0 to F7. To get a number's bits into a general register, go
  through memory:

```
        MOVF    F0, TOS
        MOVD    TOS, R0
```

- **It can't convert.** Use {insn}`MOVFL`, {insn}`MOVLF` or {insn}`MOVif`.

## See also

{insn}`MOVFL`, {insn}`MOVLF`, {insn}`MOVif`, {insn}`MOVi`, [Registers and status](../floating-point/registers.md)
