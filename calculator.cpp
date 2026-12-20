#include <charconv>
#include <cmath>
#include <iomanip>
#include <iostream>
#include <limits>
#include <string_view>

bool parse_number(std::string_view text, double& value) {
    if (text.starts_with('+')) {
        text.remove_prefix(1);
        if (text.starts_with('-')) {
            return false;
        }
    }
    const auto end = text.data() + text.size();
    const auto result = std::from_chars(text.data(), end, value);
    return result.ec == std::errc{} && result.ptr == end && std::isfinite(value);
}

int main(int argc, char* argv[]) {
    double left;
    double right;
    if (argc != 4 || !parse_number(argv[1], left) || !parse_number(argv[3], right)) {
        return 2;
    }

    double result;
    const std::string_view operation = argv[2];
    if (operation == "+") {
        result = left + right;
    } else if (operation == "-") {
        result = left - right;
    } else if (operation == "*") {
        result = left * right;
    } else if (operation == "/") {
        if (right == 0) {
            return 3;
        }
        result = left / right;
    } else {
        return 2;
    }

    if (!std::isfinite(result)) {
        return 4;
    }
    std::cout << std::setprecision(std::numeric_limits<double>::digits10) << result << '\n';
}
