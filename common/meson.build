# Declare project information
project(
    '{{project_name}}',
    'cpp',
    version : run_command(
        'git', 'describe', '--tags', '--always', '--abbrev=7',
        check: true,
    ).stdout().strip(),
    default_options : [
        'cpp_std={{cpp_std}}',
        'warning_level=3',
    ],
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
)
subdir('src')
this_dep = declare_dependency(
    include_directories : 'include',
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
