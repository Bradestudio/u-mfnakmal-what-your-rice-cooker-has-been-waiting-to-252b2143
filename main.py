"""Rice cooker one-liner for make.fun.

The cooker speaks after six years on the counter: its owner keeps lifting
the lid mid-steam, as if the rice were hiding something. One line, 121 chars.
"""

import os

LINE = "In six years you have lifted my lid mid-steam four thousand times, and the rice has never once been doing what you hoped."

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)

if __name__ == "__main__":
    main()
