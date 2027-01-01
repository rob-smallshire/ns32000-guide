# CHECK*i*: Check bounds

```{instruction} CHECKi
```

## Description

`CHECKi` does two jobs. It tests whether a signed number lies between two bounds, and subtracts the lower one, giving a number that starts from zero
{src}`ISR 5-38`.

The bounds are a pair in memory, each of the operation's length: **the upper bound first**, then the lower.

```{memory-picture} The bounds operand of CHECKD
bounds + 4 | lower bound | operand0
bounds | upper bound | operand1
```

If the number is inside, {flag}`F` is cleared, and all 32 bits of *dest* are set to the number less the lower bound. If it is outside, F is set,
and *dest* is undefined.

On an NS32016 Rev. K, `CHECKB` and `CHECKW` don't always clear the upper bits of *dest*: see [below](#what-we-learnt-by-measuring).

## Examples

```{example} CHECKB R0, 4(SB), R2
Check the low byte of R2 against the byte at SB + 4 (upper) and the byte at SB + 5 (lower). With bounds of 10 and 1, the value 3 clears F and puts 2 in R0.
```

Read element R1 of an array with elements numbered 1 to 10, and trap if there is no such element:

```
        CHECKD  R0, bounds, R1
        FLAG
        MOVD    0(R2)[R0:D], R3
        BR      done
bounds: .double 10, 1
done:
```

## Timing

```{timings}
3 checkd | CHECKD R0, 0(R3), R1 | Bounds in memory, even address | 28 to 32
7 bits-checkb-rm | CHECKB R0, 0(R3), R1 | Bytes, inside the bounds | 24
7 bits-checkd-mm | CHECKD R0, 4(R3), 16(R3) | The number in memory too, inside the bounds | 42
```

The times depend on the number {evidence}`measured`. For `CHECKD`:

|  | Clocks | National |
|---|---|---|
| Inside | 36.5 | 32 |
| Too low | 35.5 | 31 |
| Too high | 33.0 | 28 |

**On an NS32016 Rev. R** it takes 2 to 3 clocks more {evidence}`measured`. See [Chip revisions](../timing/revisions.md).

### Cost model

Use the [shared model](../timing/cost-model.md), with these clocks for the operation {evidence}`modelled`:

It reads both bounds even when the upper one has already settled the matter {evidence}`measured`.

|  | Clocks |
|---|---|
| Inside | 12, and count both bounds read |
| Too low | 11, and count both |
| Too high | 9, and count both |

## What we learnt by measuring

**On an NS32016 Rev. K, a byte or word result can have the wrong upper bits.** National says that the result is extended with zeros to 32 bits {src}`ISR 5-38`. That isn't so if the lower bound is
negative and the number isn't. We checked 27 against bounds of 100 and −100, where the result should be 127 {evidence}`measured` {src}`PROBE`:

|  | National | Our Rev. K |
|---|---|---|
| `CHECKB` | `0000007F` | `FFFFFF7F` |
| `CHECKW` | `0000007F` | `FFFF007F` |

The low byte or word is right, and so is F. The chip subtracts the two as *unsigned* numbers, in 32 bits. That rule gives all 57 results that we took, inside the bounds and outside {evidence}`measured`. If both numbers are negative, or neither
is, it makes no difference, and the result is right.

So extend the result before using it as an index, or use `CHECKD`:

```
        CHECKB  R0, 4(SB), R1
        BFS     outside
        MOVZBD  R0, R0          ; needed only if the lower bound is negative
        MOVB    0(R2)[R0:B], R3
outside:
```

We don't know whether later revisions do the same. No list of National's that we have seen mentions it.

## Uses and pitfalls

- **The order of the bounds is easy to get wrong.** The upper one has the lower address.
- **Test F before using the result.** Use `BFS`, or `FLAG` to trap.
- **The comparison is signed.** To check an unsigned number, or one with a lower bound of zero, a single `CMPi` and `BHI` is enough, and quicker.
- **The result suits {insn}`INDEXi`, {insn}`CASEi` and [scaled indexing](../addressing-modes/scaled-index.md)** directly, because it is a whole double word that
  starts from zero. A byte or word with a negative lower bound is [an exception](#what-we-learnt-by-measuring) on at least one revision.

## See also

{insn}`INDEXi`, {insn}`FLAG`, {insn}`CMPi`, {insn}`CASEi`, [Arrays](../guide/arrays.md)
