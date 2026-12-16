import os

ENTRY = "Today's plan: low stakes, warm socks, no villains. Brush like it's a big deal anyway."

def main():
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    if os.path.isdir(env_dir) and os.access(env_dir, os.W_OK):
        out_dir = env_dir
    else:
        out_dir = os.path.dirname(os.path.abspath(__file__))

    target = os.path.join(out_dir, "entry.txt")
    tmp = target + ".tmp"

    with open(tmp, "w") as f:
        f.write(ENTRY + "\n")

    os.chmod(tmp, 0o644)
    os.replace(tmp, target)
    print(ENTRY)

if __name__ == "__main__":
    main()
