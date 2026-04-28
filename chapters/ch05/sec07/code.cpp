// ========================================
// 5.7 基类应该多么抽象
// 展示半抽象、半具体的设计艺术
// ========================================
#include <iostream>
#include <string>
using namespace std;

// 【平衡的基类设计】
class BaseHero {
protected:
    string name;
    int hp;

public:
    // 【具体部分】所有的英雄初始化名字和初始血量的逻辑是一模一样的
    BaseHero(string n) : name(n), hp(100) {}

    // 【具体部分】获取名字的逻辑，所有英雄共用一个，不用写第二遍
    string get_name() const { 
        return name; 
    }
    
    // 【具体部分】受到伤害的通用逻辑
    void take_damage(int amount) {
        hp -= amount;
        cout << name << " 受到了 " << amount << " 点伤害，剩余 HP: " << hp << endl;
    }

    // 【抽象部分】大招！因为法师、战士的大招完全不同，这就留作纯虚函数！
    virtual void ultimate_skill() const = 0; 
};

class Warrior : public BaseHero {
public:
    Warrior(string n) : BaseHero(n) {}
    
    // 战士只管实现自己的大招就行，其他什么名字、掉血逻辑它其实不用再写了。
    void ultimate_skill() const override {
        cout << "【战歌起】" << name << " 释放了 旋风斩！！！" << endl;
    }
};

class Mage : public BaseHero {
public:
    Mage(string n) : BaseHero(n) {}
    
    void ultimate_skill() const override {
        cout << "【风暴聚】" << name << " 召唤了 漫天火流星！！！" << endl;
    }
};

int main() {
    Warrior w("亚瑟");
    Mage m("安琪拉");

    // 调用具体部分（大家继承了同样的代码）
    w.take_damage(20);
    m.take_damage(50);
    
    cout << "------------" << endl;

    // 调用抽象部分（大家呈现不同的表现形式！）
    w.ultimate_skill();
    m.ultimate_skill();

    return 0;
}
