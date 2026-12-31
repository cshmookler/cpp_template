import os
import shutil
import subprocess


def read_first_line(path: str) -> str:
    with open(path, "r") as file:
        return file.readline().strip()


def write(path: str, content: str) -> None:
    with open(path, "w") as file:
        file.write(content)


if __name__ == "__main__":
    os.chdir(os.path.dirname(__file__))

    remote = read_first_line("remote.txt")
    branch = read_first_line("branch.txt")
    revision = read_first_line("revision.txt")

    shutil.rmtree("template", ignore_errors=True)
    subprocess.run(["git", "clone", "--branch", branch, remote, "template"], check=True)

    os.chdir("template")
    result = subprocess.run(["git", "diff", "--exit-code", revision, branch])
    if result.returncode == 0:
        print("Diff is empty... Nothing to do.")
