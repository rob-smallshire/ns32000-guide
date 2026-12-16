# Protection

Each [page table entry](translation.md#a-page-table-entry) has a *protection level*, PL, which says who may use the page {src}`DB86 pdf 497`:

| PL | Supervisor mode | User mode | Typical use |
|---|---|---|---|
| 0 | Read | Nothing | The operating system's program |
| 1 | Read and write | Nothing | The operating system's data |
| 2 | Read and write | Read | A user's program and constants |
| 3 | Read and write | Read and write | A user's data |

An access that isn't allowed causes an [abort](aborts.md), and doesn't happen.

Both levels of table have a PL, and the more restrictive applies. So one change to a level 1 entry can protect 64 KB at once.

There is no separate permission to execute. A program can run any page that it may read.

An instruction that reads and then writes an operand, such as {insn}`ADDi`, needs permission to write from the start. So it can't fail half way.

## Override

Setting `AO` in the MSR, or in the MCR of later MMUs, lets user mode do whatever supervisor mode may. It suits a system that wants translation without protection.

## Checking a program's addresses

A user program often passes an address to the operating system: "read the file into this buffer". The operating system runs in supervisor mode, which may write almost anywhere. It mustn't trust the
address, or a program could have it overwrite something secret.

There are two ways to do this safely.

**Copy as the user.** {insn}`MOVSUi` and {insn}`MOVUSi` use the user's map and the user's permissions for one side of the copy. If the program couldn't have done it, the copy aborts.

**Ask first.** {insn}`RDVAL` and {insn}`WRVAL` test an address without touching it, and set {flag}`F` if a user program may not use it:

```
        WRVAL   0(R1)           ; the first byte of the buffer
        BFS     refuse
        WRVAL   511(R1)         ; and the last
        BFS     refuse
```

For a longer buffer, test one address in each page.

## See also

{insn}`RDVAL`, {insn}`WRVAL`, {insn}`MOVSUi`, {insn}`MOVUSi`, [Address translation](translation.md), [Aborts](aborts.md)
