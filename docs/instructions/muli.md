# MUL*i*: Multiply

```{instruction} MULi
```

## Description

`MULi` multiplies the destination by the source, and keeps as much of the product as the destination holds. The high
half is lost {src}`ISR 5-115`.

The low half of a product is the same for signed and unsigned numbers, so `MULi` serves both.

**Nothing tells you if the product didn't fit.** No flag changes. The NS32532, NS32GX32 and NS32GX320 can trap
instead, if the {flag}`V` flag is set. On any other processor, use `MEIi` if you need to know: it gives the whole product.

## Examples

```{example} MULW 5, R0
:values: |
:  R0 | H'BBBB000A | H'BBBB0032
10 × 5 = 50. The top half of R0 is untouched.
```

```{example} MULD 4(-4(FP)), 3(SB)
:values: |
:  4(-4(FP)) | H'FFFFFFFE | H'FFFFFFFE
:  3(SB) | H'FFFFFFF0 | H'00000020
-2 × -16 = 32, with both operands in memory.
```

## Timing

```{timings}
2 mulb | MULB R1, R0 | Byte, registers
2 mulw | MULW R1, R0 | Word, registers
2 muld | MULD R1, R0 | Double word, registers
3 mi-muld-a | MULD 4(R3), R0 | From memory, even address
3 mi-muld-o | MULD 5(R3), R0 | From memory, odd address
3 mi-muld-to-a | MULD R1, 4(R3) | To memory, even address
3 mi-muld-to-o | MULD R1, 5(R3) | To memory, odd address
7 multiply-muld-mm | MULD 4(R3), 8(R3) | Memory to memory, both even
```

The operands' values make no difference. We tried 98 pairs of double words, and all took the same time
{evidence}`measured`.

### Cost model

Use the [shared model](../timing/cost-model.md), with these clocks for the operation {evidence}`modelled`:

| Source | Destination | B | W | D |
|---|---|---|---|---|
| Register | Register | 35 | 51 | 83 |
| Immediate | Register | 32 | 48 | 80 |
| Memory | Register | 36 | 52 | 84 |
| Register | Memory | 22 | 38 | 70 |
| Memory | Memory | 21 | 37 | 69 |

Each byte of length costs 16 clocks, or two for every bit.

**Use the shortest length that holds the product.** A byte takes less than half the time of a double word.

## Multiplying by a constant

Nearly any other instruction is quicker than a multiplication, so it pays to replace one where you can. For a double
word in R0:

| To multiply by | Write | Clocks in the cost model |
|---|---|---|
| 2 | `ADDD R0, R0` | 4 |
| 2, 4 or 8 | `ASHD 1, R0`, and so on | 24 to 26 |
| 3, 5 or 9 | `ADDR 0(R0)[R0:W], R0`, with `:D` for 5 or `:Q` for 9 | 17 to 20 |
| A larger power of two, 2*ⁿ* | `ASHD n, R0` | 23 + *n* |
| Anything | `MULD R1, R0` | 86 |

The `ADDR` trick lets the {mode}`scaled index` mode do the work. The processor forms R0 + R0 × 2, 4 or 8 as an
address, and `ADDR` stores the address without using it. The NS32016 has only 24 address lines, but `ADDR` keeps all 32 bits
of the sum, so the product may be as long as you like {evidence}`measured`.

## Uses and pitfalls

- **Finding an array element?** {mode}`Scaled index` multiplies by 1, 2, 4 or 8 as part of the addressing mode. For
  arrays with more dimensions, see `INDEXi`.
- **`MULB` gives only 8 bits.** To multiply two bytes into a word, extend both with `MOVXBW` or `MOVZBW` and use
  `MULW`, or use `MEIB` if they are unsigned.

## See also

{insn}`MEIi`, {insn}`INDEXi`, {insn}`ASHi`, {insn}`ADDR`, {insn}`MULf`
