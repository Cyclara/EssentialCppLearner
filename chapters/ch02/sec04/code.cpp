// 2.4 static 局部变量
#include <iostream>
using namespace std;

int next_fibonacci() {
    static int prev2 = 0, prev1 = 1;
    int current = prev2 + prev1;
    prev2 = prev1;
    prev1 = current;
    return current;
}

int call_counter() {
    static int count = 0;
    return ++count;
}

int main() {
    cout << "调用计数器演示：" << endl;
    for (int i = 0; i < 5; i++)
        cout << "第 " << call_counter() << " 次调用" << endl;

    cout << "\n斐波那契生成器（每次调用返回下一个数）：" << endl;
    cout << "请输入要生成多少个斐波那契数：";
    int n;
    cin >> n;
    for (int i = 0; i < n; i++)
        cout << next_fibonacci() << " ";
    cout << endl;
    return 0;
}
