// ========================================
// 5.9 在派生类中定义一个虚函数
// 差点“隐身”的虚函数与 override 救星
// ========================================
#include <iostream>
using namespace std;

class Base {
public:
    // 父类定义了一个虚函数，注意它带了 const 哦！
    virtual void show_message() const {
        cout << "【Base】：这是父类的原始信息！" << endl;
    }
    
    virtual ~Base() {}
};

class Derived : public Base {
public:
    // 陷阱出现！
    // 粗心的程序员漏写了 const。但这行代码是合法的！
    // 编译器会认为你在 Derived 里写了一个叫 show_message 的【新函数】，而不是重写父类的那个！
    
    // 如果你在下面这行末尾加上 override 关键字，编译器就会直接报错拦下你这个愚蠢的错误。
    // 试试把下面这行的注释取消掉看看？
    // void show_message() /* override */ {
    
    void show_message() {
        cout << "【Derived】：这是子类更新后的绝密信息！" << endl;
    }
};

int main() {
    cout << "===== 多态隐身术 =====" << endl;
    Base* ptr = new Derived();
    
    // 调用的是谁的函数？
    // 如果多态成功，应该输出【Derived】的信息
    // 但事实上，因为粗心漏写了 const，导致虚假重写，多态失败！
    ptr->show_message();
    
    cout << "\n👆看！它输出了 Base 的信息！多态完全失效了！" << endl;
    cout << "所以，为了你的头发着想，请永远记得在重写函数加上 override ！！！" << endl;
    
    delete ptr;
    return 0;
}
