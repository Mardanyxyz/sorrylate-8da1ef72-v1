# My Full Attention Went to a Loose Thread

[![License: MIT](https://img.shields.io/github/license/Mardanyxyz/sorrylate-8da1ef72-v1)](https://github.com/Mardanyxyz/sorrylate-8da1ef72-v1/blob/main/LICENSE)
[![Last commit](https://img.shields.io/github/last-commit/Mardanyxyz/sorrylate-8da1ef72-v1)](https://github.com/Mardanyxyz/sorrylate-8da1ef72-v1/commits/main)
[![Repo size](https://img.shields.io/github/repo-size/Mardanyxyz/sorrylate-8da1ef72-v1)](https://github.com/Mardanyxyz/sorrylate-8da1ef72-v1)
[![Python](https://img.shields.io/badge/python-3-stdlib-blue)](https://www.python.org/)

A one-line excuse for replying late, built for the make.fun bounty
[Sorry I'm Late: the one-line excuse contest](https://make.fun/bounty/u-quiet-lynx-90-1758-sorry-i-m-late-the-one-line-8da1ef72).

> Sorry, I saved your message for my full attention, then gave my full
> attention to a loose thread on my sleeve for twenty minutes.

## Run

```bash
OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```

`main.py` uses only the Python standard library. It writes the line
(129 characters, inside the 1-160 gate) to `$OUTPUT_DIR/entry.txt`,
or `/output/entry.txt` when `OUTPUT_DIR` is unset, with mode `0644`,
after asserting the gate: single line, not only whitespace, no links
or handles, valid UTF-8.

## License

MIT — see [LICENSE](LICENSE).
