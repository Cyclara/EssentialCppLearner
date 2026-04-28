// ========================================
// 6.2 Class Template 的定义
// 在外部写函数的烦恼
// ========================================
#include <iostream>
#include <string>
using namespace std;

// 1. 定义类模板
template <typename T>
class Player {
private:
    string name;
    T weapon; // 可能是铁剑(string)，也可能是攻击力数值(int)
public:
    Player(string n, T w); // 构造函数声明
    void show_info();      // 普通成员函数声明
};

// 2. 跑到外面来实现函数，这就显得非常臃肿了！
// 【注意】必须带上咒语 template <typename T> 
template <typename T>
// 【注意】必须带上 <T> 后缀
Player<T>::Player(string n, T w) {
    name = n;
    weapon = w;
}

template <typename T>
void Player<T>::show_info() {
    cout << "勇者 " << name << " 的武器属性：" << weapon << endl;
}

int main() {
    Player<int> warrior("亚瑟", 999);
    warrior.show_info();

    Player<string> mage("安琪拉", "火焰法杖");
    mage.show_info();

    return 0;
}
