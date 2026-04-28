// 3.6 自定义排序规则
#include <iostream>
#include <vector>
#include <algorithm>
#include <functional>
using namespace std;
bool by_length(const string& a, const string& b) { return a.size() < b.size(); }
int main() {
    vector<int> nums = {5, 2, 8, 1, 9, 3};
    sort(nums.begin(), nums.end());
    cout << "默认升序："; for (auto x : nums) cout << x << " "; cout << endl;
    sort(nums.begin(), nums.end(), greater<int>());
    cout << "降序排列："; for (auto x : nums) cout << x << " "; cout << endl;
    vector<string> words = {"hello", "hi", "wonderful", "ok", "amazing"};
    sort(words.begin(), words.end(), by_length);
    cout << "按长度排序："; for (auto& w : words) cout << w << " "; cout << endl;
    return 0;
}
