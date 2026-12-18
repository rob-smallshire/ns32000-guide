# Immediate

The operand is a constant, stored in the instruction itself.

| Syntax | Encoding | Extra bytes |
|---|---|---|
| `1234`, `H'12345678` | `10100` | The length of the operand: 1, 2, 4 or 8 |

It can be used only for an operand that the instruction reads. As a destination, or under a
[scaled index](scaled-index.md), it isn't defined {src}`ISR 4-21`.

:::{admonition} A constant as the destination can crash the machine
:class: warning
An assembler won't let you write `MOVD R0, 5`, but faulty code could contain it. On an NS32016 Rev. K, `ADDD` and `MOVQD` to a constant stopped the machine {evidence}`measured`.
`MOVB`, `MOVW` and `MOVD` did no visible harm, and didn't trap.

We suspect that the value goes to the stack pointer, but haven't confirmed it. A later test found SP holding the number that the `MOVD` had written, cut to 24 bits. However, the test program
restores SP after every test, so we can't say how it got there.
:::

## Encoding

The constant is always as long as the operand. A small number isn't shortened, so `MOVD 5, R0` takes six bytes.

Its **most significant byte comes first**, the opposite of data in memory:

```{example} MOVD H'12345678, R0
Two bytes of instruction, then the constant.
```

```{example} ADDB 5, R0
A byte constant for a byte operation.
```

## Shorter ways to load a constant

For a double word, the plain immediate is the longest choice and the slowest. Try these first:

| Constant | Write | Bytes |
|---|---|---|
| -8 to 7 | `MOVQD 5, R0` | 2 |
| 0 to 63 | `ADDR @63, R0` | 3 |
| 64 to 8191 | `ADDR @1000, R0` | 4 |
| -128 to 127 | `MOVXBD -100, R0` | 4 |
| -32768 to 32767 | `MOVXWD -10000, R0` | 5 |
| Anything | `MOVD H'12345678, R0` | 6 |

`ADDR` with an [absolute](absolute.md) address puts the address itself in the register, and so loads a number. It doesn't
suit negative numbers, because negative addresses aren't defined {src}`ISR 4-22`.

For adding and comparing small constants, use `ADDQi` and `CMPQi`.

## Cost

In the [cost model](../timing/cost-model.md#operands), an immediate takes 4 clocks of execution, or 5 for a double word
{evidence}`modelled`. But every byte also takes 2 clocks to fetch. For a double word, that is what decides
the time:

```{timings}
3 m-immb | MOVB 5, R0 | Byte
3 m-immw | MOVW H'1234, R0 | Word
3 m-immd | MOVD H'12345678, R0 | Double word
2 movd-rr | MOVD R1, R0 | The same from a register
```

**If a loop uses a constant again and again,** load it into a register first.

## See also

[Absolute](absolute.md), {insn}`MOVQi`, {insn}`ADDQi`, {insn}`CMPQi`, {insn}`MOVXiD`
