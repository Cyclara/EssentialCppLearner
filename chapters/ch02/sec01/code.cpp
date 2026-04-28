// ========================================
// 2.1 如何编写函数
// 斐波那契数列计算器
// ========================================
#include <iostream>
using namespace std;

// 函数声明（原型）
int fibonacci(int pos);
void print_fibonacci_sequence(int count);

// 计算斐波那契数列指定位置的元素
int fibonacci(int pos)
{
    // 防御性检查
    if (pos <= 0) {
        cout << "位置必须是正整数！" << endl;
        return -1;
    }

    if (pos == 1 || pos == 2) {
        return 1;
    }

    int prev2 = 1, prev1 = 1, current = 0;
    for (int i = 3; i <= pos; i++) {
        current = prev2 + prev1;
        prev2 = prev1;
        prev1 = current;
    }
    return current;
}

// 打印前 count 个斐波那契数
void print_fibonacci_sequence(int count)
{
    cout << "前 " << count << " 个斐波那契数：" << endl;
    for (int i = 1; i <= count; i++) {
        cout << fibonacci(i);
        if (i < count) cout << ", ";
    }
    cout << endl;
}

int main()
{
    cout << "===== 斐波那契计算器 =====" << endl;

    // 先展示前 10 个数
    print_fibonacci_sequence(10);

    // 让用户查询特定位置
    cout << "\n请输入你想查询的位置（输入 0 退出）：" << endl;
    int pos;
    while (true) {
        cout << "位置：";
        cin >> pos;
        if (pos == 0) break;

        int result = fibonacci(pos);
        if (result != -1) {
            cout << "第 " << pos << " 个斐波那契数是：" << result << endl;
        }
    }

    cout << "再见！" << endl;
    return 0;
}
