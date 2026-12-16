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
doesn't, the NS32016 gives no sign, and National doesn't say what the result is.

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
- | DEID 4(R3), R0 | From memory, even address
```

National's figure is about 12 clocks too low, at every length. We divided 64 pairs of double words by `DEID`, which all took
the same time to within a clock or so {evidence}`measured`.

### Cost model

Use the [shared model](../timing/cost-model.md). Between registers, the operation takes 46 clocks plus 16 for each byte of
length: 62, 78 or 110 {evidence}`modelled`. We haven't timed it with operands in memory.

## Uses and pitfalls

- **It is quicker than the signed divisions,** and gives the quotient and remainder together. If you need both, and
  the numbers can't be negative, use it.
- **The halves come out the opposite way round to what you might guess:** the quotient is in the *high* half.
- **Name the even register.** On an NS32016 Rev. K, `DEIW R2, R1` uses R1 for the low half and R0 for the high half
  {evidence}`measured`, but National doesn't define it.

## See also

[Dividing integers](../guide/integer-division.md), {insn}`QUOi`, {insn}`DIVi`, {insn}`MEIi`, {insn}`SUBCi`
