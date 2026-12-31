## C++ Project Template

A template for modern C++ projects. Uses Meson as the build system.

This project template includes:

- Different layouts for application and library projects.
- Automatic versioning through introspection of the latest Git tag and revision.
    - Git tags for library projects must be 'X.Y.Z'.
- Configuration files for [LLVM](https://llvm.org/) C++ tools (clangd, clang-format, and clang-tidy).
- A README.md file with detailed build instructions.
- A [gitignore](https://github.com/github/gitignore) file for C++.

### 1. Install a C++ compiler, Git, Meson, Python, and Jinja2

#### Linux (Debian/Ubuntu):

```sh
sudo apt install build-essential git meson ninja-build python3 python3-jinja2
```

### 2. Register your name and email with Git

> Note: Replace "Firstname Lastname" and "email@example.com" with your real name and email before running these commands.

```sh
git config --global user.name "Firstname Lastname"
git config --global user.email "email@example.com"
```

### 3. Edit "template_config.ini" to suit your project

```sh
nano template_config.ini
```

### 4. Configure this template

> Note: Files that do not belong to this template are purged during configuration. If you have a file or directory that you want to persist, move it out of this directory until after configuration.

```sh
python3 configure.py
```
