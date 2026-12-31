{% if version_header == "true" %}
# Insert the project version into the version header file
version_target = vcs_tag(
    command : [{{version_command}}],
    input : 'version.hpp.in',
    output : 'version.hpp',
)

{% endif %}
# Dependencies
dependencies = [
    # boost_dep,
]

# Executable
sources = files(
    'main.cpp',
)
executable(
    meson.project_name(),
    sources,
{% if version_header == "true" %}
    version_target,
{% endif %}
    dependencies : dependencies,
    install : true,
)
