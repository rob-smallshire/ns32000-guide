# ADDP*i*: Add packed decimal

```{instruction} ADDPi
```

## Description

`ADDPi` adds two decimal numbers and the carry. The numbers are in [packed decimal](../architecture/data.md#packed-decimal), with two digits to a byte, so a double word holds
eight digits {src}`ISR 5-19`.

{flag}`C` is always added in, and is set if the sum needs another digit. Clear it before the first addition.

The numbers have no sign. If a digit isn't from 0 to 9, the result and C are undefined.

## Examples

```{example} ADDPD R0, R1
:values: |
:  R0 | H'75308643 | H'75308643
:  R1 | H'12345678 | H'87654321
:  C | 0 | 0
:  F | any | 0
12,345,678 + 75,308,643. Read the hexadecimal digits as decimal ones.
```

```{example} ADDPB R0, R1
:values: |
:  R0 | H'00000099 | H'00000099
:  R1 | H'00000001 | H'00000000
:  C | 0 | 1
:  F | any | 0
99 + 1 is 100, so the carry is set.
```

To add 16-digit numbers, with the low half first:

```
        BICPSRB 1               ; C = 0
        ADDPD   R0, R2
        ADDPD   R1, R3
```

## Timing

```{timings}
3 addpd | BICPSRB 1; MOVD R2, R0; ADDPD R1, R0 | Registers: without a carry, and with one | 20 or 22
3 addpb | BICPSRB 1; MOVD R2, R0; ADDPB R1, R0 | Bytes | 20 or 22
- | ADDPD 4(R3), R0 | Source in memory
- | ADDPD R0, 4(R3) | Destination in memory
```

The times are for `ADDPi` alone. **It takes half as long again as National says,** and all lengths take the same time.

### Cost model

Between registers it takes 29 clocks, or 31 if C is set at the end {evidence}`modelled`. For operands in memory, add them as in the
[shared model](../timing/cost-model.md).

## Uses and pitfalls

- **Clear C first,** with `BICPSRB 1` or by adding zero: `ADDQD 0, R7`.
- **Decimal numbers are unsigned.** Keep the sign separately.
- **There is no decimal multiplication or conversion.** To make decimal digits from a binary number, divide by 10 repeatedly with
  [`DEID`](../guide/long-integers.md), or look up pairs of digits in a table.
