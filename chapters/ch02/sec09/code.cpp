// 2.9 头文件概念演示
// 在实际项目中，声明放 .h，定义放 .cpp
// 这里为了在学习器中可直接运行，都写在一个文件中
#include <iostream>
using namespace std;

// === 函数声明（相当于头文件的角色）===
int add(int a, int b);
int multiply(int a, int b);
void greet(string name);

// === 函数定义（相当于源文件的角色）===
int add(int a, int b) { return a + b; }
int multiply(int a, int b) { return a * b; }
void greet(string name) { cout << "你好，" << name << "！" << endl; }

// === 主程序 ===
int main() {
    greet("学到第二章的你");
    cout << "3 + 5 = " << add(3, 5) << endl;
    cout << "4 * 6 = " << multiply(4, 6) << endl;
    cout << "\n在真实项目中，上面的声明会放在 .h 文件里，" << endl;
    cout << "定义放在 .cpp 文件里，通过 #include 连接。" << endl;
    return 0;
}
