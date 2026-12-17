"""Just One More Dependency — writes the entry's single line.

Refined wording: digits make the 3-lines-vs-9-years contrast land in one
read, and trimming "the function myself" / "already" keeps the final beat,
"cried through", as the clean last word of the joke.
"""

import os

LINE = "I can write the 3 lines; I can't write the 9 years of edge cases its maintainer cried through."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
