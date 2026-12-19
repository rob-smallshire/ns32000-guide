# Arrays

## One dimension

[Scaled indexing](../addressing-modes/scaled-index.md) multiplies an index by the size of an element, and adds it to any address:

```
        MOVD    0(R3)[R0:D], R1         ; R1 = a[R0], with the array at R3
        MOVB    -40(FP)[R0:B], R1       ; a local array of bytes
        MOVW    @H'2000[R0:W], R1       ; an array at a fixed address
```

The index register must hold a whole double word. Extend a byte or word first, with {insn}`MOVZiD` or {insn}`MOVXiD`.

If the elements aren't numbered from zero, adjust the base and not the index. For an array of double words numbered from 1, `-4(R3)[R0:D]` is element R0.

For elements of 3, 5, 12 bytes or any other size, multiply first, and then use a scale of 1:

```
        MOVD    R0, R1
        MULD    12, R1
        MOVD    4(R3)[R1:B], R2         ; a field 4 bytes into element R0
```

## Checking the index

{insn}`CHECKi` tests an index against the array's bounds, and makes it start from zero:

```
        CHECKD  R0, bounds, R1
        FLAG                            ; trap if out of bounds
        MOVD    0(R3)[R0:D], R2
        BR      done
bounds: .double 20, 11                  ; upper, then lower
done:
```

With `CHECKB` or `CHECKW`, and a negative lower bound, [extend the result](../instructions/checki.md#what-we-learnt-by-measuring) before using it.

## Several dimensions

Memory has one dimension, so an array of several has to be laid out in rows. The element at row *i*, column *j* of an array with *c* columns is number *i* × *c* + *j*.
{insn}`INDEXi` does that sum:

```
        MOVD    R4, R0                  ; row i
        INDEXW  R0, 11, R5              ; 12 columns, so 11; column j
        MOVD    0(R3)[R0:D], R1
```

For another dimension, use another `INDEXi`. Each one multiplies what has been worked out so far by the size of the next dimension.

Pascal and C keep the elements of a *row* together, so start with the first subscript. FORTRAN keeps the elements of a *column* together, so start with the last.

## Without multiplying

`INDEXi` takes 92 clocks between registers, whatever its length {evidence}`measured`. A loop that goes through a whole array can avoid it. Step a pointer instead, and let the index count:

```
        MOVQD   0, R2
        ADDR    @144, R0                ; 12 rows of 12
loop:   ADDD    0(R3), R2
        ADDQD   4, R3
        ACBD    -1, R0, loop
```

For one column, step by the length of a row:

```
        MOVQD   0, R2
        ADDR    @12, R0
loop:   ADDD    0(R3), R2
        ADDR    48(R3), R3              ; next row
        ACBD    -1, R0, loop
```

## The cost of reaching an element

| | Clocks for `MOVD` to a register |
|---|---|
| `0(R3)` | 16 |
| `0(R3)[R4:B]` | 23 |
| `0(R3)[R4:D]` | 26 |

{evidence}`measured`

## See also

[Scaled index](../addressing-modes/scaled-index.md), {insn}`CHECKi`, {insn}`INDEXi`, {insn}`ADDR`, [Strings and blocks](strings.md), [Choosing an addressing mode](choosing-modes.md)
