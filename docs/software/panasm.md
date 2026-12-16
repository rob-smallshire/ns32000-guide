# panasm

`panasm` is a modern assembler for the NS32000, written alongside this guide. It runs on any computer with Python. Every example here was assembled with it.

```text
$ panasm asm hello.s --disc hello.adl --boot
hello.s: 21 bytes at H'1000, exec H'1000; wrote hello, hello.inf, hello.adl
```

- **It speaks National's language,** as this guide does.
- **It knows every instruction** of the processors, FPUs and MMUs. `--cpu` chooses a chip, and refuses what that chip hasn't got.
- **It explains mistakes,** with the line, the rule and often a remedy.
- **It writes disc images** that start on an Acorn 32016, or in an emulator of one.
- **Displacements are as short as possible.** It never replaces one instruction with another.

## Options that matter most

| Option | Does |
|---|---|
| `--cpu 32cg16` | Chooses the chip |
| `-l FILE` | Writes a listing with addresses and bytes |
| `--load 0x1000` | Sets the load address, if the source doesn't |
| `--disc FILE --boot` | Makes an ADFS disc image that starts the program |

## Differences from National's assemblers

- Symbols may have any length, and all of it counts.
- Directives that lay out modules, such as `.module` and `.import`, aren't there yet. It makes one program, and not object files.
- The conditions `UF`, `UT` and the extra forms of {insn}`Scondi` have names.

## Getting it

```sh
uv tool install panasm
```

or `pip install panasm`. It needs Python 3.12 or later.

- [Its documentation](https://rob-smallshire.github.io/panasm/) describes the whole language and every option.
- [Its source](https://github.com/rob-smallshire/panasm) is under the MIT licence.

## See also

[Your first program](../guide/first-program.md), [Assembly languages](dialects.md)
