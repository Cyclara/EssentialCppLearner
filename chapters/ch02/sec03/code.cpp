// 2.3 默认参数
#include <iostream>
using namespace std;

int power(int base, int exp = 2) {
    int result = 1;
    for (int i = 0; i < exp; i++) result *= base;
    return result;
}

int main() {
    cout << "3 的平方（默认）：" << power(3) << endl;
    cout << "2 的 10 次方：" << power(2, 10) << endl;
    cout << "5 的立方：" << power(5, 3) << endl;

    cout << "\n请输入底数和指数（如 2 8）：";
    int b, e;
    cin >> b >> e;
    cout << b << " 的 " << e << " 次方 = " << power(b, e) << endl;
    return 0;
}
