# WRVAL: Validate address for writing

```{instruction} WRVAL
```

## Description

`WRVAL` finds out whether a user program may use an address for writing. It sets {flag}`F` if not {src}`ISR 5-169`.

The operand is an address in the user's map, though only supervisor mode can run the instruction. The byte there isn't written. Only its
[protection level](../memory-management/protection.md) is tested.

If the operand uses memory relative or external mode, the addresses that it reads on the way are the supervisor's.

## Examples

```{example} WRVAL 512(R0)
Set F if user mode may not use the byte at R0 + 512 for writing.
```

## Timing

```{timings}
- | WRVAL 0(R0) | Register relative | 29
```

We have no MMU to time it with.

## Uses and pitfalls

- **Test every page of a buffer.** Testing the first and last bytes is enough for up to 512 bytes, or 4,096 on later MMUs.
- **It may abort,** if the level 1 entry isn't valid but allows the access. An invalid level 2 entry doesn't matter, as its protection level counts anyway {src}`ISR 5-169`.
- **It marks the page as used,** by setting R in its table entries, and as modified, by setting M {src}`DB86 pdf 497`.

## See also

{insn}`RDVAL`, {insn}`MOVSUi`, {insn}`MOVUSi`, [Protection](../memory-management/protection.md#checking-a-programs-addresses)
