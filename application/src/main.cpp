// Standard includes
#include <iostream>

{% if version_header == "true" %}
// Local includes
#include "version.hpp"

{% endif %}
int main(/*int argc, char** argv*/) {
    {% if version_header == "true" %}
    std::cout << "Version: " << {{namespace}}::version << "\n";
    {% else %}
    std::cout << "Hello World!\n";
    {% endif %}

    return 0;
}
