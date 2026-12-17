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
doesn't, the NS32016 gives no sign, and National doesn't say what the result is. A Rev. K usually leaves the right remainder, and the low half of the quotient. But when
the high half was all ones, `DEIW` and `DEID` got both wrong {evidence}`measured`. So check first, with `CMPi` on the high half.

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

### Cost model

In the [shared model](../timing/cost-model.md), the operation takes 16 clocks for each byte of length, and as well {evidence}`modelled`:

```{model-clocks}
DEIi.register | Both in registers
DEIi | Divisor in memory
DEIi.store | Dividend in memory
DEIi.memory | Both
```

**The dividend moves in halves,** so count two transfers to read it and two to write it, each of the length in the mnemonic.

## Uses and pitfalls

- **With {mode}`top of stack` as its destination,** it doesn't move the stack pointer, like `MEIi` {evidence}`measured`.
- **It is quicker than the signed divisions,** and gives the quotient and remainder together. If you need both, and
  the numbers can't be negative, use it.
- **The halves come out the opposite way round to what you might guess:** the quotient is in the *high* half.
- **Name the even register.** On an NS32016 Rev. K, `DEIW R2, R1` uses R1 for the low half and R0 for the high half
  {evidence}`measured`. R3, R5 and R7 likewise pair with the even register below them, at every length. National doesn't define it.

## See also

[Dividing integers](../guide/integer-division.md), {insn}`QUOi`, {insn}`DIVi`, {insn}`MEIi`, {insn}`SUBCi`
