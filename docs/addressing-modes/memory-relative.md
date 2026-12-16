# Memory relative

The operand is in memory, and so is the pointer to it. The processor fetches the pointer, adds a second
displacement, and uses the result as the address.

| Syntax | Encoding | Extra bytes |
|---|---|---|
| `disp2(disp1(FP))` | `10000` | Two displacements, *disp1* then *disp2* |
| `disp2(disp1(SP))` | `10001` | |
| `disp2(disp1(SB))` | `10010` | |

Read it from the inside out. In `4(-8(FP))`, the pointer is at FP - 8:

```{address-sum}
FP | H'0000FF00
disp1 | - 8
address | H'0000FEF8
operand | pointer
```

Then 4 is added to the pointer that was found there:

```{address-sum}
pointer | H'00012000
disp2 | 4
address | H'00012004
operand | operand
```

It is made for pointers kept in local variables, parameters or static variables. One instruction follows
the pointer, and no register is disturbed. The pointer can only be reached from FP, SP or SB, not from a general
register.

```{example} MOVD 4(-8(FP)), R0
The inner displacement, -8, is stored first.
```

As with [stack memory](memory-space.md#stack-memory), SP is the value at the start of the instruction
{src}`ISR 4-20`.

## Cost

Fetching the pointer costs about 12 clocks more than [register relative](register-relative.md#cost):

```{timings}
3 m-mfp0 | MOVD 0(0(FP)), R0 | Pointer and operand at even addresses
3 m-mfp1 | MOVD 1(0(FP)), R0 | Operand at an odd address
3 m-rel0 | MOVD 0(R3), R0 | Register relative, for comparison
```

**To use a pointer more than once, load it into a register.** `MOVD -8(FP), R3` takes about 16 clocks, and each use
of `4(R3)` then saves about 12. It pays from the second use.

## See also

[Memory space](memory-space.md), [external](external.md), [register relative](register-relative.md)
