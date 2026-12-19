# Numbers

There are two sizes. `F` in a mnemonic means *single* precision, with 32 bits. `L`, for *long*, means *double* precision, with 64. They are the formats of IEEE 754, which is
what most computers since have used {src}`ISR 3-10`.

## Single precision

```{bit-fields} A single-precision number
S | 1 | operand0
exponent | 8 | operand1
fraction | 23 | operand2
```

## Double precision

```{bit-fields} The high double word of a double-precision number
S | 1 | operand0
exponent | 11 | operand1
fraction, high part | 20 | operand2
```

```{bit-fields} The low double word of a double-precision number
fraction, low part | 32 | operand2
```

## Reading one

The number is

> ± 1.*fraction* × 2{sup}`exponent − bias`

where the sign is negative if S is 1.

The leading 1 isn't stored. The bias is 127 for a single and 1023 for a double. For example, take H'41200000:

| Field | Bits | Meaning |
|---|---|---|
| S | 0 | Positive |
| Exponent | `10000010`, or 130 | 2 to the power 130 − 127 = 3 |
| Fraction | `0100…` | 1.01 in binary, or 1.25 |

So it is 1.25 × 8 = 10.

Some numbers that turn up in memory dumps:

| | Single | Double |
|---|---|---|
| 0 | `00000000` | `0000000000000000` |
| 0.5 | `3F000000` | `3FE0000000000000` |
| 1 | `3F800000` | `3FF0000000000000` |
| −1 | `BF800000` | `BFF0000000000000` |
| 2 | `40000000` | `4000000000000000` |
| 10 | `41200000` | `4024000000000000` |
| 100 | `42C80000` | `4059000000000000` |
| π | `40490FDB` | `400921FB54442D18` |
| 0.1 | `3DCCCCCD` | `3FB999999999999A` |

## Range and accuracy

| | Single | Double |
|---|---|---|
| Largest | about 3.4 × 10{sup}`38` | about 1.8 × 10{sup}`308` |
| Smallest above zero | about 1.2 × 10{sup}`−38` | about 2.2 × 10{sup}`−308` |
| Decimal digits | about 7 | about 16 |
| Integers are exact up to | 16,777,216 | 9,007,199,254,740,992 |

## Zero

If all the exponent and fraction bits are zero, the number is zero. There are two, +0 and −0. They compare as equal {src}`ISR 3-12`.

## Reserved operands

IEEE 754 gives a meaning to every pattern of bits. National's early FPUs don't use them all. They call the rest *reserved operands* {src}`ISR 3-13`:

| Exponent | Fraction | IEEE 754 meaning |
|---|---|---|
| All ones | Zero | Infinity |
| All ones | Not zero | Not a number (NaN) |
| Zero | Not zero | Denormalised: too small for the usual form |

Any instruction that reads one traps, except {insn}`MOVf`. (On an NS32081 Rev. D, {insn}`MOVLF` [treats them differently](../instructions/movlf.md#what-we-learnt-by-measuring).) None of these FPUs produces one, unless an NS32580 has been told to. A result that is too small becomes zero, and one that is too
large traps.

So a program moved from another computer may fail on data that worked there. Software was meant to fill the gap, by handling the trap.

## In memory

The lowest address holds the least significant byte, as for integers. The sign is in the last byte. So 10.0, or H'41200000, is stored as `00 00 20 41`.

An [immediate](../addressing-modes/immediate.md) is the other way about. The most significant byte comes first, again as for integers: `41 20 00 00`.

Nothing needs to be aligned, but [even addresses are quicker](speed.md#operands-in-memory).

## See also

[Registers and status](registers.md), [Data types and memory](../architecture/data.md), {insn}`MOVif`, {insn}`MOVLF`
