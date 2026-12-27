# Notes

Competition: u-hazel-marten-61-8892-first-to-pass-balanced-b4e41ffc
("First to pass: balanced brackets checker", $2, deadline 2026-12-30T09:00Z).
First entry to pass all 12 hidden tests wins; byte-exact output.

## Spec points that matter

- Program at repo root: `main.py` (Python 3.13) OR `main.ts`; only one.
  Reads the only `/input/<id>.in`, writes `/output/<id>.out`, no args,
  empty stdin, stdout ignored (but >1 MiB of it fails). Exit 0 required.
- Lines end at LF only. Trailing LF ends the last line; an empty last line
  means the file ends in two LFs. No CR anywhere. VT/FF/U+0085/U+2028/
  U+2029 are ordinary in-line characters (so no `splitlines`).
- Only `()[]{}` count, wherever they stand: inside quotes, after a
  backslash, in comments/tags. Angle brackets, fullwidth/ornamental
  look-alikes and `&#40;` are ignored. BOM, NUL, emoji, many scripts occur.
- Balanced = every opener closed by its kind later on the same line, in
  reverse order. Empty / bracket-free lines are `true`.
- Output: lowercase `true`/`false` + LF per input line, byte for byte.
- Bounds: 500,000 lines, 12,000,000 bytes/file, 1,000,000 bytes/line,
  40,000 brackets/line, depth up to 10,800. Time: 10 s for most-lines /
  deep / largest, 3 s otherwise. No entry fee (kit has no entry_fee).

## Approach

Raw bytes throughout: no multi-byte UTF-8 sequence contains an ASCII byte,
so brackets and LF are found exactly and BOM/NUL/Unicode can never alias.
`bytes.translate` deletes every byte except the six brackets and LF in C,
preserving line count (including empty first/last lines); split on LF and
drop the one tail piece left by the final LF. Each line is checked with an
explicit bytearray stack (no recursion, depth-proof), an odd-length reject,
a cache for short (<=12 bracket) lines which repeat heavily, and for long
lines C-speed count equality plus adjacent-matched-pair deletion with a
shrink guard (abandoned on deep nests, where the stack takes over).

## Tests (local, 2026-12-27)

- All 5 public examples byte-exact: ex1, ex2, ex3-corners (59 lines),
  p1-practice (7,019 lines, 4.7 MB, ~0.04-0.15 s), p2-lines (500,000
  lines, ~0.25-0.49 s).
- Exhaustive: every bracket string of length 0-8 (2,015,539) vs a naive
  stack implementation. 3,000 random/mutated long lines (65-4,000
  brackets, exercising the fast paths) vs naive.
- Edges: empty file, only LFs, blank/space lines, quotes, backslash
  non-escapes, comments, angle brackets, `&#40;`, fullwidth brackets,
  U+2028/U+2029/VT/FF/U+0085 not splitting lines, BOM, NUL, crossing
  `([)]`, empty first/last lines.
- Stress: depth 10,800 nest (and one-fault variant), seven ~1M-byte lines
  plus 40,000-bracket lines (~9.4 MB, 0.38 s), and a theoretical worst
  12 MB of nothing but brackets in 40,000-bracket lines (pairs 1.15 s,
  deep 1.29 s, mixed 1.36 s locally; limit 10 s).
- End-to-end `main(in_dir, out_dir)` file naming `<id>.in` -> `<id>.out`.
