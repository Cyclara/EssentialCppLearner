// 3.2 迭代器入门
#include <iostream>
#include <vector>
#include <string>
using namespace std;
int main() {
    vector<string> fruits = {"苹果", "香蕉", "橙子", "葡萄", "西瓜"};
    cout << "用迭代器遍历水果列表：" << endl;
    for (auto it = fruits.begin(); it != fruits.end(); ++it) {
        cout << "  - " << *it << endl;
    }
    cout << "\n用范围 for 循环（更简洁的写法）：" << endl;
    for (const auto& f : fruits) {
        cout << "  - " << f << endl;
    }
    return 0;
}
