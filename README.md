## C++ Project Template

A template for modern C++ projects. Uses Meson as the build system.

This project template includes:

- Different layouts for application and library projects.
- Automatic versioning through introspection of the latest Git tag and revision.
- Configuration files for [LLVM](https://llvm.org/) C++ tools (clangd, clang-format, and clang-tidy).
- A README.md file with detailed build instructions.
- A [gitignore](https://github.com/github/gitignore) file for C++.

### 1. Install a C++ compiler, Git, Meson, Python, and Jinja2

#### Linux (Debian/Ubuntu):

```sh
sudo apt install build-essential git meson ninja-build python3
python3 -m venv .venv
source .venv/bin/activate
pip install jinja2
```

### 2. Register your name and email with Git

> Replace "Firstname Lastname" and "email@example.com" with your real name and email before running these commands.

```sh
git config --global set user.name "Firstname Lastname"
git config --global set user.email "email@example.com"
```

### 3. Edit "template_config.ini" to suit your project

```sh
nano template_config.ini
```

### 4. Configure this template

```sh
python configure.py
```
