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
7 system-movusb | MOVUSB 0(R3), 4(R3) | Byte | 59
7 system-movusw | MOVUSW 0(R3), 4(R3) | Word, even addresses | 59
7 system-movusd | MOVUSD 0(R3), 4(R3) | Double word, even addresses | 67
```

We timed it without an MMU. National's 59 is for memory to an instruction of one word. It takes 49 clocks more than {insn}`MOVi` does.

### Cost model

Use the [shared model](../timing/cost-model.md), with this for the operation {evidence}`modelled`:

```{model-clocks}
MOVSUi | Any length
```

## What we learnt by measuring

**On an NS32016 Rev. K, `MOVUSB` doesn't trap in user mode.** It copies the byte. `MOVUSW` and `MOVUSD` trap {trap}`ILL`, as National says {evidence}`measured` {src}`PROBE`. {insn}`MOVSUi` is [the same](movsui.md#what-we-learnt-by-measuring).

## Uses and pitfalls

- **Both operands are addresses.** A register operand means the memory that it points to, so `MOVUSD R1, R2` is the same as the second example.
- **For anything long,** check the buffer with {insn}`RDVAL`, and then use {insn}`MOVSi` if the supervisor's map includes the user's memory. This instruction moves four bytes at most.
- **Setting AO in the MMU** removes the protection, but still uses the user's map.
- **The embedded processors don't have it.** The NS32CG16 and NS32CG160 have no MMU.

## See also

{insn}`MOVSUi`, {insn}`RDVAL`, {insn}`WRVAL`, {insn}`MOVi`, [Protection](../memory-management/protection.md#checking-a-programs-addresses)
