// ========================================
// 7.2 捕获异常
// 为危险代码披上防爆机甲
// ========================================
#include <iostream>
#include <string>
using namespace std;

void enter_boss_room(int my_level, int boss_level) {
    cout << "  ➡️ [玩家试图推门...]" << endl;
    if (my_level < boss_level - 10) {
        // 扔出一句话
        throw string("门被神秘力量封死了，提示你等级不足...");
    } else if (my_level > 100) {
        // 扔出一个数字（作弊代号）
        throw 999;
    }
    cout << "  ⚔️ [成功推门！开战！]" << endl;
}

int main() {
    cout << "===== 第一次探险 =====" << endl;
    
    // 给代码套上护盾
    try {
        enter_boss_room(5, 50); // 这次肯定被门弹飞
        cout << "这一句绝对不会被打印出来哦~" << endl;
    } 
    catch (string error_msg) {
        cout << "🛡️ 【防爆盾拦截成功】：捕获文本警告 -> " << error_msg << endl;
    }
    catch (int cheat_code) {
        cout << "🛡️ 【封号提示】：捕获数字异常 -> 监测到外挂代码 " << cheat_code << endl;
    }
    catch (...) {
        cout << "🛡️ 【无敌网】：拦下了未知的恐怖存在！" << endl;
    }

    cout << "\n===== 因为没崩溃，所以大侠重新练级后回来了 =====" << endl;
    
    try {
        enter_boss_room(101, 50); // 这次带了外挂
    }
    catch (string error_msg) {
        cout << "🛡️ 捕获文本：" << error_msg << endl;
    }
    catch (int cheat_code) {
        cout << "🛡️ 捕获作弊异常，你号没了！代号：" << cheat_code << endl;
    }

    cout << "\n🌟 程序非常完美地正常结束了，这要是原先早就闪退报错了！" << endl;
    return 0;
}
