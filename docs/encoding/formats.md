# Instruction formats

The basic instruction has one of these layouts. National numbered them {src}`32C032DS pdf 61`. The lowest bits of the first byte say which it is. The [map of the first byte](first-byte.md) shows all
256 values.

The fields are:

| Field | Bits | Meaning |
|---|---|---|
| `op` | 3 or 4 | Chooses the instruction |
| `gen`, `gen1`, `gen2` | 5 | An [addressing mode](modes.md) |
| `short` | 4 | A small operand of some kind. See [other operands](implied-operands.md) |
| `reg` | 3 | A general register |
| `i` | 2 | Length: 00 is B, 01 is W, 11 is D |
| `f` | 1 | Length: 1 is F, 0 is L |

An `i` of 10 is never valid. In the first byte, those codes are used to mark formats 0, 1 and 5 to 19.

| Formats | Bytes |
|---|---|
| 0 and 1 | 1 |
| 2, 3 and 4 | 2 |
| All others | 3 |

(format-0)=
## Format 0: branches on a condition

One byte, then a displacement. `cond` is the [condition](../instructions/bcond.md). Code 1110 is always true, and has its own name.

```{instruction-format} 0
```

(format-1)=
## Format 1: calls, returns and control

One byte. Some add a displacement or a list of registers.

```{instruction-format} 1
```

(format-2)=
## Format 2: one general operand and a short one

`short` is a small number, a condition, or the number of a register.

```{instruction-format} 2
```

(format-3)=
## Format 3: one general operand

Every `op` ends in 0. Those that end in 1, and 1000, are undefined.

```{instruction-format} 3
```

(format-4)=
## Format 4: the commonest instructions

Two general operands. The first byte has the whole operation code, and the second has most of the addressing modes.

```{instruction-format} 4
```

(format-5)=
## Format 5: strings, graphics and configuration

No general operands. `short` holds options, and i is often fixed. The graphics instructions use some of the zeros for options of their own.

```{instruction-format} 5
```

(format-6)=
## Format 6: shifts, bits and less common arithmetic

This and the rest have a first byte that says nothing but the format, or little else.

```{instruction-format} 6
```

(format-7)=
## Format 7: multiplication, division and changes of length

```{instruction-format} 7
```

(format-8)=
## Format 8: bit fields, arrays, and others with a register

`op` is in two pieces. The table gives the upper piece first.

```{instruction-format} 8
```

(format-9)=
## Format 9: floating point, with integers or changes of length

An FPU carries these out.

```{instruction-format} 9
```

(format-11)=
## Format 11: floating-point arithmetic

f is bit 8.

```{instruction-format} 11
```

(format-12)=
## Format 12: floating-point functions

These need an NS32381 or later FPU.

```{instruction-format} 12
```

(format-14)=
## Format 14: memory management

The NS32CG16 and its relatives have none of these.

```{instruction-format} 14
```

(format-18)=
## Format 18: signal processing

Only on the NS32GX320.

```{instruction-format} 18
```

## The rest

Format 15 is for [custom slave processors](custom-slaves.md). Formats 10, 13, 16, 17 and 19 are [undefined](undefined.md).

## See also

[Map of the first byte](first-byte.md), [The parts of an instruction](parts.md), [A decoding algorithm](decoding.md), [Codes of the addressing modes](modes.md), [Custom slaves](custom-slaves.md)
