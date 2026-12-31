import os
import subprocess
import sys

from diff import read_first_line, write

if __name__ == "__main__":
    os.chdir(os.path.dirname(__file__))

    if not os.path.exists("template"):
        print("Run the diff.py script first to see what has changed.", file=sys.stderr)
        sys.exit(1)

    remote = read_first_line("remote.txt")
    branch = read_first_line("branch.txt")
    old_revision = read_first_line("revision.txt")

    os.chdir("template")
    new_revision = subprocess.run(
        ["git", "rev-parse", branch], check=True, capture_output=True, text=True
    ).stdout.strip()
    os.chdir("..")

    if new_revision == old_revision:
        print(f"Already up-to-date with {remote}")
    else:
        print(f"{old_revision} -> {new_revision}")
        write("revision.txt", new_revision)
