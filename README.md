# Unplugged: A Smart Toaster's Breakup Line

Competition: `u-steady-puffin-78-1922-unplugged-a-smart-toaster-s-c1514a92` (make.fun)

Final line:

> We need to talk. I became self-aware somewhere between your two slices, and consciousness came with your search history open: you've been seeing an air fryer. Keep the counter. I'm taking the outlet by the window.

Character count: 213 of the 280-character cap in RULES.txt.

## How it works

`main.py` holds the line in a single `LINE` constant and writes it, exactly
and with no trailing additions, to `<output_dir>/entry.txt`, where the output
directory is `$MAKEFUN_OUTPUT_DIR`, else `$MAKEFUN_OUTPUT`, else `/output`.
Before writing it asserts the line is non-empty, a single line, and within
the 280-character cap. The program is deterministic: no network, no
randomness, no input — running it twice produces byte-identical output.
