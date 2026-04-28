// 3.4 顺序容器对比
#include <iostream>
#include <vector>
#include <list>
#include <deque>
using namespace std;
int main() {
    vector<int> v = {3, 1, 4};
    list<int> l = {3, 1, 4};
    deque<int> d = {3, 1, 4};
    v.push_back(5);               // vector：尾部添加
    l.push_front(0); l.push_back(5); // list：头尾都能加
    d.push_front(0); d.push_back(5); // deque：头尾都能加
    cout << "vector: "; for (auto x : v) cout << x << " "; cout << endl;
    cout << "list:   "; for (auto x : l) cout << x << " "; cout << endl;
    cout << "deque:  "; for (auto x : d) cout << x << " "; cout << endl;
    return 0;
}
