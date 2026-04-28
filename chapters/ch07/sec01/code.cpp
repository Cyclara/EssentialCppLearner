// ========================================
// 7.1 抛出异常
// 见识一下危险的 throw 地雷
// ========================================
#include <iostream>
#include <string>
using namespace std;

void enter_boss_room(int my_level, int boss_level) {
    cout << "  ➡️ [玩家准备进入底层迷宫...]" << endl;
    
    if (my_level < boss_level - 10) {
        // 等级差距过大！遇到危险情形，直接拉响警报（抛出异常）
        // 这里只是随意扔出一个只包含一句话的 string 对象
        cout << "  💥 [危险！准备抛出异常！]" << endl;
        throw string("等级过低，禁止进入，会被秒杀的！");
    }
    
    // 如果上面 throw 被触发了，这一段永远不可能执行到！
    cout << "  ⚔️ [进入迷宫，与 Boss 激战三百回合！]" << endl;
}

int main() {
    cout << "===== 探险开始 =====" << endl;
    
    // 这里因为没有写 catch，一旦运行 throw，程序将直接暴毙！（闪退）
    // 你可以尝试运行一下这个 cpp，看看控制台是不是会抛出一个让人发毛的英文错误
    enter_boss_room(5, 99); 
    
    cout << "===== 探险结束 =====" << endl; // 这行绝对不会被打印

    return 0;
}
