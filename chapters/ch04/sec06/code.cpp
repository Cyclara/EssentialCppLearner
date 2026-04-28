// 4.6 自定义迭代器 —— 整数范围
#include <iostream>
using namespace std;

class IntRange {
    int start, stop;
public:
    IntRange(int s, int e) : start(s), stop(e) {}
    class Iterator {
        int cur;
    public:
        Iterator(int v) : cur(v) {}
        int operator*() { return cur; }
        Iterator& operator++() { cur++; return *this; }
        bool operator!=(const Iterator& o) { return cur != o.cur; }
    };
    Iterator begin() { return Iterator(start); }
    Iterator end() { return Iterator(stop); }
};

int main() {
    cout << "1 到 10：";
    for (int x : IntRange(1, 11)) cout << x << " ";
    cout << endl;

    cout << "请输入起始和结束值：";
    int a, b; cin >> a >> b;
    cout << a << " 到 " << b-1 << "：";
    for (int x : IntRange(a, b)) cout << x << " ";
    cout << endl;
    return 0;
}
