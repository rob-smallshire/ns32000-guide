# Registers

A program can use eight general registers for anything. The other registers each have one job.

## General registers

R0 to R7 hold 32 bits each. Any of them can hold data, an address, or the index of an array, and none is special
{src}`ISR 2-2`. Two sets of instructions break that rule:

- The string instructions always use R0 to R4: see {insn}`MOVSi`.
- `MEIi` and `DEIi` join an even register and the one after it.

A byte or word operation uses the low 8 or 16 bits of a register, and **leaves the rest alone**. That differs from processors
that clear or extend the rest, and it catches people out: see {insn}`MOVi`.

## Dedicated registers

| Register | Bits | Job | Changed by |
|---|---|---|---|
| PC | 32 | The address of the instruction being executed | Branches and calls |
| SP | 32 | The top of the [stack](#two-stacks). One of two registers, SP0 or SP1 | Pushes, pops, {insn}`ADJSPi` |
| FP | 32 | The current procedure's [frame](../guide/procedures.md#the-frame) | {insn}`ENTER`, {insn}`EXIT` |
| SB | 32 | The current [module's](modules.md) static variables | {insn}`CXP`, {insn}`RXP`, traps |
| MOD | 16 | The current module's descriptor | The same |
| INTBASE | 32 | The [dispatch table](traps.md#the-dispatch-table) for traps and interrupts | {insn}`LPRi` |
| PSR | 16 | [Flags and modes](processor-status-register.md) | Comparisons, arithmetic and many others |
| CFG | 4 | Which coprocessors are fitted | {insn}`SETCFG` |

{insn}`LPRi` and {insn}`SPRi` load and store most of these, all but PC and CFG. FP, SP, SB and PC are also the base registers of the
[memory space](../addressing-modes/memory-space.md) modes.

**On the NS32016, NS32008 and NS32032 the address registers have only 24 bits.** The upper 8 always read as zero {src}`ISR 2-2`. The NS32332 and NS32532 have all
32.

**PC is that of the current instruction,** not the next. So a branch's distance is measured from the branch's own first byte, and so is a
program memory operand's, wherever it is in the instruction.

## Two stacks

There are two stack pointers, and the PSR's {flag}`S` flag chooses between them. A program only ever names `SP`.

| | Selected when | Meant for |
|---|---|---|
| **SP0**, the interrupt stack | S = 0 | Traps and interrupts, and the operating system |
| **SP1**, the user stack | S = 1 | Programs |

A trap or interrupt always clears S, so the processor saves its state on the interrupt stack. A program that has ruined its own stack pointer therefore can't
stop the operating system from working.

Stacks grow downwards. A push lowers SP by the operand's length and then writes. A pop reads and then raises it. SP points at the last thing
pushed {src}`ISR 2-20`.

**Nothing below SP is safe.** An interrupt can overwrite it at any moment. Don't read something after popping it, or use the space before claiming it
{src}`ISR 2-20`.

## Configuration

CFG tells the processor what is attached to it. An operating system sets it once, after reset {src}`ISR 2-10`:

| Bit | Name | When set |
|---|---|---|
| 0 | I | Interrupts are [vectored](traps.md#interrupts), by an NS32202 |
| 1 | F | Floating-point instructions work. An NS32081 is fitted |
| 2 | M | `LMR`, `SMR`, `RDVAL` and `WRVAL` work. An NS32082 is fitted |
| 3 | C | Custom instructions work. Some other coprocessor is fitted |

While F, M or C is 0, the instructions it governs cause {trap}`UND`. Software can catch that and do the work itself.

Later processors use more bits, for their caches and other features. The embedded ones reuse C and M to choose the clock speed. See
{insn}`SETCFG`.

## Coprocessor registers

Floating-point registers F0 to F7 and the FSR are in the [floating-point unit](../floating-point/index.md). Registers for paging and debugging are in the
[memory management unit](../memory-management/index.md).

## After a reset

PC, the PSR and the FSR are zero {src}`ISR 6-1`. So the processor starts at address 0, in supervisor mode, on the interrupt stack, with interrupts off. Nothing else has
a defined value, not even SP.

## See also

[Processor Status Register](processor-status-register.md), [addressing modes](../addressing-modes/index.md), {insn}`LPRi`, {insn}`SPRi`
