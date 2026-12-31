import os
import sys

from diff import read, write, get_branch, get_revision

if __name__ == "__main__":
    os.chdir(os.path.dirname(__file__))

    if not os.path.exists("template"):
        print("Run the diff.py script first to see what has changed.", file=sys.stderr)
        sys.exit(1)

    remote = read("remote.txt")
    old_revision = read("revision.txt")

    os.chdir("template")
    branch = get_branch(old_revision)
    new_revision = get_revision(branch)
    os.chdir("..")

    if new_revision == old_revision:
        print(f"Already up-to-date with {branch} at {remote}")
    else:
        print(f"{old_revision} -> {new_revision}")
        write("revision.txt", new_revision)
