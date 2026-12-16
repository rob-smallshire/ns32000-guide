# FLAG: Trap on flag

```{instruction} FLAG
```

## Description

`FLAG` causes a trap if the {flag}`F` flag is set, and otherwise does nothing {src}`ISR 5-70`. The trap goes to the handler for vector 7.

Put it after an instruction that reports trouble in F. One byte then catches the error.

## Examples

```{example} FLAG
```

Trap if a signed sum overflows, or if an index is out of range:

```
        ADDD    R1, R0
        FLAG
        CHECKD  R2, 0(R3), R0
        FLAG
```

## Timing

```{timings}
- | FLAG | F clear | 6
- | FLAG | F set: to the first instruction of the handler | 77
```

## Uses and pitfalls

- **Use it after `ADDi`, `SUBi`, `NEGi`, `ABSi` and `CHECKi`.** `MULi` and the divisions don't report overflow, so it can't check those.
- **The return address is that of the `FLAG` itself.** F is still set in the saved PSR, so a handler that just returns will trap again.
- **Compilers offer it as an option,** such as Pascal's checking of ranges. Code full of `D2` bytes was probably compiled with checks on.
- **The NS32532 can do this without `FLAG`,** by setting {flag}`V` in the PSR. Then overflow traps of its own accord, as {trap}`OVF`.

## See also

{insn}`CHECKi`, {insn}`ADDi`, {insn}`Bcond`, [Traps and interrupts](../architecture/traps.md)
