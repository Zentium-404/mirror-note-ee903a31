"""Writes this entry's one-line note to entry.txt in the output directory."""

import os

# Holds the exact one-line note submitted to make.fun
ENTRY = "Today's plan: low stakes, warm socks, no villains. Brush like it's a big deal anyway."

def main():
    out_env = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    if os.path.isdir(out_env) and os.access(out_env, os.W_OK):
        out_dir = out_env
    else:
        out_dir = os.path.dirname(os.path.abspath(__file__))

    target = os.path.join(out_dir, "entry.txt")
    tmp = target + ".tmp"

    with open(tmp, "w") as f:
        f.write(ENTRY + "\n")

    os.chmod(tmp, 0o644)
    # Atomically replace the target file so readers always see a complete entry
    os.replace(tmp, target)
    print(ENTRY)

if __name__ == "__main__":
    main()