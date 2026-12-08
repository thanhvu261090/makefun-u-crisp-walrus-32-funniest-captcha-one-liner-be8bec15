"""Funniest CAPTCHA One-Liner entry.

Writes a single line — the CAPTCHA challenge speaking to the human
trying to prove they are not a robot — to entry.txt in the output
directory given by MAKEFUN_OUTPUT_DIR (default /output), and prints it.
Standard library only.
"""

import os


def main():
    line = (
        "Congratulations \u2014 you found every bicycle. "
        "A robot would have done it in 0.4 seconds, "
        "so welcome, probably-human. I remain suspicious."
    )
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(line + "\n")
    print(line)


if __name__ == "__main__":
    main()
