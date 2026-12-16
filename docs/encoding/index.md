# Encoding

How instructions are stored in memory, byte by byte and bit by bit.

| Page | Subject |
|---|---|
| [The parts of an instruction](parts.md) | What follows what |
| [Formats](formats.md) | The eighteen layouts, and the operation codes of each |
| [Map of the first byte](first-byte.md) | What every possible first byte means |
| [Addressing modes](modes.md) | The five bits that choose one, and what they add |
| [Displacements](displacements.md) | Signed numbers of one, two or four bytes |
| [Operands that aren't general](implied-operands.md) | Register lists, options and lengths |
| [A decoding algorithm](decoding.md) | Step by step, with an example |
| [Undefined encodings](undefined.md) | What isn't an instruction, and what the NS32016 does with it |
| [Custom slave instructions](custom-slaves.md) | Format 15, for a coprocessor of your own |

Each [instruction's page](../instructions/index.md) has its own encoding as a diagram, and examples with their bytes.

```{toctree}
:hidden:
parts
formats
first-byte
modes
displacements
implied-operands
decoding
undefined
custom-slaves
```
