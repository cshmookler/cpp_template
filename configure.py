"""Configure this template project"""

from configparser import RawConfigParser
from dataclasses import dataclass
import os
from os.path import dirname, join
import shutil
import subprocess
import time
from typing import Callable, Dict

from jinja2 import Environment, FileSystemLoader


class TemplateConfigurer:
    """Uses Jinja to render template files in the same directory as this script"""

    def __init__(self, path: str, config: Dict[str, str]):
        self.env = Environment(
            loader=FileSystemLoader(searchpath=path),
            trim_blocks=True,
            lstrip_blocks=True,
            autoescape=False,
        )
        self.config = config

    def configure(self, path: str) -> None:
        """Uses Jinja to render a template file and replace the original on the filesystem"""

        template = self.env.get_template(path)
        with open(path, "w") as configured:
            configured.write(template.render(self.config))

    def unpack(self, path: str) -> None:
        """Configure all files in a directory and move them to the working directory"""

        for dirpath, _, filenames in os.walk(path):
            for filename in filenames:
                self.configure(join(dirpath, filename))

        for entry in os.listdir(path):
            shutil.move(join(path, entry), entry)
        shutil.rmtree(path)


@dataclass
class ConfigInfo:
    """Information relating to a specific configuration."""

    default: str = ""
    constraint: Callable[[str], bool] = lambda s: bool(s)


def capture_stdout(*args: list[str]) -> str:
    """Execute a command and return the text written to stdout."""

    return subprocess.run(
        args, check=True, capture_output=True, text=True
    ).stdout.strip()


def get_config() -> Dict[str, str]:
    """Retrieve configuration information"""

    # Read the configuration file.
    parser = RawConfigParser()
    parser.read("template_config.ini")
    parsed_config = parser["template_config"]

    # Expected config entries
    expected_configs: Dict[str, ConfigInfo] = {
        "project_name": ConfigInfo(constraint=lambda s: s.isidentifier()),
        "namespace": ConfigInfo(constraint=lambda s: s.isidentifier()),
        "description": ConfigInfo(),
        "project_type": ConfigInfo(
            constraint=lambda s: s in ["application", "library"]
        ),
        "cpp_std": ConfigInfo(),
        "author": ConfigInfo(),
        "license": ConfigInfo(
            constraint=lambda spdx_id: not spdx_id
            or os.path.isfile(os.path.join("licenses", f"{spdx_id}.license"))
        ),
        "git_url": ConfigInfo(),
        "version_header": ConfigInfo(constraint=lambda s: s in ["true", "false"]),
        "current_year": ConfigInfo(default=str(time.localtime().tm_year)),
        "template_remote": ConfigInfo(
            default=capture_stdout("git", "remote", "get-url", "origin")
        ),
        "template_branch": ConfigInfo(
            default=capture_stdout("git", "branch", "--show-current")
        ),
        "template_revision": ConfigInfo(
            default=capture_stdout("git", "rev-parse", "HEAD")
        ),
    }

    # Verify that the given values meet their cooresponding constraints.
    config: Dict[str, str] = {}
    for key, value in expected_configs.items():
        try:
            parsed_value: str = parsed_config[key]
        except KeyError:
            parsed_value = value.default

        if not value.constraint(parsed_value):
            config[key] = value.default
            raise RuntimeError(
                "Invalid option '" + parsed_value + "' for '" + key + "'."
            )

        config[key] = parsed_value

    # Config entries that are not configurable from the INI file.
    config["version_command"] = (
        "'sh', '-c', 'git describe --tags --abbrev=7 || printf 0'"
    )
    config["version_command_no_abbrev"] = (
        "'sh', '-c', 'git describe --tags --no-abbrev || printf 0'"
    )

    return config


def configure() -> None:
    """Configure this template project"""

    this_dir: str = dirname(__file__)

    # Change the working directory to this directory.
    os.chdir(this_dir)

    # Get config.
    config = get_config()

    # Setup a build directory for generating the template.
    shutil.rmtree(".build", ignore_errors=True)
    os.mkdir(".build")
    for dir in ["application", "common", "library", "licenses"]:
        shutil.copytree(dir, join(".build", dir))

    # Change the working directory to the template directory.
    os.chdir(join(this_dir, ".build"))

    # Create a fresh git repository.
    subprocess.run(["git", "init", "--initial-branch", "main"], check=True)

    # Initialize the template engine.
    templater = TemplateConfigurer(path=".", config=config)

    # Create the license file.
    if config["license"]:
        shutil.move(join("licenses", f"{config['license']}.license"), "LICENSE")
        templater.configure("LICENSE")
    shutil.rmtree("licenses")

    # Files independent of project type.
    templater.unpack("common")

    # Application files
    if config["project_type"] == "application":
        shutil.rmtree("library")
        templater.unpack("application")
        if config["version_header"] == "false":
            os.remove(join("src", "version.hpp.in"))

    # Library files
    if config["project_type"] == "library":
        shutil.rmtree("application")
        templater.unpack("library")
        shutil.move(
            join("include", "{{project_name}}"), join("include", config["project_name"])
        )
        shutil.move(
            join("include", config["project_name"], "{{project_name}}.hpp"),
            join("include", config["project_name"], f"{config['project_name']}.hpp"),
        )
        if config["version_header"] == "false":
            os.remove(join("include", config["project_name"], "version.hpp.in"))
            os.remove(join("src", "version.cpp"))
            os.remove(join("examples", "version.example.cpp"))
            os.remove(join("tests", "version.test.cpp"))

    # Create a symlink to compile_commands.json.
    subprocess.run(
        ["ln", "-s", "build/compile_commands.json", "compile_commands.json"], check=True
    )

    # Initial commit.
    subprocess.run(["git", "add", "."], check=True)
    subprocess.run(["git", "commit", "-m", "Initial commit"], check=True)
    subprocess.run(["git", "tag", "0.0.0"], check=True)

    # Try compiling to make sure everything works.
    subprocess.run(["meson", "setup", "build"], check=True)
    subprocess.run(["ninja", "-C", "build"], check=True)
    shutil.rmtree("build")

    # Change the working directory back to this directory.
    os.chdir(this_dir)

    # Remove files that are not from the generated template.
    for entry in os.listdir(this_dir):
        if entry == ".build":
            continue

        if os.path.isdir(entry):
            shutil.rmtree(entry)
        else:
            os.remove(entry)

    # Move the generated template out of the build directory.
    for entry in os.listdir(".build"):
        shutil.move(join(".build", entry), entry)
    os.rmdir(".build")


if __name__ == "__main__":
    configure()
