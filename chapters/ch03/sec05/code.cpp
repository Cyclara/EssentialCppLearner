// 3.5 泛型算法演示
#include <iostream>
#include <vector>
#include <algorithm>
#include <numeric>
using namespace std;
int main() {
    vector<int> v = {38, 12, 77, 5, 42, 23, 91, 6};
    cout << "原始："; for (auto x : v) cout << x << " "; cout << endl;
    sort(v.begin(), v.end());
    cout << "排序："; for (auto x : v) cout << x << " "; cout << endl;
    reverse(v.begin(), v.end());
    cout << "反转："; for (auto x : v) cout << x << " "; cout << endl;
    cout << "最大值：" << *max_element(v.begin(), v.end()) << endl;
    cout << "最小值：" << *min_element(v.begin(), v.end()) << endl;
    cout << "总和：" << accumulate(v.begin(), v.end(), 0) << endl;
    cout << "\n请输入要查找的数："; int t; cin >> t;
    auto it = find(v.begin(), v.end(), t);
    cout << (it != v.end() ? "找到了！" : "没找到~") << endl;
    return 0;
}
