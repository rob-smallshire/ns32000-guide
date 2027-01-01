# MOV*if*: Move integer to floating

```{instruction} MOVif
```

## Description

`MOVif` converts a signed integer to a floating-point number {src}`ISR 5-97`. The first letter after `MOV` is the length of the integer, and the second the precision of the result.

Only `MOVDF` ever has to round. A single holds 24 bits, so it can't represent every integer beyond 16,777,216.

## Examples

```{example} MOVBF 2, F0
:values: |
:  F0 | H'AAAAAAAA | H'40000000 (2.0)
```

```{example} MOVDL 16(SB), F2
Convert a double word to a double, in F2 and F3.
```

```{example} MOVDF R1, F0
:values: |
:  R1 | H'FFFFFFFF (-1) | H'FFFFFFFF (-1)
:  F0 | H'AAAAAAAA | H'BF800000 (-1.0)
The integer comes from a general register, and the result goes to a floating-point one.
```

## Timing

```{timings}
2 movdf | MOVDF R1, F0 | From a register, depending on the number | 59
3 movwf | MOVWF R1, F0 | Word | 57
3 movbf | MOVBF R1, F0 | Byte | 57
7 float-movdl-rr | MOVDL R1, F0 | To double precision | 59
3 mf-movdf-a | MOVDF 4(R3), F0 | From memory, even address | 69
7 float-movdf-rm | MOVDF R1, 8(R3) | To memory, even address | 73
7 float-movdl-rm | MOVDL R1, 8(R3) | The same, double precision | 84
```

**With an NS32016 Rev. R and an NS32081 Rev. E** it takes about 1 clock more, to a register {evidence}`measured`. See [Chip revisions](../timing/revisions.md).

### Cost model

The FPU shifts the number until its top bit is in the right place, so small numbers take longer than large ones. Take *b* as the number of bits in the integer's magnitude: 1
for 1, 3 for 5, and 8 for 200. Then it takes {evidence}`modelled`:

| From a register | Clocks |
|---|---|
| `MOVDF` | 63 + [shift(32 − *b*)](../floating-point/speed.md#shifting) |
| `MOVBF` and `MOVWF` | 2 fewer |
| A negative number | 6 more |
| Zero | 47 to 49 |

For an integer in memory, add [the operand's own cost](../timing/cost-model.md#operands), less 2. For a result in memory, add its cost, and 8 more, or 15 for a double.

## Uses and pitfalls

- **The integer is signed.** For an unsigned double word above 2,147,483,647, add 4294967296.0 afterwards if the result is negative.
- **A small constant needs no conversion.** `MOVF 2.0, F0` is quicker than `MOVBF 2, F0`, though three bytes longer.
- **`MOVBL` and `MOVBF` differ only in their result.** Don't confuse them with `MOVi`, `MOVXBD` and the rest, which convert between integers.

## See also

{insn}`ROUNDfi`, {insn}`TRUNCfi`, {insn}`FLOORfi`, {insn}`MOVXiD`, [Floating point](../floating-point/index.md)
