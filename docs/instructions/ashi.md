# ASH*i*: Arithmetic shift

```{instruction} ASHi
```

## Description

`ASHi` shifts a signed number: left if the count is positive, right if it is negative. Zeros come in on the right, and copies of the
sign on the left {src}`ISR 5-25`. So it multiplies or divides by a power of two.

The count is always a **signed byte**, whatever the length of the destination. From a register, only the low byte counts.
Keep it shorter than the destination: -7 to 7 for a byte, -15 to 15 for a word and -31 to 31 for a double word. [Beyond that](#counts), National
doesn't define the result {src}`ISR 3-16`.

No flags change. The bits shifted out are lost, and don't go to {flag}`C` as on many other processors.

## Examples

```{example} ASHD 3, R0
:values: |
:  R0 | H'00000005 | H'00000028
5 × 8 = 40.
```

```{example} ASHB -1, R0
:values: |
:  R0 | H'AAAAAAF9 | H'AAAAAAFC
-7 ÷ 2 = -3.5, which rounds down to -4. The rest of R0 is untouched.
```

## Timing

National gives every shift the same range, without saying what chooses the figure. It's the count:

```{sweep} 2 ashd
:x-label: Count, for a double word between registers
:national: 18 49
```

```{timings}
7 shifts-ashd-r | ASHD R1, R0 | Registers, counts from -32 to 127
7 shifts-ashd-m | ASHD R1, 4(R3) | Destination in memory, counts of 0, 1, 5 and -5
3 mi-ashd-a | ASHD 4(R3), R0 | Count of 5, in memory
```


### Cost model

Use the [shared model](../timing/cost-model.md), with these clocks for the operation {evidence}`modelled`:

| Count | In a register | In memory |
|---|---|---|
| 0 | 11 | 3 |
| *n*, to the left | 16 + *n* | 8 + *n* |
| -*n*, to the right | 17 + *n* | 9 + *n* |

Add 1 if the count is in memory. Here *n* is the remainder when the count is divided by 32, since that is
[all that counts](#counts). `ASHi`, `LSHi` and `ROTi` all take the same time, and the length makes no difference
except to the transfers {evidence}`measured`.

**A shift in memory is quicker than you might think.** The operation takes 8 clocks less there, which nearly pays for moving a byte or word.

(counts)=
## Counts that are too long

National doesn't say what they do. On an NS32016 Rev. K, `ASHi`, `LSHi` and `ROTi` use the remainder when the count is divided by 32, whatever the length of the operand. It keeps the sign of the count {evidence}`measured`:

| Count | `ASHi` and `LSHi` | `ROTi` |
|---|---|---|
| 32, 64, -32 and so on | Change nothing | Changes nothing |
| 33 | Shift by 1 | Rotates by 1 |
| 8 to 31 for a byte, or 16 to 31 for a word | Shift everything out, leaving zeros, or copies of the sign if `ASHi` goes right | Goes round more than once |

**So a shift of a double word by 32 doesn't clear it.** If a count may be 32, test for it first.

## Uses and pitfalls

- **A right shift rounds down,** like `DIVi`. `QUOi` rounds towards zero. See
  [Dividing integers](../guide/integer-division.md#powers-of-two).
- **A left shift doesn't report overflow** on the NS32016.
- **To shift left by 1,** `ADDD R0, R0` is far quicker, and sets F if it overflows.
- **For unsigned numbers,** shift right with `LSHi`. To the left, the two are the same.
- **To multiply by 2, 4 or 8 in an address,** use a [scaled index](../addressing-modes/scaled-index.md).

## See also

{insn}`LSHi`, {insn}`ROTi`, {insn}`DIVi`, {insn}`MULi`, {insn}`EXTi`
