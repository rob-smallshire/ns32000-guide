# CINV: Cache invalidate

```{instruction} CINV
```

## Description

`CINV` makes the processor forget what is in its caches {src}`ISM21 5-40`. The NS32532 introduced it, as the first processor of the family with caches worth the name.

| Option | Meaning |
|---|---|
| `I` | The instruction cache |
| `D` | The data cache |
| `A` | All of it. Otherwise, only the block of 16 bytes that holds the address |

The source is a *physical* address, and its lowest four bits are ignored. With `A`, it is read but makes no difference.

## Examples

```{example} CINV A, I, D, R3
Forget everything.
```

```{example} CINV I, R3
Forget one block of instructions.
```

## Timing

We have no figures for it.

## Uses and pitfalls

- **After writing instructions to memory, invalidate them.** A loader or a debugger must do this, or the processor may run the old ones.
- **After a device has written to memory directly,** invalidate the data cache there, unless the hardware does it.
- **Without `I` or `D` it does nothing.**
- **On the NS32016 there is no cache,** but up to eight bytes of instructions are fetched ahead. Any branch discards those.

## See also

{insn}`LPRi`, {insn}`SETCFG`, [Address translation](../memory-management/translation.md#on-later-mmus)
