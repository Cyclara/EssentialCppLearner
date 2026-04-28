// ========================================
// 4.2 构造函数与析构函数
// 观察对象的"出生"和"死亡"
// ========================================
#include <iostream>
#include <string>
using namespace std;

class Pet {
private:
    string name;
    string type;
public:
    // 构造函数
    Pet(string n, string t) : name(n), type(t) {
        cout << "🐣 " << type << "「" << name << "」出生了！" << endl;
    }

    // 析构函数
    ~Pet() {
        cout << "👋 " << type << "「" << name << "」离开了……" << endl;
    }

    void speak() {
        if (type == "猫") cout << name << "：喵~" << endl;
        else if (type == "狗") cout << name << "：汪！" << endl;
        else cout << name << "：……" << endl;
    }
};

int main() {
    cout << "===== 宠物乐园 =====" << endl;

    Pet cat("咪咪", "猫");
    Pet dog("旺财", "狗");

    cat.speak();
    dog.speak();

    cout << "\n--- 进入一个代码块 ---" << endl;
    {
        Pet fish("泡泡", "鱼");
        fish.speak();
        cout << "--- 代码块即将结束 ---" << endl;
    }  // fish 在这里被销毁

    cout << "\n--- main 即将结束 ---" << endl;
    return 0;
    // cat 和 dog 在 main 结束时被销毁（后创建的先销毁）
}
