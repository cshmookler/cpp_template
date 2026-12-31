# Dependencies
gtest_main_dep = dependency(
    'gtest_main',
    required : false,
    method : 'auto',
)
dependencies = [
    this_dep,
    gtest_main_dep,
]

# Tests
tests = [
{% if version_header == "true" %}
    'version',
{% endif %}
    'hello_world',
]
if gtest_main_dep.found()
    foreach test_name : tests
        test_exec = executable(
            test_name,
            test_name + '.test.cpp',
            dependencies : dependencies,
            implicit_include_directories : false,
        )
        test(test_name, test_exec)
    endforeach
else
    warning('Skipping tests due to missing dependencies')
endif
