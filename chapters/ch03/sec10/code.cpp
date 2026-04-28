// 3.10 iostream 迭代器
#include <iostream>
#include <vector>
#include <algorithm>
#include <iterator>
using namespace std;
int main() {
    cout << "请输入一些整数（按 Ctrl+Z 然后回车结束输入）：" << endl;
    istream_iterator<int> in(cin), eof;
    vector<int> v(in, eof);

    sort(v.begin(), v.end());

    cout << "\n排序后的结果：" << endl;
    ostream_iterator<int> out(cout, " ");
    copy(v.begin(), v.end(), out);
    cout << endl;

    cout << "共 " << v.size() << " 个数" << endl;
    return 0;
}
