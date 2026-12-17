# AND*i*: Logical AND

```{instruction} ANDi
```

## Description

`ANDi` keeps the bits that are 1 in both operands, and clears the rest.

No flags change. To test the result, compare it with zero using `CMPQi`.

## Examples

```{example} ANDB R0, R1
:values: |
:  R0 | H'00000092 | H'00000092
:  R1 | H'AAAAAA77 | H'AAAAAA12
`10010010` AND `01110111` is `00010010`. The rest of R1 is untouched.
```

```{example} ANDD H'0000FFFF, R0
:values: |
:  R0 | H'12345678 | H'00005678
Keep the low word. `MOVZWD R0, R0` does the same in three bytes instead of six.
```

## Timing

```{timings}
7 simple-andd-rr | ANDD R1, R0 | Registers
7 simple-andd-mr | ANDD 4(R3), R0 | From memory, even address
7 simple-andd-rm | ANDD R1, 4(R3) | To memory, even address
3 mi-andd-o | ANDD 5(R3), R0 | From memory, odd address
7 simple-andd-mm | ANDD 4(R3), 8(R3) | Memory to memory, both even
```

### Cost model

It takes exactly as long as {insn}`ADDi` in every form {evidence}`measured`, so use [the cost model for ADDi](addi.md#cost-model).

## Uses and pitfalls

- **To clear chosen bits,** `BICi` takes a mask of the bits to *clear*, which is often easier to write.
- **Remainder by a power of two:** `ANDD 7, R0` is R0 modulo 8. See [Dividing integers](../guide/integer-division.md#powers-of-two).
- **To test one bit,** `TBITi` copies it to F without changing anything.
- **To pull out a field of bits,** `EXTi` shifts and masks in one instruction.

## See also

{insn}`BICi`, {insn}`ORi`, {insn}`XORi`, {insn}`TBITi`, {insn}`EXTi`
