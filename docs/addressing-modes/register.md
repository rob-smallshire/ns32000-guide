# Register

The operand is in a register. This is the quickest mode and the shortest: it needs no extra bytes, and
reading or writing the operand takes no time of its own.

| Syntax | Encoding | Extra bytes |
|---|---|---|
| `R0` to `R7`, or `F0` to `F7` | `00000` to `00111` | None |

The instruction decides whether the number means a general register or a floating-point one. `ADDD R1, R0` and
`ADDF F1, F0` use the same five bits for each operand.

## Shorter operands

A byte or word uses the low end of the register. The rest is neither used nor changed
{src}`ISR 4-18`:

```{example} MOVB R0, R1
:values: |
:  R0 | H'11223344 | H'11223344
:  R1 | H'AAAAAAAA | H'AAAAAA44
Only the low byte is copied.
```

To set the whole register from a shorter operand, use `MOVXiD` or `MOVZiD`.

## Longer operands

Some operands need two registers. Name the even one of the pair:

| Operand | Low half | High half |
|---|---|---|
| Double-precision number, such as `F2` in `ADDL F2, F0` | Even register, F2 | Odd register, F3 |
| Result of `MEIi`, and the dividend and result of `DEIi` | Even register | Odd register |

National doesn't define what happens if you name the odd one {src}`ISR 4-17, 4-18`.

## When the register holds an address

`ADDR`, `JUMP`, `JSR` and a few others work with an operand's *address*. Registers have no address, so for
these instructions `R3` means the memory that R3 points to {src}`ISR 4-17`. `JUMP R3` goes to the address in R3.
See [access classes](access-classes.md).

## Cost

Nothing for the address, and nothing for the transfer. A run of `MOVD R1, R0` is held up only by fetching
{src}`PROBE`.

```{timings}
2 movd-rr | MOVD R1, R0 | Registers
3 m-rel0 | MOVD 0(R3), R0 | The same from memory, even address
```

## See also

[Register relative](register-relative.md), [access classes](access-classes.md)
