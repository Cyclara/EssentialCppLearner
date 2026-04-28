// 3.9 插入迭代器
#include <iostream>
#include <vector>
#include <algorithm>
#include <iterator>
using namespace std;
int main() {
    vector<int> src = {5, 3, 8, 1, 9, 2};
    vector<int> dst;
    // 用 back_inserter 将 src 复制到 dst
    copy(src.begin(), src.end(), back_inserter(dst));
    cout << "复制后的 dst：";
    for (auto x : dst) cout << x << " ";
    cout << endl;
    // 排序后只复制偶数
    sort(src.begin(), src.end());
    vector<int> evens;
    copy_if(src.begin(), src.end(), back_inserter(evens),
            [](int x){ return x % 2 == 0; });
    cout << "排序后的偶数：";
    for (auto x : evens) cout << x << " ";
    cout << endl;
    return 0;
}
