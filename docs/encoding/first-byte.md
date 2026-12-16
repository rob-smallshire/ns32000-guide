# Map of the first byte

Find the first hexadecimal digit at the left, and the second at the top.

```{first-byte-map}
```

- **Green:** the byte is the whole basic instruction.
- **Blue and orange:** the byte says which instruction it is. There is a second byte, with the addressing modes.
- **Yellow:** the byte gives only the [format](formats.md), by number. The next two bytes say more.
- **A dash:** [undefined](undefined.md).

Rows repeat for the common instructions in blue, because their top two bits belong to the second operand's addressing mode.

In row 7, the 3 stands for {insn}`JUMP`, {insn}`JSR`, {insn}`CXPD`, {insn}`ADJSPi` and a few others, which the second byte tells apart.

## Patterns worth knowing by eye

| Bytes | Likely |
|---|---|
| `0A` to `EA`, every sixteenth | A branch. The next byte is usually small |
| `02` | A call in the same module, {insn}`BSR` |
| `22` | A call to another module, {insn}`CXP` |
| `12 00` | The end of a procedure, {insn}`RET` |
| `82`, then `92` | {insn}`ENTER` and {insn}`EXIT`, the start and end of one |
| `62`, then `72` | {insn}`SAVE` and {insn}`RESTORE` |
| `A2` | {insn}`NOP`, often repeated to fill space |
| `17`, `57`, `97`, `D7` | {insn}`MOVi` of a double word |
| `5F`, `DF` | {insn}`MOVQi` of a double word. `5F B8` pushes 0 |
| `E2` | A call to the operating system, {insn}`SVC` |

## See also

[Formats](formats.md), [A decoding algorithm](decoding.md), [Undefined encodings](undefined.md)
