"""Balanced brackets checker.

Reads the single /input/<id>.in file and writes /output/<id>.out with one
lowercase true/false verdict per input line.

Only the six ASCII bracket bytes count, wherever they appear (inside quotes,
after backslashes, in comments, beside look-alike Unicode characters, ...).
Every other byte is ignored.  Working on raw bytes is exact here: the file
is valid UTF-8 and no multi-byte UTF-8 sequence contains an ASCII byte, so
BOMs, NULs, emoji and other scripts can never be mistaken for a bracket or
for the LF (0x0A) that ends a line.  Lines end at LF only; no other
separator (VT, FF, U+0085, U+2028, ...) splits a line.
"""

import os
import re

_PAIR = re.compile(rb"\(\)|\[\]|\{\}")

# EXPECTED[c] is the closing byte that opener c requires, or 0 if c is a
# closing bracket.
EXPECTED = [0] * 256
EXPECTED[ord("(")] = ord(")")
EXPECTED[ord("[")] = ord("]")
EXPECTED[ord("{")] = ord("}")

# bytes.translate table deleting every byte except the six brackets and LF.
# This shrinks the input in C before the Python-level scan, so long lines of
# prose/code cost almost nothing, while LF bytes are kept so the number of
# lines (including empty first/last lines) is preserved exactly.
_KEEP = b"()[]{}" + b"\n"
_DELETE = bytes(b for b in range(256) if b not in _KEEP)


def verdict(line):
    """True iff the bracket bytes in `line` are balanced and nested."""
    if len(line) % 2:
        return False
    if len(line) > 64:
        # Fast paths for long lines, both in C.  Each kind must open as
        # often as it closes, and deleting adjacent matched pairs never
        # changes whether a line is balanced (a non-empty balanced line
        # always contains such a pair).  Pair deletion is abandoned as
        # soon as a round barely shrinks the line -- deep nests -- and
        # the stack below finishes the reduced line.
        if (line.count(b"(") != line.count(b")")
                or line.count(b"[") != line.count(b"]")
                or line.count(b"{") != line.count(b"}")):
            return False
        for _ in range(32):
            reduced = _PAIR.sub(b"", line)
            if not reduced:
                return True
            if reduced == line:
                return False
            shrank_little = len(reduced) > len(line) * 9 // 10
            line = reduced
            if shrank_little or len(line) <= 64:
                break
    expected = EXPECTED
    stack = bytearray()
    append = stack.append
    pop = stack.pop
    for c in line:
        e = expected[c]
        if e:
            append(e)
        elif stack and stack[-1] == c:
            pop()
        else:
            return False
    return not stack


def solve(data):
    """Return the output bytes for the whole input file content `data`."""
    if not data:
        return b""
    filtered = data.translate(None, _DELETE)
    lines = filtered.split(b"\n")
    if data.endswith(b"\n"):
        # The LF ending the last line leaves one empty tail piece that is
        # not a line.  (A genuinely empty last line ends in two LFs and
        # still leaves its own empty piece before this tail.)
        lines.pop()
    out = []
    append = out.append
    cache = {}
    for line in lines:
        if not line:
            append(b"true\n")
        elif len(line) <= 12:
            # Short lines repeat a lot (e.g. every short bracket string,
            # with and without other characters around it).
            v = cache.get(line)
            if v is None:
                v = b"true\n" if verdict(line) else b"false\n"
                if len(cache) < 200000:
                    cache[line] = v
            append(v)
        else:
            append(b"true\n" if verdict(line) else b"false\n")
    return b"".join(out)


def main(in_dir="/input", out_dir="/output"):
    names = [n for n in os.listdir(in_dir) if n.endswith(".in")]
    name = names[0]
    with open(os.path.join(in_dir, name), "rb") as f:
        data = f.read()
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, name[:-3] + ".out"), "wb") as f:
        f.write(solve(data))


if __name__ == "__main__":
    main()
