# Dependencies
dependencies = [
    this_dep,
]

# Library
sources = files(
{% if version_header == "true" %}
    'version.cpp',
{% endif %}
    'hello_world.cpp',
)
this_version = run_command(
    {{version_command_no_abbrev}},
    check: true,
).stdout().strip()
this_lib = library(
    meson.project_name(),
    sources,
    version : this_version,
    dependencies : dependencies,
    install : true,
)
