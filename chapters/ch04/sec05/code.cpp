// 4.5 静态类成员
#include <iostream>
#include <string>
using namespace std;

class Enemy {
    string name;
    static int total_spawned;
    static int alive_count;
public:
    Enemy(string n) : name(n) {
        total_spawned++;
        alive_count++;
        cout << "💀 " << name << " 出现了！(存活:" << alive_count << ")" << endl;
    }
    ~Enemy() {
        alive_count--;
        cout << "✨ " << name << " 被消灭！(存活:" << alive_count << ")" << endl;
    }
    static int get_total() { return total_spawned; }
    static int get_alive() { return alive_count; }
};

int Enemy::total_spawned = 0;
int Enemy::alive_count = 0;

int main() {
    Enemy e1("史莱姆");
    Enemy e2("哥布林");
    {
        Enemy e3("骷髅兵");
        cout << "当前存活：" << Enemy::get_alive() << endl;
    }
    cout << "当前存活：" << Enemy::get_alive() << endl;
    cout << "历史总数：" << Enemy::get_total() << endl;
    return 0;
}
