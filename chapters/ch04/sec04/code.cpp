// 4.4 this 指针与链式调用
#include <iostream>
#include <string>
using namespace std;

class CharacterBuilder {
    string name = "无名";
    int hp = 100;
    int atk = 10;
public:
    CharacterBuilder& set_name(string n) { name = n; return *this; }
    CharacterBuilder& set_hp(int h) { hp = h; return *this; }
    CharacterBuilder& set_atk(int a) { atk = a; return *this; }
    void show() const {
        cout << "【" << name << "】HP:" << hp << " ATK:" << atk << endl;
    }
};

int main() {
    cout << "===== 角色创建器（链式调用）=====" << endl;
    CharacterBuilder hero;
    hero.set_name("勇者").set_hp(500).set_atk(80).show();

    CharacterBuilder mage;
    mage.set_name("法师").set_hp(300).set_atk(120).show();
    return 0;
}
