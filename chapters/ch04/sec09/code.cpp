// 4.9 函数对象（仿函数）
#include <iostream>
#include <vector>
#include <algorithm>
using namespace std;

class Multiplier {
    int factor;
public:
    Multiplier(int f) : factor(f) {}
    int operator()(int x) const { return x * factor; }
};

class InRange {
    int low, high;
public:
    InRange(int l, int h) : low(l), high(h) {}
    bool operator()(int x) const { return x >= low && x <= high; }
};

int main() {
    Multiplier doubler(2);
    Multiplier tripler(3);
    cout << "doubler(5) = " << doubler(5) << endl;
    cout << "tripler(5) = " << tripler(5) << endl;

    vector<int> v = {12, 5, 88, 3, 42, 67, 25, 91};
    int cnt = count_if(v.begin(), v.end(), InRange(10, 50));
    cout << "\n在 10~50 范围内的数有 " << cnt << " 个" << endl;

    // 对比 lambda（C++11 的简洁写法）
    int cnt2 = count_if(v.begin(), v.end(), [](int x){ return x > 50; });
    cout << "大于 50 的数有 " << cnt2 << " 个" << endl;
    return 0;
}
