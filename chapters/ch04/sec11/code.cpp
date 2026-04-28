// 4.11 成员函数指针——计算器菜单
#include <iostream>
using namespace std;

class Calc {
public:
    int add(int a, int b) { return a + b; }
    int sub(int a, int b) { return a - b; }
    int mul(int a, int b) { return a * b; }
    int div(int a, int b) { return b != 0 ? a / b : 0; }
};

int main() {
    Calc calc;
    // 成员函数指针数组
    int (Calc::*ops[])(int, int) = {
        &Calc::add, &Calc::sub, &Calc::mul, &Calc::div
    };
    string names[] = {"加法", "减法", "乘法", "除法"};

    cout << "请输入两个整数：";
    int a, b;
    cin >> a >> b;

    cout << "选择运算（1-加 2-减 3-乘 4-除）：";
    int choice;
    cin >> choice;

    if (choice >= 1 && choice <= 4) {
        int result = (calc.*ops[choice - 1])(a, b);
        cout << names[choice - 1] << "结果：" << a << " ? " << b << " = " << result << endl;
    } else {
        cout << "无效选择！" << endl;
    }
    return 0;
}
