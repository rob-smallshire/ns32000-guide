# Disassembling an old program

## Find where it starts

| Kind of file | Start |
|---|---|
| Program for [Pandora](../systems/pandora.md) | The execution address in the disc's catalogue |
| Acorn language | The address after its copyright message |
| ROM | Address 0, after a reset |
| [Acorn object file](object-formats.md) | The `$GO$` symbol, or command 16 |

## Follow the code

Instructions are from 1 to 25 bytes long, and look like nothing in particular. So don't start at the top and go on to the end: you will run into tables and text. Start at a known address, and follow every branch and call.

Stop at {insn}`RET`, {insn}`RXP`, {insn}`RETT`, {insn}`RETI`, {insn}`BR` and {insn}`JUMP`. What comes after them may be data.

**Three things need a person:**

- {insn}`CASEi` jumps through a table. Its size is usually tested just before, by {insn}`CHECKi` or a comparison.
- {insn}`JUMP`, {insn}`JSR` and {insn}`CXPD` through a register or variable could go anywhere.
- {insn}`SVC` may be followed by a byte or more of data. In Pandora's calls, always: the number. After `OS_INLINE` comes a whole string.

## Find the modules

If the program uses {insn}`CXP`, find the [module table](../architecture/modules.md). Each descriptor gives you a static base, a link table and the start of the code. Then `EXT(n)` can be given a name, and every descriptor
in a link table is the start of a procedure.

## Check your work

- **Assemble it again.** The bytes should be the same. If not, the program may have a displacement that is longer than necessary. Write its length: `BR x:W`.
- **Look for nonsense.** Undefined encodings, or a branch into the middle of an instruction, mean that you are reading data.
- **The length of a constant** is the commonest fault in a new disassembler. See [A decoding algorithm](../encoding/decoding.md).

## Signs of text and tables

| Bytes | Likely |
|---|---|
| `20` to `7E` only | Text |
| `82` with a byte of registers | {insn}`ENTER`, the start of a procedure |
| `92` … `12 00` or `32 00` | {insn}`EXIT` and a return |
| Four-byte numbers that all have the same high half | A table of addresses or descriptors |
| `A2` in long runs | {insn}`NOP`, filling space |

## Tools

| Tool | Notes |
|---|---|
| [n32dis](https://github.com/fesh0r/n32dis) | For Acorn's programs. Follows code, names Pandora's calls, and reads Acorn's object files |
| GNU objdump | Old versions of binutils, up to 2.17 at least |

## See also

[Recognising compiled code](compiled-code.md), [Encoding](../encoding/index.md), [Pandora and Panos](../systems/pandora.md), [Implied operands](../encoding/implied-operands.md)
