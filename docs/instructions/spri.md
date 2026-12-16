# SPR*i*: Store processor register

```{instruction} SPRi
```

## Description

`SPRi` copies one of the processor's [dedicated registers](../architecture/registers.md#dedicated-registers) to a register or memory. If the
destination is longer than the register, zeros fill the rest {src}`ISR 5-153`.

The registers are those of {insn}`LPRi`, and the same ones are privileged: even reading `PSR` or `INTBASE` needs supervisor mode.

## Examples

```{example} SPRD FP, R0
:values: |
:  FP | H'00000021 | H'00000021
:  R0 | H'AAAAAAAA | H'00000021
```

```{example} SPRW MOD, 4(SB)
Save the current module's descriptor address.
```

```{example} SPRD SP, TOS
Push the stack pointer.
```

To keep the flags across some other work:

```
        SPRB    UPSR, TOS
        ADDD    R1, R0
        LPRB    UPSR, TOS
```

## Timing

```{timings}
- | SPRD FP, R0 | To a register
- | SPRD SB, 4(FP) | To memory
```

National gives a range, without saying what decides it. We haven't timed it.

## Uses and pitfalls

- **`ADDR 0(FP), R0` also copies FP,** or SP or SB, and National's figure for it is much less than for `SPRD`.
- **To see whether you are in user mode,** you can't just read the PSR: that traps if you are.
- **CFG can't be read on the NS32016.** On the NS32532 and NS32GX32, use `SPRD CFG`.

## See also

{insn}`LPRi`, {insn}`ADDR`, [Processor Status Register](../architecture/processor-status-register.md)
