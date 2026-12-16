# MOVUS*i*: Move from user to supervisor space

```{instruction} MOVUSi
```

## Description

`MOVUSi` copies a value from user space to supervisor space {src}`ISR 5-108`. The source is in the user's map, and gets the user's permissions. The destination is in the supervisor's.

If a user program couldn't have made that access itself, the instruction aborts. So an operating system can use an address that a program gave it, without checking it first.

Without an MMU it is an ordinary copy from memory to memory.

## Examples

```{example} MOVUSB 9(SB), 5(SP)
Copy a byte.
```

```{example} MOVUSD 0(R1), 0(R2)
Copy a double word. Both registers hold addresses.
```

## Timing

```{timings}
- | MOVUSB 9(SB), 5(SP) | Memory, to an instruction of one word | 59
```

We haven't timed it. It doesn't need an MMU, so we could.

## Uses and pitfalls

- **Both operands are addresses.** A register operand means the memory that it points to, so `MOVUSD R1, R2` is the same as the second example.
- **For anything long,** check the buffer with {insn}`RDVAL`, and then use {insn}`MOVSi` if the supervisor's map includes the user's memory. This instruction moves four bytes at most.
- **Setting AO in the MMU** removes the protection, but still uses the user's map.
- **The embedded processors don't have it.** The NS32CG16 and NS32CG160 have no MMU.

## See also

{insn}`MOVSUi`, {insn}`RDVAL`, {insn}`WRVAL`, {insn}`MOVi`, [Protection](../memory-management/protection.md#checking-a-programs-addresses)
