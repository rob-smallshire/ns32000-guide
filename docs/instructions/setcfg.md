# SETCFG: Set configuration

```{instruction} SETCFG
```

## Description

`SETCFG` tells the processor what is attached to it, by loading the [configuration register](../architecture/registers.md#configuration) {src}`ISR 5-146`. Write the
names of the bits to set, in brackets and in any order. Those left out are cleared.

| Name | When set |
|---|---|
| `I` | Maskable interrupts are vectored |
| `F` | Floating-point instructions go to an FPU |
| `M` | `LMR`, `SMR`, `RDVAL` and `WRVAL` go to an MMU |
| `C` | Custom instructions go to a custom coprocessor |

## Examples

```{example} SETCFG [F]
An NS32016 with an NS32081, and nothing more.
```

```{example} SETCFG [I, M, F]
All National's companion chips.
```

```{example} SETCFG []
Nothing is attached. Every coprocessor instruction will trap.
```

## Timing

```{timings}
- | SETCFG [F] | | 15
```

`SETCFG [F]` took 18 clocks {evidence}`measured` {src}`PROBE`.

## Uses and pitfalls

- **Use it once, after reset.** CFG starts in an undefined state.
- **Don't claim a chip that isn't there.** The processor would wait for an answer that never comes.
- **`M` doesn't turn on address translation.** It only enables the instructions. Translation is turned on in the MMU's own register, {insn}`LMR`
  {src}`ISR 5-146`.
- **Leave `F` clear to emulate an FPU.** Each floating-point instruction then causes {trap}`UND`, and the handler can do the work in software.
- **On later processors, use `LPRD CFG`,** which reaches the bits that this can't: caches, and direct-exception mode.

On the embedded NS32CG16 and its relatives, `C` and `M` choose the clock speed: neither for full speed, `[M]` for a half, `[C]` for a quarter and `[C, M]`
for an eighth {src}`CG16PRS 2-10`. The NS32CG160 adds `DE`, for direct-exception mode.

(does-the-ns32cg160-have-it)=
### Does the NS32CG160 have it?

The sources disagree. National says that its start-up code must use `SETCFG`, and doesn't list CFG among the registers of {insn}`LPRi` {src}`32CG160DS pdf 50, 86`. The builder of a working board says that `SETCFG` isn't supported, and that `LPRD CFG` takes its place {src}`COFFMAN`. We have no NS32CG160 to try. If you have one, try both before you rely on either.

## See also

{insn}`LPRi`, {insn}`LMR`, {insn}`RETI`, [Registers](../architecture/registers.md#configuration), [Implied operands](../encoding/implied-operands.md), [Embedded processors](../chips/embedded-processors.md)
