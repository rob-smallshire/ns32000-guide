# Custom slave instructions

National let anyone design a coprocessor. Format 15 is reserved for it. The processor decodes the operands, finds their addresses, and passes the values to the coprocessor. What the instruction does is up to the hardware
{src}`32C032DS pdf 63`.

To use them, set `C` with {insn}`SETCFG`. Otherwise they cause {trap}`UND`.

We know of no system that had one.

## Format

The first byte ends in `10110`. Its top three bits choose between three layouts {src}`32GX32DS pdf 81`:

```{bit-fields} Format 15.0, first bits 000
gen | 5 | operand0
short | 4 | operand2
x | 1 | reserved
op | 4 | literal-name
i | 2 | size
00010110 | 8 | literal
```

```{bit-fields} Format 15.1, first bits 001
gen1 | 5 | operand0
gen2 | 5 | operand1
op | 3 | literal-name
c | 1 | size
i | 2 | size
00110110 | 8 | literal
```

```{bit-fields} Format 15.5, first bits 101
gen1 | 5 | operand0
gen2 | 5 | operand1
op | 4 | literal-name
x | 1 | reserved
c | 1 | size
10110110 | 8 | literal
```

`c` is the length of a custom operand: 1 for a double word, and 0 for a quad word of 8 bytes. No datasheet says what `x` is for.

The NS32532 adds format 15.7, whose first byte is `F6`, with the layout of 15.5. National names no instructions in it.

## Instructions

National suggested names, without meanings:

| Name | Format | `op` | Pattern |
|---|---|---|---|
| `CCAL0` to `CCAL3` | 15.5 | 0000, 0100, 1100, 1000 | Calculate, with two operands |
| `CMOV0` to `CMOV3` | 15.5 | 0001, 1101, 0101, 1001 | Move, with one operand and a destination |
| `CCMP0`, `CCMP1` | 15.5 | 0010, 0011 | Compare, and set the flags |
| `CCV0` to `CCV3` | 15.1 | 111, 101, 100, 000 | Convert to an integer |
| `CCV4`, `CCV5` | 15.1 | 011, 010 | Convert between the two custom lengths |
| `LCSR`, `SCSR` | 15.1 | 001, 110 | Load and store a status register |
| `LCR`, `SCR` | 15.0 | 0010, 0011 | Load and store other registers. Privileged |
| `CATST0`, `CATST1` | 15.0 | 0000, 0001 | Test an address. Privileged |

These are the patterns of the instructions for an FPU and an MMU, under other names.

The NS32532 has no `CATST0` and `CATST1` {src}`32532DS pdf 89`. The NS32CG16 family has none of format 15.

## See also

{insn}`SETCFG`, [Formats](formats.md), [Floating point](../floating-point/index.md)
