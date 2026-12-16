# Memory management

A *memory management unit* (MMU) sits between the processor and memory. It can make any address appear anywhere, give each program its own memory, and
stop programs from touching what isn't theirs. It is optional on the NS32016, and an operating system such as Unix needs it.

| | Page |
|---|---|
| How addresses are translated, and the page tables | [Address translation](translation.md) |
| Who may read and write what | [Protection](protection.md) |
| What happens when an access is refused, and virtual memory | [Aborts](aborts.md) |
| Registers of the NS32082, NS32382 and NS32532 | [MMU registers](registers.md) |
| Breakpoints in hardware | [Debugging](debugging.md) |

## The instructions

| | |
|---|---|
| The MMU's registers | {insn}`LMR` {insn}`SMR` |
| Testing an address | {insn}`RDVAL` {insn}`WRVAL` |
| Copying to and from user programs | {insn}`MOVSUi` {insn}`MOVUSi` |
| Caches | {insn}`CINV` |

All are privileged.

## The MMUs

| | NS32082 | NS32382 | NS32532 |
|---|---|---|---|
| Where it is | A separate chip | A separate chip | Part of the processor |
| Goes with | NS32016, NS32032 | NS32332 | |
| Virtual addresses | 24 bits | 32 bits | 32 bits |
| Size of a page | 512 bytes | 4,096 bytes | 4,096 bytes |
| Translations remembered | 32 | 32 | 64 |

{src}`DB86` {src}`PRM 2-16` {src}`32532DS pdf 13`

National's first name for the NS32082 was NS16082.

:::{note}
We have no MMU to experiment with. Everything in this section comes from National's documents {evidence}`documented`.
:::

## Without one

Addresses go straight to memory. {insn}`LMR`, {insn}`SMR`, {insn}`RDVAL` and {insn}`WRVAL` cause {trap}`UND`. {insn}`MOVSUi` and {insn}`MOVUSi` still work, and are
ordinary copies.

User mode still exists, and still forbids [privileged instructions](../architecture/traps.md). But a user program can write anywhere in memory.

```{toctree}
:hidden:

translation
protection
aborts
registers
debugging
```
