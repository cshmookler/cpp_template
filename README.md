## C++ Project Template

A template for modern C++ projects. Uses Meson as the build system.

This project template includes:

- Different layouts for application and library projects.
- Automatic versioning through introspection of the latest Git tag.
    - Set by creating a [Git tag](https://git-scm.com/book/en/v2/Git-Basics-Tagging) (the name of the tag is the version).
    - Accessible within the code.
    - The default version "0" is used when there are no Git tags and no commits.
- Configuration files for [LLVM](https://llvm.org/) C++ tools (clangd, clang-format, and clang-tidy).
    - [clangd](https://clangd.llvm.org/) -- A language server configured by the ".clangd" file.
    - [clang-format](https://clang.llvm.org/docs/ClangFormat.html) -- A code formatter configured by the ".clang-format" file.
    - [clang-tidy](https://clang.llvm.org/extra/clang-tidy/) -- A code linter configured by the ".clang-tidy" file.
- An automatically generated [README.md](https://en.wikipedia.org/wiki/README) file with detailed build instructions.
- A [gitignore](https://github.com/github/gitignore) file for C++.

### 1. Install a C++ compiler, Git, Meson, Python, and Jinja2.

#### Linux (Debian/Ubuntu):

```sh
sudo apt install build-essential git meson ninja python3
python3 -m venv .venv
source .venv/bin/activate
pip install jinja2
```

### 2. Edit "template_config.ini" to suit your project

```bash
nano template_config.ini
```

### 3. Configure this template

```
python configure.py
```
