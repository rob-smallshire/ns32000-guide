# MOVSU*i*: Move from supervisor to user space

```{instruction} MOVSUi
```

## Description

`MOVSUi` copies a value from supervisor space to user space {src}`ISR 5-107`. The destination is in the user's map, and gets the user's permissions. The source is in the supervisor's.

If a user program couldn't have made that access itself, the instruction aborts. So an operating system can use an address that a program gave it, without checking it first.

Without an MMU it is an ordinary copy from memory to memory.

## Examples

```{example} MOVSUB 5(SP), 9(SB)
Copy a byte.
```

```{example} MOVSUD 0(R1), 0(R2)
Copy a double word. Both registers hold addresses.
```

## Timing

```{timings}
- | MOVSUB 5(SP), 9(SB) | Memory, to an instruction of one word | 59
```

We haven't timed it. It doesn't need an MMU, so we could.

## Uses and pitfalls

- **Both operands are addresses.** A register operand means the memory that it points to, so `MOVSUD R1, R2` is the same as the second example.
- **For anything long,** check the buffer with {insn}`WRVAL`, and then use {insn}`MOVSi` if the supervisor's map includes the user's memory. This instruction moves four bytes at most.
- **Setting AO in the MMU** removes the protection, but still uses the user's map.
- **The embedded processors don't have it.** The NS32CG16 and NS32CG160 have no MMU.

## See also

{insn}`MOVUSi`, {insn}`RDVAL`, {insn}`WRVAL`, {insn}`MOVi`, [Protection](../memory-management/protection.md#checking-a-programs-addresses)
