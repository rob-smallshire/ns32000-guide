# SMR: Store memory management register

```{instruction} SMR
```

## Description

`SMR` copies one of the [MMU's registers](../memory-management/registers.md) to a general register or memory, as a double word {src}`ISR 5-151`.

## Examples

```{example} SMR PTB0, R0
:values: |
:  PTB0 | H'00009000 | H'00009000
:  R0 | H'AAAAAAAA | H'00009000
```

```{example} SMR EIA, TOS
Push the address that caused an abort.
```

## Timing

```{timings}
- | SMR PTB0, R0 | Register | 27
```

We have no MMU to time it with.

## Uses and pitfalls

- **In an abort handler, read `EIA` and `MSR` early.** Another abort would replace them.
- **`IVAR0` and `IVAR1` can't be read.** National doesn't define the result.

## See also

{insn}`LMR`, {insn}`SPRi`, [Aborts](../memory-management/aborts.md)
