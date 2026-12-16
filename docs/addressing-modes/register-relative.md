# Register relative

The operand is in memory, at the address in a general register plus a {term}`displacement`
{src}`ISR 4-19`. It's the mode for reaching through a pointer: `8(R3)` is the field eight bytes
into the structure that R3 points to.

```{address-sum}
R3 | H'00012000
displacement | + 8
address | H'00012008
operand | operand
```

There is no separate register-indirect mode. To use a register's address as it stands, write
`0(R3)`, which still stores a one-byte displacement.

## Encoding

The mode field is `01` followed by the register number, so R3 is `01011`. The displacement comes
after the {term}`basic instruction` and any index bytes. The assembler picks the shortest form that
holds the value {src}`ISR 4-9`:

| Displacement | Bytes | First byte |
|---|---|---|
| -64 to 63 | 1 | `0xxxxxxx` |
| -8192 to 8191 | 2 | `10xxxxxx` |
| Beyond that | 4 | `11xxxxxx` |

The displacement is stored with its **most significant byte first**, the opposite of data in memory.

```{example} MOVD 8(R3), R0
The displacement fits in one byte.
```

```{example} MOVD 1000(R3), R0
1000 is `H'3E8`. With `10` in the top two bits, the two bytes are `83 E8`.
```

## Cost

National's formulas treat all eight registers alike {src}`ISR B-2`. What matters is the length of the displacement,
and whether the operand is at an even address.

```{timings}
3 m-rel0 | MOVD 0(R3), R0 | Even, 1-byte displacement | 15
3 m-rel-w | MOVD 0:W(R3), R0 | Even, 2-byte displacement | 15
3 m-rel-d | MOVD 0:D(R3), R0 | Even, 4-byte displacement | 15
3 m-rel1 | MOVD 1(R3), R0 | Odd, 1-byte displacement | 19
```

[How to read these figures](../timing/index.md#reading-the-timing-tables). `0:W(R3)` is how our assembler, panasm, is told to use a two-byte displacement.

The [cost model](../timing/cost-model.md) compares this mode with the others.

## Using it

- **Keep the busiest fields near the pointer.** Within 63 bytes, each access is as small as it
  can be. A pointer set 64 bytes into a structure reaches 128 bytes with one-byte displacements.
- **For a table at a fixed address,** swap the roles: in `H'2000(R1)` the table's address is the
  displacement and R1 holds a byte offset. Scaled indexing does the same for larger elements without
  changing the register.
- **The register holds an address, so all 32 bits matter,** although the NS32016 has only 24
  address lines. Programs that keep other data in the top byte will fail on an NS32332 or NS32532.
