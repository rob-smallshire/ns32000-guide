# DEI*i*: Divide extended

```{instruction} DEIi
```

## Description

`DEIi` divides an unsigned number by one of half its length, and gives both the quotient and the remainder. It is
the **only unsigned division**, and the way to divide [integers longer than 32 bits](../guide/long-integers.md).

The destination is twice the operation length. The remainder replaces its low half, and the quotient its high half
{src}`ISR 5-55`.

**In registers the destination is a pair,** named by its even register. `DEID R2, R0` divides the 64-bit number in R1
(high) and R0 (low) by R2. The remainder goes in R0 and the quotient in R1.

**The quotient must fit in half the destination.** It does if the high half starts out less than the divisor. If it
doesn't, the NS32016 gives no sign. So check first, with `CMPi` on the high half. If you don't, see [what happens](#a-quotient-that-doesnt-fit).

## Examples

```{example} DEIW R2, R0
:values: |
:  R2 | H'AAAA0001 | H'AAAA0001
:  R0 | H'BBBBFFFF | H'BBBB0000
:  R1 | H'CCCC0000 | H'CCCCFFFF
65,535 ÷ 1 is 65,535, remainder 0. The top halves of the registers aren't used.
```

```{example} DEID R2, R0
:values: |
:  R2 | H'0000000A | H'0000000A
:  R0 | H'FFFFFFFF | H'00000005
:  R1 | H'00000000 | H'19999999
4,294,967,295 ÷ 10 is 429,496,729, remainder 5.
```

To divide one unsigned double word by another, clear the high half first:

```
        MOVQD   0, R1           ; the dividend is in R0
        DEID    R2, R0          ; quotient in R1, remainder in R0
```

## Timing

```{timings}
3 deib | DEIB R1, R2 | Byte, registers
3 deiw | DEIW R1, R2 | Word, registers
2 deid | DEID R1, R2 | Double word, registers
7 multiply-deid-mr | DEID 0(R3), R4 | Source in memory, even address
7 multiply-deid-rm | DEID R1, 8(R3) | Destination in memory, even address
7 multiply-deid-mm | DEID 0(R3), 8(R3) | Both in memory
7 traps-dvz-deid | DEID R1, R0 | Dividing by zero, with the [trap](../architecture/traps.md#how-long-a-trap-takes), a short handler and `RETT` | –
```

National's figure is about 12 clocks too low, at every length. We divided 64 pairs of double words by `DEID`, which all took
the same time to within a clock or so {evidence}`measured`.

**On an NS32016 Rev. R** it takes 2 clocks more, whatever the operands {evidence}`measured`. National fixed a fault of `DEIi` in that revision, which may be why: see [Chip revisions](../timing/revisions.md).

### Cost model

In the [shared model](../timing/cost-model.md), the operation takes 16 clocks for each byte of length, and as well {evidence}`modelled`:

```{model-clocks}
DEIi.register | Both in registers
DEIi | Divisor in memory
DEIi.store | Dividend in memory
DEIi.memory | Both
```

**The dividend moves in halves,** so count two transfers to read it and two to write it, each of the length in the mnemonic.

(a-quotient-that-doesnt-fit)=
## A quotient that doesn't fit

It should be cut to its low half, and the remainder should still be right {src}`BUGS89 pdf 9`. But early chips have a fault. If the quotient is too long by more than one bit, both may be wrong. National lists that for Revs. M and N of the NS32016, Rev. F1 of the NS32032, and Revs. C and D of the NS32008. It no longer lists it for the NS32016 Rev. R {src}`BUGS89 pdf 5-6, 9, 13, 15, 31`.

Our Rev. K has it too. In 42 divisions with quotients far too long, the remainder and the cut quotient were both right in only 12 {evidence}`measured` {src}`PROBE`. For example:

| | Too long by | Quotient | Remainder |
|---|---|---|---|
| `DEIB`, `DEIW` and `DEID` | 1 bit | Right, but cut short | Right |
| `DEIW`, by 16 | 12 bits | All ones, and wrong | 49, and wrong |
| `DEID`, by 16 | 28 bits | All ones, and wrong | 49, and wrong |

**What the chip leaves follows a rule,** which gives all 42 results, in all three lengths {evidence}`inferred`. For an operand of *n* bits:

1. Start with the high half as the remainder. If the divisor isn't larger, subtract it once, and forget that bit of the quotient.
2. Then divide in the ordinary way, in *n* steps. Each shifts the next bit of the low half into the remainder, and subtracts the divisor if it will go.
3. Keep only *n* + 1 bits of the remainder throughout.

A quotient one bit too long fits in those *n* + 1 bits, and so comes out right. A longer one loses bits from the top.

## Uses and pitfalls

- **With {mode}`top of stack` as its destination,** it doesn't move the stack pointer, like `MEIi` {evidence}`measured`.
- **It is quicker than the signed divisions,** and gives the quotient and remainder together. If you need both, and
  the numbers can't be negative, use it.
- **The halves come out the opposite way round to what you might guess:** the quotient is in the *high* half.
- **Name the even register.** On an NS32016 Rev. K, `DEIW R2, R1` uses R1 for the low half and R0 for the high half
  {evidence}`measured`. R3, R5 and R7 likewise pair with the even register below them, at every length. National doesn't define it.

## See also

[Dividing integers](../guide/integer-division.md), {insn}`QUOi`, {insn}`DIVi`, {insn}`MEIi`, {insn}`SUBCi`
