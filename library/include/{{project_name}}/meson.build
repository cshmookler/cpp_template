{% if version_header == "true" %}
# Insert the project version into the version header file
version_target = vcs_tag(
    command : [{{version_command}}],
    input : 'version.hpp.in',
    output : 'version.hpp',
    install : true,
    install_dir : get_option('includedir') / meson.project_name(),
)

{% endif %}
# Headers
headers = files(
    '{{project_name}}.hpp',
)
install_headers(
    headers,
    subdir : meson.project_name()
)
