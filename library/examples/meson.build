# Dependencies
dependencies = [
    this_dep,
]

# Examples
examples = [
{% if version_header == "true" %}
    'version',
{% endif %}
    'hello_world',
]
foreach example_name : examples
    executable(
        example_name,
        example_name + '.example.cpp',
        dependencies : dependencies,
        implicit_include_directories : false,
    )
endforeach
