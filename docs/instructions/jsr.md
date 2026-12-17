# JSR: Jump to subroutine

```{instruction} JSR
```

## Description

`JSR` calls the procedure at the address of its operand. It pushes the address of the next instruction, then jumps {src}`ISR 5-81`. Like `JUMP`, it
can find the procedure through a register or a pointer.

## Examples

```{example} JSR 0(4(SB))
Call the procedure whose address is stored in the module's static variables, at SB + 4.
```

```{example} JSR R3
Call the procedure whose address is in R3.
```

A table of procedures, called by number:

```
        MOVD    table[R0:D], R1
        JSR     R1
        BR      done
table:  .double start, stop     ; absolute addresses
start:  RET     0
stop:   RET     0
done:
```

## Timing

```{timings}
3 jsr-abs | JSR @t_ret | Absolute, and its `RET 0` | 52
3 jsr-rel | JSR 0(R3) | Register relative, and its `RET 0` | 53
7 calls-jsr-register | JSR R6 | Register, and its `RET 0` | –
7 calls-jsr-index | JSR 0(R6)[R5:B] | Scaled index, and its `RET 0` | –
7 calls-jsr-memory | JSR 0(0(SB)) | Memory relative, and its `RET 0` | –
```

National's table counts one transfer too many for `JSR`: an operand, besides the return address {src}`ISR B-7`. We took it for a double
word, which gives figures close to what we measured.

### Cost model

Use 9 clocks for the operation in the [shared model](../timing/cost-model.md), 7 for pushing the return address to an even stack, and 1 for
using memory. Then add the [refill](../timing/cost-model.md#branches) {evidence}`modelled`.

## Uses and pitfalls

- **To a fixed procedure, use `BSR`.** It is quicker and shorter.
- **`JSR TABLE` would run the table.** The operand's address is the target, so a pointer must be loaded first, or
  reached with [memory relative](../addressing-modes/memory-relative.md) mode.
- **It stays in the same [module](../architecture/modules.md).** A pointer to a procedure that may be in another module is a descriptor, for `CXPD`.

## See also

{insn}`BSR`, {insn}`RET`, {insn}`JUMP`, {insn}`CXPD`
