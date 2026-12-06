"""Best One Line of Python — entry program.

Writes the one-liner to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt
for local testing). The one-liner itself is the entry: a single line of
Python that decodes a JWT payload offline, so you never paste a token into
a website again.
"""

import os

ENTRY = "import base64,json,sys;print(json.dumps(json.loads(base64.urlsafe_b64decode((p:=sys.argv[1].split('.')[1])+'='*(-len(p)%4))),indent=2))"

OUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def main():
    # Mirror the sealed gate: 1-500 UTF-8 chars, not only whitespace.
    # Fail loudly here instead of shipping an entry the judge never sees.
    if not (1 <= len(ENTRY.encode("utf-8")) <= 500) or not ENTRY.strip():
        raise SystemExit("entry violates the 1-500 char gate")
    os.makedirs(OUT_DIR, exist_ok=True)
    with open(os.path.join(OUT_DIR, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
