# Operations, flags and traps

What every instruction does, the flags it can change and the traps it can cause. An
instruction's own page, once written, says exactly when.

## Reading the tables

- **Operation** uses ← for "becomes". SP is whichever stack pointer is in use.
- **PSR flags** lists the [flags](../architecture/processor-status-register.md) that the instruction can
  change. It leaves the others alone.
- **Traps** lists those that the instruction itself can cause.

| Trap | Cause |
|---|---|
| {anchor}`trap-abt`ABT | The MMU refused a memory access |
| {anchor}`trap-bpt`BPT | `BPT` was executed |
| {anchor}`trap-dvz`DVZ | Integer division by zero |
| {anchor}`trap-flg`FLG | `FLAG` was executed with F set |
| {anchor}`trap-fpu`FPU | The FPU found an exception. National's datasheets call this trap SLAVE |
| {anchor}`trap-ill`ILL | A privileged operation in user mode |
| {anchor}`trap-ovf`OVF | Integer overflow, on later processors only |
| {anchor}`trap-svc`SVC | `SVC` was executed |
| {anchor}`trap-und`UND | An undefined instruction, or one whose coprocessor isn't enabled |

Some traps can happen to almost any instruction, so the tables leave them out: ABT from an ordinary
memory access, the trace trap TRC, and UND on a processor that doesn't have the instruction.

**OVF\*** marks a trap that only the NS32532, NS32GX32 and NS32GX320 have, and only while the PSR's V flag
is set {src}`32532DS pdf 39`. On earlier processors, test F after adding or subtracting. Multiplication and
division give no sign that the result didn't fit.

## Three patterns

**Moves and logic leave the flags alone.** So do multiplication, division and shifts. Only addition,
subtraction, comparison, bit and string instructions, and a few others, change them.

**Adding and subtracting set C and F, but not Z or N.** Compare the result with zero if you need to
test it.

**A floating-point trap changes nothing but the FSR.** The destination and the PSR keep their old
values, so a handler can repair the operands and run the instruction again {src}`ISR 3-14`.

## The tables

```{effects-table}
```

## Where this comes from

The flags and traps are National's {evidence}`documented`. We compared the table with both the 1984 manual
{src}`ISR` and the 2021 retyping of a later edition {src}`ISM21`. Other instructions come from:

| Instructions | Source |
|---|---|
| Graphics | {src}`CG16PRS` |
| Signal processing | {src}`32GX320DS pdf 103, 104` |
| `SQRTf` and `MACf` | {src}`32532DS pdf 23`, which gives only an outline. It doesn't say which FSR fields they change |

National's description isn't always the whole story. For example, `MOVLF` of zero sets the FSR's
underflow flag on the FPU we tested {evidence}`measured`.
