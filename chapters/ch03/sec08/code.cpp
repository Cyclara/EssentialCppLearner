// 3.8 set 去重演示
#include <iostream>
#include <set>
using namespace std;
int main() {
    set<int> s;
    cout << "请输入一些整数（输入 0 结束）：" << endl;
    int n;
    while (cin >> n && n != 0) s.insert(n);
    cout << "\n去重并排序后：";
    for (auto x : s) cout << x << " ";
    cout << "\n共 " << s.size() << " 个不重复的数" << endl;
    return 0;
}
