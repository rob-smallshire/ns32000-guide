# Exceptions

The FPU checks every operation for seven conditions {src}`ISR 3-14, 3-15`. Four always trap, two trap only if you ask, and one means that the instruction doesn't exist.

| Exception | Cause | Result if it doesn't trap |
|---|---|---|
| Underflow | The answer isn't zero, but is too small | +0 |
| Overflow | The answer is too large, for the floating-point or integer destination | Always traps |
| Division by zero | Any number but zero, divided by zero | Always traps |
| Invalid operation | 0 ÷ 0, or a [reserved operand](numbers.md#reserved-operands) | Always traps |
| Inexact | The answer had to be rounded | The rounded answer |
| Illegal instruction | Two patterns of bits that are undefined, but reach the FPU | Always traps |

If two happen at once, TT has the more serious. An overflow is always inexact too, but IF isn't set for it.

## What a trap does

It goes to vector 3, {trap}`FPU`. At that point {src}`ISR 3-14`:

- The FSR's status fields have been updated.
- **Nothing else has changed.** The destination still has its old value, and the PSR its old flags.
- The return address is that of the instruction itself.

So the handler can work out what to do, store a result itself and step over the instruction. Or it can put things right and run it again. To step over it, the handler must work out its length,
which means decoding its [addressing modes](../encoding/index.md).

A missing FPU causes {trap}`UND` instead, whose vector is 10.

## Checking without traps

To find out whether something underflowed or was rounded, clear the flags, do the work, and look at them:

```
        SFSR    R0
        ANDW    H'FFAF, R0      ; clear IF and UF
        LFSR    R0
        MULF    F1, F0
        ADDF    F2, F0
        SFSR    R0
        TBITB   4, R0           ; UF
        BFS     underflowed
```

Overflow and division by zero can't be turned off before the NS32580. Test the numbers first, or leave it to the trap handler.

## Faults in the NS32081

National's list of errors for Rev. D describes these {src}`UI85 pdf 8`. We have confirmed them on one {evidence}`measured`:

| Instruction | Fault | What to do |
|---|---|---|
| {insn}`MOVLF` of zero | Reports an underflow, and traps if UEN is set. The result is right | Leave UEN clear |
| {insn}`ROUNDfi`, {insn}`TRUNCfi`, {insn}`FLOORfi` | May report that an exact result was inexact, and trap if IEN is set. The integer is right | Leave IEN clear, and don't rely on IF |

We found three more that aren't on the list {evidence}`measured` {src}`PROBE`:

| Instruction | Fault | What to do |
|---|---|---|
| {insn}`MOVLF` of infinity or a NaN | Traps as an overflow, and not as an invalid operation | Look at the source in the trap handler |
| {insn}`MOVLF` of a denormalised number | Gives zero and reports an underflow. It traps only if UEN is set | Test UF |
| {insn}`TRUNCfi` of −0.75 or −2.75, {insn}`ROUNDfi` and {insn}`FLOORfi` of −1.75 | [Doesn't report](../instructions/truncfi.md#inexact-not-reported) that the result is inexact. The integer is right | Convert back and compare |

A program that moves a lot of numbers about may have UF or IF set for these reasons alone.

## See also

[Registers and status](registers.md), [Traps and interrupts](../architecture/traps.md), {insn}`SFSR`, {insn}`DIVf`
