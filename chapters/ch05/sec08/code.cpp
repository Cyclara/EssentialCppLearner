// ========================================
// 5.8 初始化、析构、复制
// 生死法则与虚析构函数的重要性
// ========================================
#include <iostream>
using namespace std;

// 正确示范：带有虚析构函数的基类
class Base {
public:
    Base() { cout << "1. Base 构造地基" << endl; }
    
    // 关键点！如果没有 virtual，多态下 delete 时就不会调用 Derived 的析构函数！
    virtual ~Base() { cout << "4. Base 拆除地基" << endl; }
};

class Derived : public Base {
public:
    Derived() { cout << "2. Derived 盖起了一座楼" << endl; }
    
    ~Derived() { cout << "3. Derived 拆除楼顶的装潢" << endl; }
};

int main() {
    cout << "===== 开始建造多态对象 =====" << endl;
    // 使用父类指针指向子类对象，这就准备好形成多态环境
    Base* p = new Derived();
    
    cout << "\n===== 使用完毕，准备拆除（销毁对象）=====" << endl;
    
    // 如果把 Base::~Base() 的 virtual 去掉，你看看输出里还会不会有 "3. Derived 拆除..."？
    delete p; 

    return 0;
}
