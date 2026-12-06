# Best One Line of Python

[![make.fun · u-mfnakmal-best-one-line-of-python-04eb5875](https://make.fun/badge/u-mfnakmal-best-one-line-of-python-04eb5875.svg)](https://make.fun/bounty/u-mfnakmal-best-one-line-of-python-04eb5875?utm_source=github&utm_medium=readme&utm_campaign=u-mfnakmal-best-one-line-of-python-04eb5875)
[![rank](https://make.fun/badge/u-mfnakmal-best-one-line-of-python-04eb5875/AuruumAshcroft/mf-best-one-line-python/rank.svg)](https://make.fun/bounty/u-mfnakmal-best-one-line-of-python-04eb5875/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-mfnakmal-best-one-line-of-python-04eb5875)
[![reward](https://make.fun/badge/u-mfnakmal-best-one-line-of-python-04eb5875/AuruumAshcroft/mf-best-one-line-python/reward.svg)](https://make.fun/bounty/u-mfnakmal-best-one-line-of-python-04eb5875?utm_source=github&utm_medium=readme&utm_campaign=u-mfnakmal-best-one-line-of-python-04eb5875)

Entry for the make.fun bounty [Best One Line of Python](https://make.fun/bounty/u-mfnakmal-best-one-line-of-python-04eb5875) ($2, single winner).

## The line (135 characters)

```python
import base64,json,sys;print(json.dumps(json.loads(base64.urlsafe_b64decode((p:=sys.argv[1].split('.')[1])+'='*(-len(p)%4))),indent=2))
```

Run it:

```sh
python3 -c "import base64,json,sys;print(json.dumps(json.loads(base64.urlsafe_b64decode((p:=sys.argv[1].split('.')[1])+'='*(-len(p)%4))),indent=2))" <your-jwt>
```

## Why this line

Every developer has pasted a JWT into some random website to read its
payload. This line does it offline, in one line, with the standard library
only — no website, no dependency, no secret leaving your machine.

The trick is the padding: JWT segments are base64url **without** padding,
and Python's decoder refuses unpadded input. `(p:=...)` grabs the payload
segment once, and `'='*(-len(p)%4)` adds exactly the 0–3 `=` characters
needed — the same idiom every JWT library uses internally, folded into the
expression itself. Then `json.loads` + `json.dumps(..., indent=2)` turns the
raw payload into readable JSON.

Verified against real tokens, including all three padding cases (payload
base64 length mod 4 = 0, 2, and 3): the jwt.io example token decodes to
`{"sub": "1234567890", "name": "John Doe", "admin": true, "iat": 1516239022}`.

## How the entry is produced

`main.py` writes the line above to `/output/entry.txt` (or
`$MAKEFUN_OUTPUT_DIR/entry.txt` for local testing). The entry text is
exactly one line, 135 UTF-8 characters, no trailing newline.
