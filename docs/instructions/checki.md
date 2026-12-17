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

### Cost model

Use the [shared model](../timing/cost-model.md), with these clocks for the operation {evidence}`modelled`:

|  | Clocks |
|---|---|
| Inside | 12, and count both bounds read |
| Too low | 11, and count both |
| Too high | 18, and count only the upper |

## Uses and pitfalls

- **The order of the bounds is easy to get wrong.** The upper one has the lower address.
- **Test F before using the result.** Use `BFS`, or `FLAG` to trap.
- **The comparison is signed.** To check an unsigned number, or one with a lower bound of zero, a single `CMPi` and `BHI` is enough, and quicker.
- **The result suits {insn}`INDEXi`, {insn}`CASEi` and [scaled indexing](../addressing-modes/scaled-index.md)** directly, because it is a whole double word that
  starts from zero.

## See also

{insn}`INDEXi`, {insn}`FLAG`, {insn}`CMPi`, {insn}`CASEi`, [Arrays](../guide/arrays.md)
