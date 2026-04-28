// 2.7 函数模板
#include <iostream>
#include <string>
using namespace std;

template <typename T>
T max_of(T a, T b) {
    return (a > b) ? a : b;
}

template <typename T>
void swap_values(T &a, T &b) {
    T temp = a; a = b; b = temp;
}

int main() {
    cout << "max_of(3, 7) = " << max_of(3, 7) << endl;
    cout << "max_of(3.14, 2.71) = " << max_of(3.14, 2.71) << endl;
    cout << "max_of(\"apple\", \"banana\") = " << max_of(string("apple"), string("banana")) << endl;

    int a = 10, b = 20;
    cout << "\n交换前：a=" << a << " b=" << b << endl;
    swap_values(a, b);
    cout << "交换后：a=" << a << " b=" << b << endl;
    return 0;
}
