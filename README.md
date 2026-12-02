# Sell Sunscreen to a Vampire

[![make.fun](https://make.fun/badge/u-azazex-sell-sunscreen-to-a-vampire-77171bae.svg)](https://make.fun/bounty/u-azazex-sell-sunscreen-to-a-vampire-77171bae)

One line that sells sunscreen to a vampire, for the [make.fun bounty "Sell Sunscreen to a Vampire"](https://make.fun/bounty/u-azazex-sell-sunscreen-to-a-vampire-77171bae) ($2, 10 places).

## The line

> One coat of SPF 100 and this vampire walks his daughter down the aisle at her noon wedding — then stays for the first dance, the cake, and his first sunset in four hundred years.

## How it works

`main.py` (Python 3.13, standard library only) reads the line from `entry.txt` in the repository root, validates it (UTF-8, 1–199 characters, not whitespace-only, exactly one line) and writes it byte-for-byte to `$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output/entry.txt`), where the gate reads it.

Run locally:

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

## License

MIT
