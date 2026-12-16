# SUBP*i*: Subtract packed decimal

```{instruction} SUBPi
```

## Description

`SUBPi` subtracts one decimal number from another, and then subtracts the borrow. The numbers are in
[packed decimal](../architecture/data.md#packed-decimal), with two digits to a byte {src}`ISR 5-161`.

{flag}`C` is always subtracted, and is set if there is a borrow: that is, if the true answer is less than zero. Clear it before the first subtraction.

If a digit isn't from 0 to 9, the result and C are undefined.

## Examples

```{example} SUBPD H'99, R1
:values: |
:  R1 | H'00000187 | H'00000088
:  C | 0 | 0
:  F | any | 0
187 - 99 = 88. An immediate decimal number is written in hexadecimal.
```

```{example} SUBPB R0, R1
:values: |
:  R0 | H'00000010 | H'00000010
:  R1 | H'00000001 | H'00000091
:  C | 0 | 1
:  F | any | 0
1 - 10 borrows 100, and gives 91.
```

## Timing

```{timings}
3 subpd | BICPSRB 1; MOVD R2, R0; SUBPD R1, R0 | Registers: without a borrow, and with one | 20 or 22
- | SUBPD 4(R3), R0 | Source in memory
- | SUBPD R0, 4(R3) | Destination in memory
```

The times are for `SUBPi` alone. It takes half as long again as National says.

### Cost model

The same as {insn}`ADDPi`: 29 clocks between registers, or 31 if C is set at the end {evidence}`modelled`.

## Uses and pitfalls

- **Clear C first.** See {insn}`ADDPi`.
- **After a borrow, the result is the ten's complement.** To get the size of the number, subtract it from zero, again starting with C clear. Here, 0 - 91
  gives 9 with another borrow, and 1 - 10 is indeed -9.

## See also

{insn}`ADDPi`, {insn}`SUBCi`, {insn}`BICPSRi`
