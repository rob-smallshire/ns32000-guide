# Traps and interrupts

A *trap* is caused by an instruction: an error, or a request for the operating system. An *interrupt* is a signal from outside. For either, the processor
saves its place and calls a handler.

## What can happen

| Vector | Name | Cause | Return address |
|---|---|---|---|
| 0 | NVI | Interrupt, not vectored | The next instruction |
| 1 | NMI | Non-maskable interrupt | The next instruction |
| 2 | {trap}`ABT` | The MMU refused a memory access | The same instruction |
| 3 | {trap}`FPU` | Floating-point or other coprocessor error | The same |
| 4 | {trap}`ILL` | Privileged operation in user mode | The same |
| 5 | {trap}`SVC` | `SVC` instruction | The same |
| 6 | {trap}`DVZ` | Integer division by zero | The same |
| 7 | {trap}`FLG` | `FLAG` instruction, with F set | The same |
| 8 | {trap}`BPT` | `BPT` instruction | The same |
| 9 | TRC | An instruction finished while tracing | The next instruction |
| 10 | {trap}`UND` | Undefined instruction, or missing coprocessor | The same |
| 11 to 15 | | Reserved, then used by later processors | |
| 16 to 255 | | Vectored interrupts | The next instruction |

{src}`ISR 6-2, 6-14`

**The return address is that of the instruction that trapped,** except for TRC. That is right for an aborted memory access: the handler brings in the page
and returns, and the instruction runs again. For `SVC` the handler must add 1 to the saved address, or the call will repeat for ever.

An interrupted string instruction also returns to itself. Its registers record how far it had got, so it carries on from there
{src}`ISR 6-11`.

The NS32532 adds restartable and non-restartable bus errors, {trap}`OVF` for integer overflow, and DBG for its debugging registers {src}`32532DS pdf 39`.

## What the processor does

For a trap {src}`ISR 6-14`:

1. If the instruction had moved SP, puts it back.
2. Copies the PSR, then clears {flag}`S`, {flag}`U`, {flag}`P` and {flag}`T`. It is now in supervisor mode, on the interrupt stack.
3. Pushes the copy of the PSR, MOD, and the return address.
4. Reads a descriptor from the dispatch table, and calls that procedure as {insn}`CXP` would. MOD, SB and PC all change.

An interrupt also clears {flag}`I`, so that another can't follow until the handler allows it. So does ABT. **Other traps leave interrupts enabled.**

This is the interrupt stack when the handler starts:

```{memory-picture} The saved state is 8 bytes. The handler's SP is at the bottom
6(SP) | PSR, a word | operand1
4(SP) | MOD, a word | operand0
0(SP) | return address, a double word | operand3
```

{insn}`RETT` undoes it, and also reloads SB through the restored MOD. {insn}`RETI` does the same after a vectored interrupt.

## The dispatch table

INTBASE holds the address of a table of procedure descriptors, one double word for each vector. Entry *n* is at INTBASE + 4 × *n*. Each gives a
[module](modules.md) and an offset within it, so a handler has its own static variables.

```{bit-fields} An entry in the dispatch table
offset from the module's program base | 16 | operand1
address of the module descriptor | 16 | operand0
```

Below the table, at negative offsets, may lie a *cascade table*, for systems with more than one NS32202.

## Interrupts

There are two inputs. NMI can't be turned off, even during the handler of an earlier one. We sent three close together, and each interrupted the one before {evidence}`measured` {src}`PROBE`. INT is ignored while {flag}`I` is 0.

The CFG register's I bit says how INT is handled {src}`ISR 6-5`:

- **Not vectored** (0): every interrupt uses vector 0, and the handler has to ask each device. Return with {insn}`RETT`.
- **Vectored** (1): the processor reads a byte from address H'FFFE00, where an NS32202 interrupt controller puts the vector. Return with {insn}`RETI`, which
  tells the controller that the interrupt has been dealt with.

With one NS32202 there are 16 sources. Each of its inputs can come from another NS32202 instead. It then supplies a negative number, from -16 to -1, and the
processor finds the second controller's address in the cascade table and reads the real vector from there {src}`ISR 6-7`.

## Tracing

While {flag}`T` is set, a trap follows every instruction, so a debugger can show a program's progress. At the start of each
instruction T is copied to {flag}`P`, and at the end the trap happens if P is set. Splitting it in two ensures just one trace trap for each instruction,
even if an interrupt or another trap comes between {src}`ISR 6-10`.

## If several happen at once

Traps other than TRC come first, then NMI, then INT, then TRC {src}`ISR 6-11`.

## User mode

The {flag}`U` flag makes the difference. In user mode these cause {trap}`ILL` {src}`ISR 2-26`:

| | |
|---|---|
| Configuration and return | `SETCFG`, `RETT`, `RETI` |
| Reading or changing the PSR's high byte or INTBASE | `LPRi`, `SPRi`, `BICPSRW`, `BISPSRW` |
| Memory management | `LMR`, `SMR`, `RDVAL`, `WRVAL`, `MOVSUi`, `MOVUSi` |

On an NS32016 Rev. K, `MOVSUB` and `MOVUSB` [don't trap](../instructions/movsui.md#what-we-learnt-by-measuring) {evidence}`measured`.

Devices aren't protected by this, as they look like memory. Only an MMU can keep a user program away from them.

A program leaves user mode only by a trap or an interrupt. The operating system enters it by making a stack frame with U set in the saved PSR, and executing
`RETT`.

## How long a trap takes

A trap and its return cost about 150 clocks, or 25 microseconds at 6 MHz. These are measured from the instruction to the one after it, on our [test board](../timing/index.md), with no wait states:

| Cause | With this handler | Without its 28 clocks |
|---|---|---|
| {insn}`SVC`, {insn}`BPT` | 175 | 147 |
| {insn}`FLAG` | 179 | 151 |
| Undefined instruction | 174 | 146 |
| Division by zero, `DEID` | 189 | 161 |
| Division by zero, `QUOD` | 196 | 168 |

{evidence}`measured`

The handler is the shortest one useful: `ADDQD 1, 0(SP)`, which takes 28, and `RETT 0`. National's figures for `SVC` and {insn}`RETT` come to 138 {src}`ISR B-9, B-10`. A trap that is not taken costs little: `FLAG` takes 6.

Timed apart, `SVC` takes about 86 clocks to reach its handler, and `RETT 0` about 61 {evidence}`measured`.

**[Tracing](#tracing)** adds about 137 clocks to each instruction, with a handler of `RETT 0` alone {evidence}`measured`.

So a system call costs more than a {insn}`CXP` and its return, at 98, but not twice as much.

## How long an interrupt takes

These include a handler of four short instructions, which reads the byte that asked for the interrupt, and then the return {evidence}`measured` {src}`PROBE`:

| Interrupt | Return | Clocks |
|---|---|---|
| NMI | {insn}`RETT` | 190 |
| INT, not vectored | {insn}`RETT` | 194 |
| INT, not vectored | {insn}`RETI` | 207 |

That is how much longer a loop of short instructions took for each interrupt. It was 10 to 16 clocks more for a loop of long instructions, or one that reads memory.

## Writing a handler

This one counts calls to `SVC` in its module's first static variable:

```
handler:
        ADDQD   1, 0(SP)        ; step past the one-byte SVC
        ADDQD   1, 0(SB)
        RETT    0
```

- **Save every register that you change.** The processor saves only PC, MOD and the PSR.
- **To change the caller's flags,** change the saved PSR at `6(SP)`.
- **To reach the caller's stack** from the handler, set {flag}`S` with `BISPSRW H'200`. `SP` then means SP1.

## See also

{insn}`SVC`, {insn}`BPT`, {insn}`FLAG`, {insn}`RETT`, {insn}`RETI`, {insn}`WAIT`, {insn}`SETCFG`, [Processor Status Register](processor-status-register.md), [Support chips](../chips/support-chips.md)
