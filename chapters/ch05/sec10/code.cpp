// ========================================
// 5.10 运行时类型鉴定（RTTI）
// dynamic_cast 的安全转型
// ========================================
#include <iostream>
#include <string>
using namespace std;

class AbstractAnimal {
protected:
    string name;
public:
    AbstractAnimal(string n) : name(n) {}
    virtual void speak() const = 0; 
    virtual ~AbstractAnimal() {}
};

class Cat : public AbstractAnimal {
public:
    Cat(string n) : AbstractAnimal(n) {}
    void speak() const override { cout << "【猫】" << name << "：喵呜~" << endl; }
};

class Dog : public AbstractAnimal {
public:
    Dog(string n) : AbstractAnimal(n) {}
    void speak() const override { cout << "【狗】" << name << "：汪汪！" << endl; }
    
    // 这是在基类里不存在的特殊技能！
    void catch_frisbee() const {
        cout << "   -> 这只狗突然跳起来，接住了一个飞盘！" << endl;
    }
};


// 雷达探测系统
void RTTI_detector(AbstractAnimal* animal) {
    animal->speak(); 
    
    // 我们想如果它是狗，就让它接飞盘。
    // 但是这里拿着的是 AbstractAnimal 的指针呀！怎么办？
    // 上神器：dynamic_cast !
    Dog* possible_dog = dynamic_cast<Dog*>(animal);
    
    if (possible_dog != nullptr) {
        // 雷达确诊这是！一条狗！
        // possible_dog 现在是一个正常的 Dog 类指针了，放肆去用它的技能吧！
        possible_dog->catch_frisbee();
    } else {
        // 雷达提示转换失败，给了个空指针。说明这家伙根本不是狗。
        cout << "   -> (雷达提示：这家伙不是狗，没法接飞盘)" << endl;
    }
}

int main() {
    Cat c("小黑");
    Dog d("大黄");

    cout << "=== RTTI 探测器启动 ===" << endl;
    
    // 来测试一波！
    RTTI_detector(&c);
    cout << "-----------------------" << endl;
    RTTI_detector(&d);

    return 0;
}
