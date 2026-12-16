# Absolute

The operand is in memory, at an address written in the instruction. It suits hardware registers, operating system
workspace, and anything else with a fixed place in memory.

| Syntax | Encoding | Extra bytes |
|---|---|---|
| `@H'8000` | `10101` | One {term}`displacement`: 1, 2 or 4 bytes |

```{example} MOVB @H'1000, R0
The address is stored as a two-byte displacement.
```

## Encoding

The address is stored as a [displacement](../encoding/displacements.md), so low addresses take less room: one byte
up to 63, two up to 8191, and four beyond. Negative addresses aren't defined {src}`ISR 4-22`.

**Memory near address 0 is therefore the cheapest to reach** from anywhere in a program, without using a register.

## Cost

The same as [register relative](register-relative.md#cost), for a displacement of the same length
{evidence}`measured`. National's formulas make it one clock quicker, but it isn't on the chip we tested.

```{timings}
3 m-abs0 | MOVD @buf1+0, R0 | Even address, 2-byte displacement
3 m-abs1 | MOVD @buf1+1, R0 | Odd address, 2-byte displacement | 18
```

## Uses and pitfalls

- **For a constant, leave out the `@`.** `MOVD 1000, R0` loads the number 1000, and `MOVD @1000, R0` loads what is in
  memory there. Assemblers for this processor disagree about the notation, so check yours.
- **Code that uses it can't be moved** without changing the addresses. Use [program memory](memory-space.md), `*+8`, for
  data that travels with the code.
- **To load a number,** `ADDR @1000, R0` is shorter than an [immediate](immediate.md#shorter-ways-to-load-a-constant).

## See also

[Register relative](register-relative.md), [memory space](memory-space.md), {insn}`ADDR`
