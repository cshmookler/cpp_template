// External includes
#include <gtest/gtest.h>

// Local includes
#include <{{project_name}}/{{project_name}}.hpp>

TEST(hello_world, says_hello_world) {
    ASSERT_STREQ({{namespace}}::hello_world(), "Hello World!");
}
