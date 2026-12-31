# Declare project information
project(
    '{{project_name}}',
    'cpp',
    default_options : [
        'cpp_std={{cpp_std}}',
        'warning_level=3',
    ],
    meson_version : '>=1.7.2',
    version : run_command(
        {{version_command}},
        check: true,
    ).stdout().strip(),
)

# Dependencies
# boost_dep = dependency('boost')

{% if project_type == "application" %}
# Application
subdir('src')
{% else %}
# Library
subdir('include' / meson.project_name())
this_dep = declare_dependency(
    include_directories : 'include',
{% if version_header == "true" %}
    sources : version_target,
{% endif %}
)
subdir('src')
this_dep = declare_dependency(
    include_directories : 'include',
{% if version_header == "true" %}
    sources : version_target,
{% endif %}
    link_with : this_lib,
)
meson.override_dependency(meson.project_name(), this_dep)

if not meson.is_subproject()
    # Examples
    subdir('examples')

    # Tests
    subdir('tests')
endif
{% endif %}
