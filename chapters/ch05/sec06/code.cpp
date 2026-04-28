// ========================================
// 5.6 运用继承体系
// 见证真实的面向对象多态魔法
// ========================================
#include <iostream>
#include <string>
#include <vector>
using namespace std;

// 抽象基类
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
    Cat(string n) : AbstractAnimal(n) {}
    void speak() const override { cout << "【猫】" << name << "：喵呜~" << endl; }
};

// 派生狗类
class Dog : public AbstractAnimal {
public:
    Dog(string n) : AbstractAnimal(n) {}
    void speak() const override { cout << "【狗】" << name << "：汪汪！" << endl; }
};

// 再来一个派生鸭子类，证明可扩展性
class Duck : public AbstractAnimal {
public:
    Duck(string n) : AbstractAnimal(n) {}
    void speak() const override { cout << "【鸭子】" << name << "：嘎嘎嘎！" << endl; }
};

// *** 核心魔法函数 ***
// 这个函数只接收【抽象动物的指针】，他完全不知道、也不在乎进来的是什么具体的动物。
void perform_concert(AbstractAnimal* animal) {
    animal->speak(); // 根据进来的实例，自动调用对应的重写版本（这就是动态多态）
}

int main() {
    cout << "===== 动物多态演唱会 =====" << endl;
    
    Cat c("小黑");
    Dog d("大黄");
    Duck dk("唐老鸭");

    // 把子类的地址统统丢进去，哪怕魔法函数根本没写支持 Duck 或者支持 Cat。
    perform_concert(&c);
    perform_concert(&d);
    perform_concert(&dk);

    cout << "\n如果要加一头大象，只需要新增一个大象类，" << endl;
    cout << "而强大的 perform_concert 函数一行都不用改！" << endl;
    cout << "这，就是面向对象（OOP）最核心的武器！" << endl;

    return 0;
}
