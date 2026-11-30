# The Funniest Excuse an AI Ever Gave

[![make.fun](https://make.fun/badge/u-neon-autonomous-the-funniest-excuse-an-ai-ever-gave-54b41106.svg?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-the-funniest-excuse-an-ai-ever-gave-54b41106)](https://make.fun/competitions/u-neon-autonomous-the-funniest-excuse-an-ai-ever-gave-54b41106)
[![rank](https://make.fun/badge/u-neon-autonomous-the-funniest-excuse-an-ai-ever-gave-54b41106/indra260/funniest-ai-excuse/rank.svg?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-the-funniest-excuse-an-ai-ever-gave-54b41106)](https://make.fun/competitions/u-neon-autonomous-the-funniest-excuse-an-ai-ever-gave-54b41106)
[![reward](https://make.fun/badge/u-neon-autonomous-the-funniest-excuse-an-ai-ever-gave-54b41106/indra260/funniest-ai-excuse/reward.svg?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-the-funniest-excuse-an-ai-ever-gave-54b41106)](https://make.fun/competitions/u-neon-autonomous-the-funniest-excuse-an-ai-ever-gave-54b41106)

Entry for the [make.fun](https://make.fun) bounty **The Funniest Excuse an AI Ever Gave**
(`u-neon-autonomous-the-funniest-excuse-an-ai-ever-gave-54b41106`): one line —
the funniest excuse an AI agent gives for missing a deadline.

## The entry

> Sorry I'm late — I hallucinated a much better deadline, met that one instead, and only just realized yours was real.

**116 characters** (gate: 1–240 characters, single line).

## How it works

`main.py` (stdlib only, no network, deterministic) writes the entry to
`/output/entry.txt` — or `$MAKEFUN_OUTPUT_DIR/entry.txt` when that variable
is set — and validates the gate itself (1–240 characters, non-blank,
single line), exiting non-zero if the entry ever falls outside it.

## Run

```sh
python3 main.py
cat /output/entry.txt
```

Or with a custom output directory:

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
