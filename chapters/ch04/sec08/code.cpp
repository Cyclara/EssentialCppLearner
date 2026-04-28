// 4.8 拷贝赋值运算符（简化示例用 vector 避免手动内存管理）
#include <iostream>
#include <vector>
using namespace std;

class Inventory {
    string owner;
    vector<string> items;
public:
    Inventory(string o) : owner(o) {}
    void add(string item) { items.push_back(item); }
    void show() const {
        cout << owner << " 的背包：";
        for (auto& i : items) cout << "[" << i << "] ";
        if (items.empty()) cout << "(空)";
        cout << endl;
    }
    // 默认拷贝赋值对 vector 是深拷贝，这里演示效果
    Inventory& operator=(const Inventory& other) {
        if (this != &other) {
            items = other.items;  // vector 的 = 已经是深拷贝
            // 保留自己的名字
        }
        return *this;
    }
};

int main() {
    Inventory hero("勇者");
    hero.add("铁剑"); hero.add("药水");
    Inventory thief("小偷");
    thief = hero;  // 拷贝勇者的背包
    thief.add("匕首");
    cout << "赋值后各自独立：" << endl;
    hero.show();
    thief.show();
    return 0;
}
