import os
import shutil
import subprocess


def read(path: str) -> str:
    with open(path, "r") as file:
        return file.readline().strip()


def write(path: str, content: str) -> None:
    with open(path, "w") as file:
        file.write(content)


def capture(*args: list[str]) -> str:
    return subprocess.run(
        args, check=True, capture_output=True, text=True
    ).stdout.strip()


def get_branch(revision: str) -> str:
    return capture("git", "branch", "--all", "--contains", revision)


def get_revision(branch: str) -> str:
    return capture("git", "rev-parse", branch)


if __name__ == "__main__":
    os.chdir(os.path.dirname(__file__))

    remote = read("remote.txt")
    revision = read("revision.txt")

    shutil.rmtree("template", ignore_errors=True)
    subprocess.run(["git", "clone", remote, "template"], check=True)

    os.chdir("template")
    branch = get_branch(revision)
    result = subprocess.run(["git", "diff", revision, branch])
    if result.returncode == 0:
        print("Diff is empty... Nothing to do.")
