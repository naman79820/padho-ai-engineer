#include <cassert>
#include <stdexcept>

int add(int a, int b) {
    return a + b;
}

int subtract(int a, int b) {
    return a - b;
}

int multiply(int a, int b) {
    return a * b;
}

double divide(int a, int b) {
    if (b == 0) {
        throw std::invalid_argument("Cannot divide by zero");
    }
    return static_cast<double>(a) / b;
}

int main() {
    assert(add(7, 3) == 10);
    assert(subtract(7, 3) == 4);
    assert(multiply(7, 3) == 21);
    assert(divide(7, 2) == 3.5);
    return 0;
}
