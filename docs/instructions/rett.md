# RETT: Return from trap

```{instruction} RETT
```

## Description

`RETT` returns from a trap handler, or from an interrupt that wasn't vectored {src}`ISR 5-132`. It does this:

1. Pops the return address.
2. Pops MOD.
3. Pops the PSR. This may change the mode, and which stack is in use.
4. Reloads SB from the module's descriptor.
5. Adds *constant* to the stack pointer **that is now in use**.

The last step lets an operating system discard arguments that its caller pushed on the user stack.

## Examples

```{example} RETT 0
Return, and discard nothing.
```

```{example} RETT 16
Return, and discard four double words from the caller's stack.
```

To start a program in user mode, an operating system makes a frame as if the program had trapped, and returns to it:

```
        MOVW    H'0B00, TOS     ; the PSR: U, S and I set
        SPRW    MOD, TOS
        ADDR    @H'1000, TOS    ; where the program starts
        RETT    0
```

## Timing

```{timings}
- | RETT 0 | To an instruction of one word | 65
```

We have timed it only together with the trap that it returns from. The pair takes about 150 clocks {evidence}`measured`, which is about 9 more than National's figures come to. See [how long a trap takes](../architecture/traps.md#how-long-a-trap-takes).

## Uses and pitfalls

- **After `SVC`, move the return address on first.** It points to the `SVC` itself: see {insn}`SVC`.
- **After a vectored interrupt, use `RETI`,** which also tells the interrupt controller.
- **On the NS32016 Rev. N, put `RETT` at an even address,** and keep the constant below 64, so that it is fetched in one go. Otherwise that revision sometimes
  reads MOD wrongly, on boards with DMA or wait states {src}`UI85 pdf 4`.
- **SP must be where the handler found it.**
- **In direct-exception mode** on the NS32532, MOD is popped but ignored, and SB isn't reloaded {src}`ISM21 5-135`.

## See also

{insn}`RETI`, {insn}`SVC`, {insn}`RET`, {insn}`RXP`, [Traps and interrupts](../architecture/traps.md)
