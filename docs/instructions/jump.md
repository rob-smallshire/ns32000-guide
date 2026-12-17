# JUMP: Jump

```{instruction} JUMP
```

## Description

`JUMP` goes to the address of its operand, in any addressing mode that has one {src}`ISR 5-82`. `BR` can reach only a fixed distance from itself.
`JUMP` can go wherever a register or pointer says.

The operand's *address* is the target, not what is stored there. So the target is:

| Written | Goes to |
|---|---|
| `JUMP @H'2000` | address H'2000 |
| `JUMP R3` | the address in R3 |
| `JUMP 0(R3)` | the same |
| `JUMP 0(-8(FP))` | the address stored at FP - 8 |

## Examples

```{example} JUMP 0(-8(FP))
Go to the address held in a local variable.
```

```{example} JUMP R3
Go to the address in R3. This is one byte shorter than `JUMP 0(R3)`.
```

## Timing

```{timings}
3 jump | JUMP *+3 | Program memory | 17 or 20
7 calls-jump-register | JUMP R6 | Register | –
7 calls-jump-relative | JUMP 0(R6) | Register relative | –
7 calls-jump-absolute | JUMP @n | Absolute | –
```

National's figure depends on the target: 17 if the first part of the instruction there is one word at an even address, and 20 if it crosses
into another. Our first test alternated between the two.

### Cost model

Use 8 clocks for the operation in the [shared model](../timing/cost-model.md), and add the
[refill](../timing/cost-model.md#branches) {evidence}`modelled`.

## Uses and pitfalls

- **To a fixed place, use `BR`.** It is quicker by about 6 clocks.
- **`JUMP 4(R3)` doesn't read memory.** It goes to R3 + 4. To go to an address stored at R3 + 4, load it first, or keep the pointer where
  [memory relative](../addressing-modes/memory-relative.md) mode can reach it.
- **It stays in the same [module](../architecture/modules.md).** MOD and SB don't change.

## See also

{insn}`BR`, {insn}`JSR`, {insn}`CASEi`, {insn}`ADDR`
