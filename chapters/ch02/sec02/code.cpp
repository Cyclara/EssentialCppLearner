// 2.2 传值 vs 传引用对比
#include <iostream>
using namespace std;

// 传值版本——不会生效！
void swap_by_value(int a, int b) {
    int temp = a; a = b; b = temp;
}

// 传引用版本——正确生效！
void swap_by_ref(int &a, int &b) {
    int temp = a; a = b; b = temp;
}

int main() {
    int x = 10, y = 20;

    cout << "原始值：x=" << x << " y=" << y << endl;

    swap_by_value(x, y);
    cout << "传值 swap 后：x=" << x << " y=" << y << " (没变！)" << endl;

    swap_by_ref(x, y);
    cout << "传引用 swap 后：x=" << x << " y=" << y << " (交换了！)" << endl;

    return 0;
}
