// External includes
#include <gtest/gtest.h>

// Local includes
#include <{{project_name}}/version.hpp>

TEST(version, runtime_version_matches_compiletime_version) {
    ASSERT_STREQ(
            {{namespace}}::get_runtime_version(),
            {{namespace}}::compiletime_version);
}
