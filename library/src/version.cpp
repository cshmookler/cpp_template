// Local includes
#include <{{project_name}}/version.hpp>

namespace {{namespace}} {

const char* get_runtime_version() {
    return ::{{namespace}}::compiletime_version;
}

} // namespace {{namespace}}
