// Standard includes
#include <iostream>

// External includes
#include <{{project_name}}/version.hpp>

int main() {
    std::cout << {{namespace}}::compiletime_version << '\n';
}
