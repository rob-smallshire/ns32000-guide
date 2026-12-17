# ADJSP*i*: Adjust stack pointer

```{instruction} ADJSPi
```

## Description

`ADJSPi` subtracts a number from the stack pointer. So a positive number makes room on the stack, and a negative one discards what is there
{src}`ISR 5-23`.

All of SP changes, whatever the length. A byte or word is extended as a signed number first.

## Examples

```{example} ADJSPB 16
:values: |
:  SP | H'00001010 | H'00001000
Make room for 16 bytes.
```

```{example} ADJSPB -8
:values: |
:  SP | H'00001000 | H'00001008
Discard two double words, such as the arguments of a call that has returned.
```

```{example} ADJSPD -4(FP)
Make room for as many bytes as a local variable says.
```

## Timing

```{timings}
7 system-adjspb-i | ADJSPB 0 | Immediate | 10
7 system-adjspd-r | ADJSPD R5 | Register
7 system-adjspd-m | ADJSPD 4(R3) | Double word in memory
```

### Cost model

Use the [shared model](../timing/cost-model.md), with these clocks for the operation {evidence}`modelled`:

```{model-clocks}
ADJSPi.immediate | Immediate
ADJSPi.register | Register
ADJSPi | Memory
```

## Uses and pitfalls

- **The sign is the opposite of what the name suggests.** "Adjust by 8" lowers SP by 8.
- **Use the shortest suffix that holds the number.** `ADJSPB 16` takes three bytes, and `ADJSPD 16` takes six.
- **Keep SP a multiple of 4,** or at least even.
- **Don't write to the new space before claiming it.** An interrupt uses the memory below SP.
- **It adjusts whichever stack is in use,** SP0 or SP1, as {flag}`S` says.

## See also

{insn}`ENTER`, {insn}`RET`, {insn}`LPRi`, [Top of stack](../addressing-modes/top-of-stack.md), [Procedures](../guide/procedures.md)
