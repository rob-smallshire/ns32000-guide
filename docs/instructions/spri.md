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
7 system-spr-fp | SPRD FP, R0 | To a register
7 system-spr-intbase | SPRD INTBASE, R0 | INTBASE or PSR
7 system-spr-upsr | SPRB UPSR, R0 | UPSR
7 system-spr-fp-m | SPRD FP, 4(R3) | To memory, even address
```

SP, SB and MOD take as long as FP.

### Cost model

Use the [shared model](../timing/cost-model.md), with these clocks for the operation {evidence}`modelled`:

```{model-clocks}
SPRi | To a register
SPRi.memory | To memory
SPRi.INTBASE | INTBASE or PSR, as well
SPRi.UPSR | UPSR, as well
```

## Uses and pitfalls

- **`ADDR 0(FP), R0` also copies FP,** or SP or SB, and takes 8 clocks to `SPRD`'s 26 {evidence}`measured`.
- **To see whether you are in user mode,** you can't just read the PSR: that traps if you are.
- **CFG can't be read on the NS32016.** `SPRD CFG` doesn't trap on a Rev. K, but gave 8 when we tried it {evidence}`measured`, though only F, worth 2, should have been set. On the NS32532 and NS32GX32 it works.
- **Other register numbers give the general registers.** See [what the manuals leave open](../emulation/open-behaviour.md#register-numbers).

## See also

{insn}`LPRi`, {insn}`ADDR`, [Processor Status Register](../architecture/processor-status-register.md)
