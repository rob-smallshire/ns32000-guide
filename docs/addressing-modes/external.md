# External

The operand belongs to another module. Its address comes from the current module's *link table*, which is filled in when
the program is linked or loaded. So a module can be compiled without knowing where others will be.

| Syntax | Encoding | Extra bytes |
|---|---|---|
| `EXT(disp1)+disp2`, or `EXT(disp1)` | `10110` | Two displacements, *disp1* then *disp2* |

*disp1* is the number of an entry in the link table, not a byte offset. *disp2* is added to the address found there, to reach
a field of a structure, say. It is stored even when it is zero {src}`ISR 4-23`.

```{example} ADDD EXT(8)+80, -4(FP)
Entry 8 of the link table, then 80 bytes on. 80 needs a two-byte displacement.
```

## Finding the operand

The processor follows two pointers {src}`ISR 4-23`:

1. The MOD register holds the address of the current module's descriptor.
2. At MOD + 4 is the **address of the link table**.
3. At that address + 4 × *disp1* is the **address of the variable**.
4. Adding *disp2* gives the address of the operand.

MOD has only 16 bits, so module descriptors must lie in the first 64 KB of memory.

## Cost

This is the slowest mode, because of its two extra reads:

```{timings}
3 m-ext0 | MOVD EXT(0)+0, R0 | Operand at an even address
3 m-ext1 | MOVD EXT(1)+0, R0 | Operand at an odd address | 39
3 m-rel0 | MOVD 0(R3), R0 | Register relative, for comparison
```

**In a loop, load the address first.** `ADDR EXT(2), R3` follows the link table once, and `0(R3)` then reaches the variable for
less than half the time.

## Uses and pitfalls

- **Variables** are what it is for. To call a procedure in another module, use `CXP`, which also goes through the link table.
- **Entries for procedures hold something else:** a descriptor, not an address. `ADDR` of such an entry copies the
  descriptor {src}`ISR 5-22`, ready for `CXPD`.

## See also

[Memory relative](memory-relative.md), {insn}`ADDR`, {insn}`CXP`, {insn}`CXPD`
