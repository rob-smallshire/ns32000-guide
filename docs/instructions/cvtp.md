# CVTP: Convert to bit pointer

```{instruction} CVTP
```

## Description

`CVTP` turns a bit's place, given as a base and an offset, into a single number: how many bits it lies from bit 0 of address 0
{src}`ISR 5-49`.

> dest = 8 × address of base + offset

That number works as an offset from address 0. Give it to any bit instruction, with `@0` as the base, and it finds the same bit.

The offset must be in a register, and all 32 bits of it count. The base must be a place in memory: a register here means the address it holds.

## Examples

```{example} CVTP R0, 32(SB), R2
:values: |
:  R0 | H'00001234 | H'00001234
:  SB | H'00000FE0 | H'00000FE0
:  R2 | H'AAAAAAAA | H'00009234
The base is H'1000, and 8 × H'1000 + H'1234 = H'9234.
```

```{example} TBITD R2, @0
Use the pointer to test the bit.
```

## Timing

We haven't timed it. National's figures are:

```{timings}
- | CVTP R0, 4(R3), R2 | To a register
- | CVTP R0, 4(R3), 8(R3) | To memory
```

## Uses and pitfalls

- **To pass a bit to a procedure** in one register, or to keep a list of bits.
- **To step through bits** with ordinary addition, across bytes.
- **It works as multiplication too.** `CVTP R1, 0(R0), R2` gives 8 × R0 + R1 in one instruction {evidence}`inferred`.
- **To go back to a byte address,** shift right by 3 with `LSHD -3, R2`. `ANDD 7, R2` gives the bit.
- **Addresses above H'1FFFFFFF don't fit,** as a 32-bit number counts only 2²⁹ bytes of bits. On a 24-bit processor, no address is that large.

## See also

{insn}`ADDR`, {insn}`TBITi`, {insn}`EXTi`
