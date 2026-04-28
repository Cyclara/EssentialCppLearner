// ========================================
// 1.2 对象的定义与初始化
// 让用户输入出生年份，计算年龄
// ========================================
#include <iostream>
#include <string>
using namespace std;

int main()
{
    // 用 const 定义一个不可修改的常量
    const int current_year = 2026;

    // 先来打个招呼
    cout << "你好！请告诉我你的名字：";
    string name;
    cin >> name;

    // 再问问出生年份
    cout << "请输入你的出生年份：";
    int birth_year;
    cin >> birth_year;

    // 用减法计算年龄
    int age = current_year - birth_year;

    // 输出结果
    cout << "\n" << name << "，你今年大约 " << age << " 岁。" << endl;
    cout << "也就是说你大概已经活了 " << age * 365 << " 天了！" << endl;

    return 0;
}
