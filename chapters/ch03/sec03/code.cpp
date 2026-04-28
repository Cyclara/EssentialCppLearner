// 3.3 容器共通操作
#include <iostream>
#include <vector>
#include <list>
using namespace std;
template <typename C>
void show_info(const string& name, const C& c) {
    cout << name << " → 大小:" << c.size() << " 空?" << (c.empty()?"是":"否") << " 内容:";
    for (auto it = c.begin(); it != c.end(); ++it) cout << *it << " ";
    cout << endl;
}
int main() {
    vector<int> v = {1, 2, 3, 4, 5};
    list<int> l = {10, 20, 30};
    show_info("vector", v);
    show_info("list  ", l);
    v.clear();
    show_info("清空后的vector", v);
    return 0;
}
