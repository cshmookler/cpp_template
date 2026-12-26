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
this_lib = library(
    meson.project_name(),
    sources,
    version : meson.project_version(),
    dependencies : dependencies,
    install : true,
)
