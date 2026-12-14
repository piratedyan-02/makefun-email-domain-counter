"""Fastest Distinct Email Domain Counter in Python.

Reads /input/<id>.in (MAKEFUN_INPUT_DIR / MAKEFUN_OUTPUT_DIR
honoured; stdin/stdout when there is no input file): the first line
holds N, each of the next N lines holds one email address with a
non-empty local part, one @, and a domain of letters, digits,
hyphens and dots. Domains are case-insensitive. Writes how many
distinct domains appear, as one line, to /output/<id>.out.

Method: read the whole input as bytes once, split into tokens with
the C splitter, and count distinct lower-cased domains after the
single @ with a set. Working on bytes avoids decode cost; ASCII
lower-casing of the domain is exact for the allowed characters.
Standard library only.
"""

import os
import sys


def solve(data):
    tokens = data.split()
    if not tokens:
        return b"0\n"
    count = int(tokens[0])
    emails = tokens[1:1 + count] if len(tokens) > 1 else []
    if len(emails) < count:  # tolerate a missing count line
        emails = tokens
    domains = {email.split(b"@", 1)[1].lower() for email in emails if b"@" in email}
    return ("%d\n" % len(domains)).encode()


def main():
    input_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    names = []
    if os.path.isdir(input_dir):
        names = sorted(n for n in os.listdir(input_dir) if n.endswith(".in"))
    if names:
        os.makedirs(output_dir, exist_ok=True)
        for name in names:
            with open(os.path.join(input_dir, name), "rb") as fh:
                result = solve(fh.read())
            with open(os.path.join(output_dir, name[:-3] + ".out"), "wb") as fh:
                fh.write(result)
    else:
        sys.stdout.buffer.write(solve(sys.stdin.buffer.read()))


if __name__ == "__main__":
    main()
