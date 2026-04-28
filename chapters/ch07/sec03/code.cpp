// ========================================
// 7.3 提炼异常
// 设计一个专属的警报类（异常类）
// ========================================
#include <iostream>
#include <string>
using namespace std;

// 这是一个专门用来送战报的类
class GameException {
private:
    int error_code;
    string reason;
public:
    GameException(int c, string r) : error_code(c), reason(r) {}
    
    // 给系统总台提供详情的一手资料
    void report() const {
        cout << "🚨【严重警报】错误码: " << error_code << " | 原因: " << reason << endl;
    }
};

void download_game_patch() {
    cout << "⬇️ 试图下载 50GB 高清材质包..." << endl;
    bool disk_full = true; // 模拟硬盘爆满
    
    if (disk_full) {
        // 这次不扔垃圾字符串了，扔一个正正经经的对象过去！
        throw GameException(507, "C盘空间爆炸，下载中断！");
    }
    
    cout << "✅ 下载成功！" << endl;
}

int main() {
    cout << "===== 开启吃鸡之旅 =====" << endl;
    try {
        download_game_patch();
    } 
    // 非常有教养的接法，用 const 引用来接，不损耗一丝性能
    catch (const GameException& ex) {
        cout << "🛡️ 监测到游戏运行环境故障，正在记录日志..." << endl;
        // 让对象亲口说出自己的苦衷
        ex.report();
        cout << "🛡️ 请求已被挂起，请清理磁盘后重试。" << endl;
    }
    
    cout << "===== 旅途结束，大吉大利 =====" << endl;
    return 0;
}
