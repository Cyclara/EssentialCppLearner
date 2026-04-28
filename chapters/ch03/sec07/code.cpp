// 3.7 map 演示：简易词频统计
#include <iostream>
#include <map>
#include <string>
using namespace std;
int main() {
    map<string, int> word_count;
    cout << "请输入一些单词（输入 quit 结束）：" << endl;
    string word;
    while (cin >> word) {
        if (word == "quit") break;
        word_count[word]++;
    }
    cout << "\n词频统计：" << endl;
    for (auto& p : word_count)
        cout << "  " << p.first << " → " << p.second << " 次" << endl;
    return 0;
}
