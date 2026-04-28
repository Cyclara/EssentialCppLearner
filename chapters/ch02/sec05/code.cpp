// 2.5 inline 函数
#include <iostream>
using namespace std;
inline int square(int n) { return n * n; }
inline int cube(int n) { return n * n * n; }
int main() {
    cout << "请输入一个整数：";
    int n; cin >> n;
    cout << n << " 的平方 = " << square(n) << endl;
    cout << n << " 的立方 = " << cube(n) << endl;
    return 0;
}
