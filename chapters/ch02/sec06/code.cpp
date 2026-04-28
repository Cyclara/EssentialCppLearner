// 2.6 函数重载
#include <iostream>
#include <string>
using namespace std;
void display(int n)    { cout << "整数：" << n << endl; }
void display(double d) { cout << "小数：" << d << endl; }
void display(string s) { cout << "文字：" << s << endl; }
int main() {
    display(42);
    display(3.14159);
    display("C++ 太有趣了！");
    cout << "\n编译器会根据参数类型自动选择正确的重载版本~" << endl;
    return 0;
}
