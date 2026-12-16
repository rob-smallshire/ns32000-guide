# LMR: Load memory management register

```{instruction} LMR
```

## Description

`LMR` copies a double word to one of the [MMU's registers](../memory-management/registers.md) {src}`ISR 5-84`. Like {insn}`LPRi`, it names the register first, though that is the
destination.

Some registers do more than hold a value:

- Loading `PTB0` or `PTB1` makes the MMU forget every translation of that map.
- Loading `EIA`, or `IVAR0` or `IVAR1`, makes it forget one page.
- Loading `MSR` with bit 1 set clears the error status of an NS32082.

## Examples

```{example} LMR PTB0, R0
Change the supervisor's map to the one whose level 1 table is at the address in R0.
```

```{example} LMR EIA, R1
Forget the translation of the address in R1, after changing its page table entry.
```

## Timing

```{timings}
- | LMR PTB0, R0 | Register, to an instruction of one word | 42
```

The processor throws away the instructions that it has fetched, as they may have come from the wrong place. We have no MMU to time it with.

## Uses and pitfalls

- **Turn translation off before loading `PTB0`,** if supervisor mode is using it. Otherwise the MMU may fetch something from the old map while it is forgetting {src}`DB86 pdf 503`.
- **The code after it must be in both maps,** at the same address.
- **Forget the page after changing a valid entry.** If the entry was invalid, there is nothing to forget.

## See also

{insn}`SMR`, {insn}`LPRi`, {insn}`SETCFG`, [MMU registers](../memory-management/registers.md), [Address translation](../memory-management/translation.md)
