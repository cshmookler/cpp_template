from dataclasses import dataclass
import inspect
import os
from os.path import exists, join
import re
import shutil
import subprocess


def make() -> str:
    this_dir: str = os.path.dirname(__file__)
    os.chdir(this_dir)

    test_name = inspect.currentframe().f_back.f_code.co_name
    test_path = join(".tests", test_name)

    shutil.rmtree(test_path, ignore_errors=True)
    os.makedirs(test_path, exist_ok=True)

    for entry in os.listdir():
        if entry in [".mypy_cache", ".pytest_cache", "__pycache__", ".tests"]:
            continue
        if os.path.isdir(entry):
            shutil.copytree(entry, join(test_path, entry))
        else:
            shutil.copyfile(entry, join(test_path, entry))

    return test_path


@dataclass
class Pattern:
    pattern: str
    repl: str
    expect: int = 1


def sub(path: str, patterns: list[Pattern]) -> None:
    with open(path, "r") as file:
        text = file.read()
    for pattern in patterns:
        text, actual = re.subn(
            pattern.pattern,
            pattern.repl,
            text,
            count=pattern.expect,
            flags=re.MULTILINE,
        )
        if actual != pattern.expect:
            raise ValueError(
                f"Expected {pattern.expect} matches but matched {actual} times\n"
            )
    with open(path, "w") as file:
        file.write(text)


def template_config(test_path: str, key: str, value: str) -> None:
    sub(
        join(test_path, "template_config.ini"),
        [Pattern(pattern=rf"^({key}) = .*$", repl=rf"\1 = {value}")],
    )


def configure(test_path: str) -> None:
    os.chdir(test_path)
    subprocess.run(["python", "configure.py"], check=True)
    subprocess.run(["meson", "setup", "build"], check=True)
    subprocess.run(["ninja", "-C", "build"], check=True)


def test_default() -> None:
    test_path = make()
    configure(test_path)


def test_application() -> None:
    test_path = make()
    template_config(test_path, "project_type", "application")
    configure(test_path)


def test_application_no_license() -> None:
    test_path = make()
    template_config(test_path, "project_type", "application")
    template_config(test_path, "license", "")
    configure(test_path)
    assert not exists(join(test_path, "LICENSE"))


def test_application_no_version_header() -> None:
    test_path = make()
    template_config(test_path, "project_type", "application")
    template_config(test_path, "version_header", "false")
    configure(test_path)


def test_library() -> None:
    test_path = make()
    template_config(test_path, "project_type", "library")
    configure(test_path)


def test_library_no_license() -> None:
    test_path = make()
    template_config(test_path, "project_type", "library")
    template_config(test_path, "license", "")
    configure(test_path)
    assert not exists(join(test_path, "LICENSE"))


def test_library_no_version_header() -> None:
    test_path = make()
    template_config(test_path, "project_type", "library")
    template_config(test_path, "version_header", "false")
    configure(test_path)
