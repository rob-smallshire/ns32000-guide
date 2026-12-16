# ADD*i*: Add

```{instruction} ADDi
```

## Description

`ADDi` adds the source to the destination and leaves the sum in the destination. Either operand can
be in a register or in memory. The addition is the same for signed and unsigned numbers; only the
flags differ. Check F after adding signed numbers, and C after adding unsigned ones {src}`ISR 3-6`.

In a register, `ADDB` and `ADDW` change only the low 8 or 16 bits. The rest of the register keeps
its value.

Unlike the add instructions of most processors, `ADDi` **doesn't set Z or N**. See
[the PSR](../architecture/processor-status-register.md#arithmetic-doesnt-set-z-or-n).

## Examples

```{example} ADDB R0, R1
:values: |
:  R0 | H'000000C8 | H'000000C8
:  R1 | H'11223364 | H'1122332C
:  C | any | 1
:  F | any | 0
As unsigned numbers, 200 + 100 is 300, which doesn't fit in a byte, so C is set. As signed numbers
it is -56 + 100 = 44, which does, so F is clear. The top three bytes of R1 are untouched.
```

```{example} ADDD 4(SB), -4(FP)
:values: |
:  4(SB) | H'7FFFFFFF | H'7FFFFFFF
:  -4(FP) | H'00000001 | H'80000000
:  C | any | 0
:  F | any | 1
Memory to memory, adding a module's static variable to a procedure's local one. The largest
positive number plus 1 overflows, so F is set.
```

To add 64-bit integers, add the low halves with `ADDD`, then the high halves and the carry with
{insn}`ADDCD`:

```
        ADDD    R0, R2          ; low halves
        ADDCD   R1, R3          ; high halves, plus the carry
```

## Timing

```{timings}
2 addd-rr | ADDD R1, R0 | Registers | 4
3 addb-u8 | ADDB 5, R0 | Byte immediate | 8
3 addw-u8 | ADDW H'1234, R0 | Word immediate | 8
3 addd-u8 | ADDD H'12345678, R0 | Double-word immediate | 8
3 mi-addd-a | ADDD 4(R3), R0 | From memory, even address | 16
3 mi-addd-o | ADDD 5(R3), R0 | From memory, odd address | 20
3 mi-addd-to-a | ADDD R1, 4(R3) | To memory, even address | 24
3 mi-addd-to-o | ADDD R1, 5(R3) | To memory, odd address | 32
```

**Reading the figures.** Times are in clocks, for one instruction in a long run of the same
instruction {src}`PROBE`.
- *Chip alone* is our model's figure for an NS32016 with no wait states, no MMU and no memory
  {term}`refresh`. Start from this one.
- *On the test board* is what we measured. That board's refresh adds up to about 4%.
- *National's estimate* comes from the formulas in {src}`ISR B-1 to B-5`, which leave out the time
  taken to fetch instructions.

**Why an immediate double word is slow.** Every two bytes of instruction take one
{term}`bus cycle`, or four clocks, to fetch. `ADDD H'12345678, R0` is six bytes long, so it can't
run faster than one every 12 clocks, however quick the addition. For a small constant,
{insn}`ADDQi` does the same work in two bytes.

## Uses and pitfalls

- **Adding -8 to 7?** Use {insn}`ADDQi`.
- **Adding to an address?** {insn}`ADDR` computes `8(R3)` into any register, leaves the flags alone
  and doesn't disturb R3.
- **Updating memory** costs a read and a write. If a value is used several times, keep it in a register.
- **Keep double words at even addresses.** An odd address costs another bus cycle for each transfer.

## See also

{insn}`ADDQi`, {insn}`ADDCi`, {insn}`ADDR`, {insn}`SUBi`, {insn}`ADDPi`, {insn}`ADDf`
