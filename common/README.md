## **{{project_name}}**

{{description}}

### 1. Install a C++ compiler, Git, and Meson.

#### Linux (Debian/Ubuntu):

```sh
sudo apt install build-essential git meson ninja
```

#### Linux (Arch):

```sh
sudo pacman -S base-devel git meson
```

### 2. Clone this project.

```sh
git clone {{git_url}}
cd {{project_name}}
```

### 3. Build this project from source.

```sh
meson setup build
cd build
ninja
```

### 4. (Optional) Install this project globally.

```sh
meson install
```
