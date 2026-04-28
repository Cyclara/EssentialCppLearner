// 2.8 函数指针
#include <iostream>
using namespace std;
int add(int a, int b) { return a + b; }
int subtract(int a, int b) { return a - b; }
int multiply(int a, int b) { return a * b; }

int calculate(int a, int b, int (*op)(int, int)) {
    return op(a, b);
}

int main() {
    cout << "请输入两个整数：";
    int a, b; cin >> a >> b;
    cout << "选择运算（1-加 2-减 3-乘）：";
    int choice; cin >> choice;

    int (*ops[])(int, int) = {add, subtract, multiply};
    if (choice >= 1 && choice <= 3)
        cout << "结果：" << calculate(a, b, ops[choice-1]) << endl;
    else
        cout << "无效选择！" << endl;
    return 0;
}
