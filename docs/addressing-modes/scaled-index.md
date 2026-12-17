# Scaled index

This mode is added to another one, its *base*. The processor works out the base's address, then adds a general register
multiplied by 1, 2, 4 or 8. The register can then simply hold an element's number in an array.

| Syntax | Multiplies by | Encoding | For elements of |
|---|---|---|---|
| `base[R1:B]` | 1 | `11100` | A byte |
| `base[R1:W]` | 2 | `11101` | A word |
| `base[R1:D]` | 4 | `11110` | A double word or single-precision number |
| `base[R1:Q]` | 8 | `11111` | A double-precision number |

```{address-sum}
base, 8(R3) | H'00012008
R1 × 4 | H'0000000C
address | H'00012014
operand | operand
```

The index is signed, so it can step backwards from the base. The register itself doesn't change {src}`ISR 4-26`.

## Encoding

An *index byte* follows the {term}`basic instruction`. It holds the base's own mode in its top five bits, and the index
register in the low three. Any displacements of the base come later, where they would be without an index
{src}`ISR 4-26, 4-27`.

```{example} MOVD 8(R3)[R1:D], R0
The index byte `59` is `01011 001`: register relative on R3, indexed by R1.
```

With two indexed operands, both index bytes come before any displacement.

## Which bases are allowed

Any mode except [immediate](immediate.md), or another scaled index. Two bases change their meaning, because only an address is
wanted {src}`ISR 4-27`:

- **`R3[R1:D]`** uses R3 as a pointer. It means the same as `0(R3)[R1:D]`, and is a byte shorter.
- **`TOS[R1:D]`** uses the address in SP, and neither pushes nor pops.

Nothing traps if you break the rule. On an NS32016 Rev. K, a constant as the base read as 0, and of two indexes only the outer one counted {evidence}`measured`.

## Cost

The index adds 9 clocks for `:B`, 11 for `:W`, 12 for `:D` and 14 for `:Q`, whatever the base
{evidence}`modelled`. With {insn}`ADDR` and {insn}`CVTP`, it adds 2 fewer.

```{timings}
3 m-rel0 | MOVD 0(R3), R0 | No index
3 m-xb0 | MOVD 0(R3)[R4:B], R0 | Index × 1
3 m-xw | MOVD 0(R3)[R4:W], R0 | Index × 2
3 m-xd | MOVD 0(R3)[R4:D], R0 | Index × 4
3 m-xq | MOVD 0(R3)[R4:Q], R0 | Index × 8
7 modes-index-register-b | MOVD R3[R4:B], R0 | A register as the base
7 modes-index-tos-b | MOVD TOS[R4:B], R0 | `TOS` as the base
7 modes-index-memory-b | MOVD 0(0(SB))[R4:B], R0 | Memory relative as the base
7 modes-index-external-b | MOVD EXT(0)[R4:B], R0 | External as the base
```

**A register as the base is about 2 clocks quicker** than `0(R3)`, as it has no displacement.

**To visit every element of an array in turn, a moving pointer is quicker.** `ADDQD 4, R3` and `0(R3)` take about
4 clocks for the step, against 12 for the index.

## Other uses

- **Arithmetic with `ADDR`.** `ADDR 0(R0)[R0:D], R0` multiplies by 5. See
  [Multiplying by a constant](../instructions/muli.md#multiplying-by-a-constant).
- **Arrays with more dimensions.** `INDEXi` combines several subscripts into one index.
- **Structures of other sizes.** If an element isn't 1, 2, 4 or 8 bytes long, multiply first and use `:B`.

:::{admonition} A fault in the NS32016 Rev. N
:class: warning
`ADDR`, `CHECKi` or `CVTP` with an operand such as `R3[R1:D]` can use the wrong address, if the instruction before it
reads and then writes an operand. National advises `0(R3)[R1:D]` {src}`UI85 pdf 3`. It didn't show up on a Rev. K,
in 2,000 tries of each of four forms {evidence}`measured`.
:::

## See also

[Register relative](register-relative.md), {insn}`INDEXi`, {insn}`CHECKi`, {insn}`ADDR`
