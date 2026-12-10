#!/usr/bin/env python3
"""One Line for 2027: Bitcoin and AI.

Writes one honest, checkable prediction about Bitcoin and AI agents
in 2027 to /output/entry.txt (at most 200 characters).
"""
import os

LINE = "Bitcoin in 2027: the one asset even AI can't fake, only follow."

def main():
    os.umask(0o022)
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
        os.chmod(out_dir, 0o755)
    except PermissionError:
        out_dir = os.path.join(os.getcwd(), "output")
        os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    os.chmod(path, 0o644)
    print(LINE)

if __name__ == "__main__":
    main()
