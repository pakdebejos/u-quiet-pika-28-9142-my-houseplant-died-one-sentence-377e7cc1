"""Back Sunday: one-line entry for make.fun.

The program writes exactly one line - a petty houseplant excuse: died day nine while the neighbour watered the plastic plant - to entry.txt in the
output directory (MAKEFUN_OUTPUT_DIR locally, /output in the grader). The line is a fixed constant with no trailing newline, so both of the grader's runs
write byte-identical output: 161 UTF-8 characters, inside the 1-200 gate.
"""
import os

LINE = "I survived your holiday fine; I died on day nine, still reading your 'back Sunday!' note, while your trusted neighbour carefully watered the plastic plant twice."

def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)  # no trailing newline: both grader runs byte-identical

if __name__ == "__main__":
    main()
