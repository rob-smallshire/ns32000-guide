# FFS*i*: Find first set bit

```{instruction} FFSi
```

## Description

`FFSi` looks for a 1 bit in the base, starting at the bit numbered by the offset and working upwards.
If it finds one, the offset becomes that bit's number and F is cleared. If it doesn't, the offset
becomes 0 and F is set {src}`ISR 5-68`. Bit 0 is the least significant.

**Set the offset before you start.** It is an input as well as the result. It must lie within the
base: 0 to 7 for `FFSB`, 0 to 15 for `FFSW` and 0 to 31 for `FFSD`. Otherwise the result is undefined.

**Bits below the start don't count.** If the only 1 bits are there, the result is the same as for a base of zero {evidence}`measured`.

**The offset is always a byte,** whatever the length of the base. In a register, the top three bytes
keep their old value, so clear them first if you want to use the whole register afterwards.

**Test F, not the offset.** An offset of 0 can mean "bit 0" or "nothing found".

## Examples

```{example} FFSD R1, R0
:values: |
:  R1 | H'00000A00 | H'00000A00
:  R0 | H'00000000 | H'00000009
:  F | any | 0
Bits 9 and 11 are set. The search starts at bit 0 and stops at bit 9.
```

To deal with every 1 bit in turn, clear each one as you find it. The offset carries forward, so each
search continues from where the last one stopped:

```
        MOVQD   0, R0           ; start at bit 0, and clear the top of R0
next:   FFSD    R1, R0
        BFS     done            ; F is set: no bits left
        CBITD   R0, R1          ; clear the bit just found
        ; ... use the bit number in R0, preserving R0 and R1 ...
        BR      next
done:
```

## Timing

National gives `FFSD` between registers 124 to 128 clocks. The chip we measured took anything
from 31 to 131, depending on where the first 1 bit was {src}`PROBE`:

```{sweep} 2 ffsd
:x-label: Position of the first 1 bit in the base
:off-axis: no 1 bits
:national: 124 128
```

```{timings}
7 bits-ffsd | FFSD R1, R0 | Registers, starting at bits from 0 to 31 | 124 to 128
7 bits-ffsb | FFSB R1, R0 | The same for a byte, from 0 to 7 | 52 to 56
7 bits-ffsd-m | FFSD 4(R3), R0 | Base in memory, even address | 134 to 138
```

### Cost model

Use these as the whole time between registers, with decoding included {evidence}`modelled`. *s* is the bit that the search starts at, and *p* the one that it finds:

| Case | From bit 0 | From a later bit |
|---|---|---|
| Found | 38 + 3*p* | 40 + *s* + 3 × (*p* − *s*) |
| Not found | 31 | 33 + *s* |

The length makes no difference: `FFSB` and `FFSW` take the same time as `FFSD` to find the same bit. For a base in memory, add
[the operand's own cost](../timing/cost-model.md#operands).

It looks as if the chip first shifts the base down by *s* places, and stops if nothing is left. Otherwise it looks at one bit after another {evidence}`inferred`.
**So starting late is quicker than searching from 0,** if there is something to find: each bit skipped costs 1 clock, and each one searched costs 3.

### Why National's figure differs

National's formula charges 24 clocks for each *byte* of the base {src}`ISR B-7`. That is 3 clocks a bit,
the very rate we measured. So the formula seems to count a search of every bit, and describes the
worst case {evidence}`inferred`. The manual says it assumes the worst where it doesn't take the
operands into account {src}`ISR B-1`, but nothing in the table says this is such a case.

| | National | Measured, bit 0 | Measured, top bit | Measured, zero base |
|---|---|---|---|---|
| `FFSB` | 52 to 56 | 38 | 59 | 31 |
| `FFSW` | 76 to 80 | 38 | 83 | 31 |
| `FFSD` | 124 to 128 | 38 | 131 | 31 |

Two differences remain. The true worst case is about 3 clocks over National's. And a base of zero, which
you'd expect to take longest, is the quickest of all, so the chip probably checks for zero before it
searches {evidence}`inferred`.

## Uses and pitfalls

- **Good for** picking the next free slot or the next waiting task from a bit map.
- **Number your bits to suit.** Put whatever you need to find fastest at the low end: bit 0 is found in 38
  clocks and bit 31 in 131.
- **Don't put a [scaled index](../addressing-modes/scaled-index.md) on a register here.** With `R2[R3:B]` as the base, `FFSi` may go wrong on most revisions of the chip. Write `0(R2)[R3:B]` {src}`BUGS89 pdf 13, 20`.
- **Don't start beyond the end of the base.** National doesn't say what happens. On a Rev. K, from any such start up to 255, a base of all ones is found at the start itself, and a base of 1 isn't found {evidence}`measured`. That is as if the sign bit went on for ever {evidence}`inferred`.
- **There is no need to test for zero first.** `FFSi` reports it in F, and quickly.

## See also

{insn}`CBITi`, {insn}`SBITi`, {insn}`TBITi`, {insn}`EXTi`, {insn}`CVTP`
