// ========================================
// 5.4 定义一个抽象基类
// 制定规矩的“虚函数”
// ========================================
#include <iostream>
#include <string>
using namespace std;

// 这是一个【抽象基类】
// 一旦有了包含 "= 0" 的纯虚函数，它就变成了一个抽象概念
class AbstractAnimal {
protected:
    string name;

public:
    AbstractAnimal(string n) : name(n) {}

    // 纯虚函数：我是一张图纸，这是强制规定！
    // 规定：任何继承我的类，都必须实现 speak 方法。
    virtual void speak() const = 0; 
};

int main() {
    cout << "试图创建一个抽象概念（动物）..." << endl;
    
    // 如果你取消下面这行注释，编译器会大声报错！
    // 因为 AbstractAnimal 是抽象的，不能用来创建对象。
    // AbstractAnimal mysterious_creature("未知生物"); 
    
    cout << "成功阻止了创建抽象概念！" << endl;
    cout << "（因为在现实里，你抓不到一只名叫'泛动物'的东西，只能抓到猫狗）" << endl;
    cout << "下一节，我们将根据这个基类，派生出具体的子类！" << endl;

    return 0;
}
