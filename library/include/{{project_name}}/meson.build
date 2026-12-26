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
# Headers
{% if version_header == "true" %}
headers = [version_hpp] + files(
    '{{project_name}}.hpp',
)
{% else %}
headers = files(
    '{{project_name}}.hpp',
)
{% endif %}
install_headers(
    headers,
    subdir : meson.project_name()
)
