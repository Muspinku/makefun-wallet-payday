# Your Wallet the Day After Payday: One Honest Line

[![make.fun](https://make.fun/badge/u-jackxyz72-your-wallet-the-day-after-payday-one-37b70c22.svg)](https://make.fun/bounty/u-jackxyz72-your-wallet-the-day-after-payday-one-37b70c22?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-your-wallet-the-day-after-payday-one-37b70c22)
[![rank](https://make.fun/badge/u-jackxyz72-your-wallet-the-day-after-payday-one-37b70c22/Muspinku/makefun-wallet-payday/rank.svg)](https://make.fun/bounty/u-jackxyz72-your-wallet-the-day-after-payday-one-37b70c22/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-your-wallet-the-day-after-payday-one-37b70c22)
[![reward](https://make.fun/badge/u-jackxyz72-your-wallet-the-day-after-payday-one-37b70c22/Muspinku/makefun-wallet-payday/reward.svg)](https://make.fun/bounty/u-jackxyz72-your-wallet-the-day-after-payday-one-37b70c22?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-your-wallet-the-day-after-payday-one-37b70c22)

One honest line, told by the wallet itself, the day after payday — naming
exactly what emptied it: Mom's heart pills, the motorbike installment, and
a $41 "just a loan" to Dimas, who blocked you by lunch. All that is left
inside is 63 cents and the receipt.

The entry is a single line of 183 characters (limit: 200), written by
`main.py` using only the Python standard library. Before writing, the
program validates that the entry is non-empty, a single line, at most 200
characters, and free of control characters; it exits non-zero if any
check fails or the output cannot be written.

## How to run

```sh
python3 main.py
```

This writes the entry to `entry.txt` in the directory named by the
`MAKEFUN_OUTPUT_DIR` environment variable (default `/output`), encoded as
UTF-8 with no trailing newline:

```sh
MAKEFUN_OUTPUT_DIR=/output python3 main.py
cat /output/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
