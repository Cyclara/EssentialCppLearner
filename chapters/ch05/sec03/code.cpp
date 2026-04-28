// ========================================
// 5.3 不带继承的多态
// 糟糕的反面教材：基于标签的实现
// ========================================
#include <iostream>
#include <string>
#include <vector>
using namespace std;

// 这是一个糟糕的设计（Anti-Pattern）
class AnimalBadDesign {
public:
    int type; // 1代表猫，2代表狗，3代表鸟
    string name;

    AnimalBadDesign(int t, string n) : type(t), name(n) {}

    // 所有动物的发声都在这一个函数里“堆积”
    void speak() {
        if (type == 1) {
            cout << "【猫咪】" << name << "：喵呜呜~" << endl;
        } else if (type == 2) {
            cout << "【狗狗】" << name << "：汪汪汪！" << endl;
        } else if (type == 3) {
            cout << "【小鸟】" << name << "：叽叽喳喳~" << endl;
        } else {
            cout << "【未知生物】" << name << "：......" << endl;
        }
    }
    
    // 如果再加一个吃东西的函数，又得写一遍这堆 if-else！
};

int main() {
    cout << "===== 反面教材运行中 =====" << endl;
    
    vector<AnimalBadDesign> zoo;
    zoo.push_back(AnimalBadDesign(1, "小白"));
    zoo.push_back(AnimalBadDesign(2, "大黄"));
    zoo.push_back(AnimalBadDesign(3, "翠花"));

    // 遍历并发声
    for (int i = 0; i < zoo.size(); i++) {
        zoo[i].speak(); 
    }
    
    cout << "\n如果要加一条蛇，或者一头大象，" << endl;
    cout << "你能想象 speak() 函数会变成多大的一座山吗？" << endl;

    return 0;
}
