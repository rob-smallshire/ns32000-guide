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
7 system-movsub | MOVSUB 0(R3), 4(R3) | Byte | 59
7 system-movsuw | MOVSUW 0(R3), 4(R3) | Word, even addresses | 59
7 system-movsud | MOVSUD 0(R3), 4(R3) | Double word, even addresses | 67
```

We timed it without an MMU. National's 59 is for memory to an instruction of one word. It takes 49 clocks more than {insn}`MOVi` does.

### Cost model

Use the [shared model](../timing/cost-model.md), with this for the operation {evidence}`modelled`:

```{model-clocks}
MOVSUi | Any length
```

## What we learnt by measuring

**On an NS32016 Rev. K, `MOVSUB` isn't privileged.** National says that it traps {trap}`ILL` in user mode {src}`ISR 5-107`. Ours copied the byte, and went on to the next instruction {evidence}`measured` {src}`PROBE`.
{insn}`MOVUSi` of a double word did trap. We haven't tried the other lengths of either, so we don't know whether the instruction or the length makes the difference. Nor have we tried it with an MMU, where
it would matter.

So don't rely on the trap.

## Uses and pitfalls

- **Both operands are addresses.** A register operand means the memory that it points to, so `MOVSUD R1, R2` is the same as the second example.
- **For anything long,** check the buffer with {insn}`WRVAL`, and then use {insn}`MOVSi` if the supervisor's map includes the user's memory. This instruction moves four bytes at most.
- **Setting AO in the MMU** removes the protection, but still uses the user's map.
- **The embedded processors don't have it.** The NS32CG16 and NS32CG160 have no MMU.

## See also

{insn}`MOVUSi`, {insn}`RDVAL`, {insn}`WRVAL`, {insn}`MOVi`, [Protection](../memory-management/protection.md#checking-a-programs-addresses)
