// ========================================
// 5.5 定义派生类
// 兑现给父类的承诺（override）
// ========================================
#include <iostream>
#include <string>
using namespace std;

// 我们的抽象基类
class AbstractAnimal {
protected:
    string name;
public:
    AbstractAnimal(string n) : name(n) {}
    virtual void speak() const = 0; // 纯虚函数
};

// 派生猫类
class Cat : public AbstractAnimal {
public:
    // 调用父类的构造函数初始化 name
    Cat(string n) : AbstractAnimal(n) {}
    
    // 给纯虚函数填坑，如果把这一段注释掉，下面的 my_cat 就没法诞生了！
    void speak() const override {
        cout << "【猫】" << name << "：人类，还不速速献上罐头~" << endl;
    }
};

// 派生狗类
class Dog : public AbstractAnimal {
public:
    Dog(string n) : AbstractAnimal(n) {}
    
    void speak() const override {
        cout << "【狗】" << name << "：汪汪！谁在那边！" << endl;
    }
};

int main() {
    Cat my_cat("咪咪");
    Dog my_dog("旺财");
    
    my_cat.speak();
    my_dog.speak();

    cout << "\n现在它们都有了各自的声音。但好戏还在后头..." << endl;
    cout << "到了下一节，我们将让它们同时站在同一个舞台上大合唱！" << endl;

    return 0;
}
