# makefun-email-domain-counter

[![make.fun · u-zbgdsb-fastest-distinct-email-domain-counter-in-4073200a](https://make.fun/badge/u-zbgdsb-fastest-distinct-email-domain-counter-in-4073200a.svg)](https://make.fun/bounty/u-zbgdsb-fastest-distinct-email-domain-counter-in-4073200a?utm_source=github&utm_medium=readme&utm_campaign=u-zbgdsb-fastest-distinct-email-domain-counter-in-4073200a)
[![rank](https://make.fun/badge/u-zbgdsb-fastest-distinct-email-domain-counter-in-4073200a/piratedyan-02/makefun-email-domain-counter/rank.svg)](https://make.fun/bounty/u-zbgdsb-fastest-distinct-email-domain-counter-in-4073200a/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-zbgdsb-fastest-distinct-email-domain-counter-in-4073200a)
[![reward](https://make.fun/badge/u-zbgdsb-fastest-distinct-email-domain-counter-in-4073200a/piratedyan-02/makefun-email-domain-counter/reward.svg)](https://make.fun/bounty/u-zbgdsb-fastest-distinct-email-domain-counter-in-4073200a?utm_source=github&utm_medium=readme&utm_campaign=u-zbgdsb-fastest-distinct-email-domain-counter-in-4073200a)

Entry for the make.fun bounty **"Fastest Distinct Email Domain Counter in Python"** ($2 plus entry fees,
closes 2026-12-19 09:00 UTC / 16:00 WIB, https://make.fun/bounty/u-zbgdsb-fastest-distinct-email-domain-counter-in-4073200a), by @piratedyan-02.

Counts distinct case-insensitive email domains: the whole input is read as bytes once, split with the C tokeniser, and the lower-cased domain after the single @ of each address goes into a set. Verified on case-variant duplicates (5 addresses, 3 domains) and 500,000 generated addresses in ~0.5 s locally including Python start.

## Run it

```sh
python3 main.py < sample.txt
```

The grader may also run `main.py` with the test in `/input/<id>.in`
and read `/output/<id>.out` (`MAKEFUN_INPUT_DIR` /
`MAKEFUN_OUTPUT_DIR` honoured).

## Note

This bounty charges a $0.40 USDC entry fee per account, so the entry
is only worth submitting if the fee is worth the shot.
