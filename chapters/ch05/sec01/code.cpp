// ========================================
// 5.1 面向对象编程概念
// 体验基础的继承关系
// ========================================
#include <iostream>
#include <string>
using namespace std;

// 基类：动物
class Animal {
public:
    void breathe() {
        cout << "【动物本体】呼...吸..." << endl;
    }
    void eat() {
        cout << "【动物本体】吧唧吧唧，吃饭中。" << endl;
    }
};

// 派生类：猫（继承自 Animal）
class Cat : public Animal {
public:
    void meow() {
        cout << "【猫咪】喵~ 给我小鱼干！" << endl;
    }
};

// 派生类：狗（继承自 Animal）
class Dog : public Animal {
public:
    void bark() {
        cout << "【狗狗】汪汪！我们出去玩吧！" << endl;
    }
};

int main() {
    cout << "===== 创造一只猫 =====" << endl;
    Cat my_cat;
    my_cat.breathe(); // 继承来的技能
    my_cat.eat();     // 继承来的技能
    my_cat.meow();    // 独有的技能

    cout << "\n===== 创造一只狗 =====" << endl;
    Dog my_dog;
    my_dog.breathe(); // 也是继承来的
    my_dog.bark();    // 独有的技能

    return 0;
}
