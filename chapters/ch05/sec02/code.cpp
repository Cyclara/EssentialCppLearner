// ========================================
// 5.2 面向对象编程思维
// 伪多态演示，体验代码结构的简化
// ========================================
#include <iostream>
#include <string>
#include <vector>
using namespace std;

// 这里先用最基础的方法模拟一下多态（下一节会教正宗的用法哦！）
class Instrument {
protected: // protected 就是对外部保密，但给“自家人”（派生类）开放
    string name;
public:
    Instrument(string n) : name(n) {}
    string get_name() { return name; }
};

class Violin : public Instrument {
public:
    Violin() : Instrument("小提琴") {}
    void play_violin() { cout << "【" << name << "】 咿呀咿呀~" << endl; }
};

class Trumpet : public Instrument {
public:
    Trumpet() : Instrument("小号") {}
    void play_trumpet() { cout << "【" << name << "】 嘟嘟嘟！" << endl; }
};

int main() {
    Violin v;
    Trumpet t;
    
    // 如果没有多态，我们需要针对每种乐器写不同的代码
    cout << "指挥棒挥下（没有多态笨拙版）：" << endl;
    v.play_violin();
    t.play_trumpet();
    
    // 思考：如果有100种乐器，是不是要写100行不同的 play_xxx 呢？
    // 面向对象就是教你怎么解决这个问题的！
    return 0;
}
