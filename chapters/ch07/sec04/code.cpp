// ========================================
// 7.4 局部资源管理 (RAII)
// 体验在绝地中依然执行的析构魔法
// ========================================
#include <iostream>
#include <string>
using namespace std;

// RAII 风格的神奇包裹器：SafeLock
class SafeLock {
public:
    SafeLock() { 
        cout << "【自动系统】: 已将宝库大门紧紧反锁！(获取资源)" << endl; 
    }
    
    // RAII 最核心的部分就在这里！
    ~SafeLock() { 
        // 不管主人在下面是怎么被炸飞的，这个绝对会被执行
        cout << "【自动系统】: 监测到异常退出，已自动释放锁具！(释放资源)" << endl; 
    }
};

void explore_dungeon() {
    cout << "勇者探险队进入了宝库。" << endl;
    
    // 我们在这个大括号(局部作用域)里，实例化了一个自动锁
    SafeLock my_lock; 
    
    cout << "勇者满心欢喜去碰金币..." << endl;
    bool found_dragon = true;
    
    if (found_dragon) {
        cout << "不好！这是一头远古巨龙！" << endl;
        // 扔出手雷（抛出异常），程序开始暴力逃离，跳过了下面的所有普通代码！
        throw string("遭到致命一击，急救飞船紧急拉起队员！");
    }
    
    // 假设九头蛇不出现，这行才会执行。同时退出大括号时 my_lock 也会正常析构解锁。
    // 但是现在我们是上面被炸飞退出的！
    cout << "勇者带着金币，手动解开密码锁出门。" << endl; 
}

int main() {
    cout << "===== 异世界探险录 =====" << endl;
    try {
        explore_dungeon();
    } 
    catch (const string& msg) {
        cout << "\n🛡️大本营收到了逃生舱，队员状况: " << msg << endl;
    }
    
    cout << "\n🌟看到上面那句【自动释放锁具】了吗？如果没有它，那个宝箱就永远打不开了。RAII 是永远滴神！" << endl;
    
    return 0;
}
