{% if version_header == "true" %}
# Insert the project version into the version header file
conf = configuration_data()
conf.set('version', meson.project_version())
version_hpp = configure_file(
    configuration : conf,
    input : 'version.hpp.in',
    output : 'version.hpp',
)

{% endif %}
# Executable
sources = files(
    'main.cpp',
)
executable(
    meson.project_name(),
    sources,
    install : true,
)
