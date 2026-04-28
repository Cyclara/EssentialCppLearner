// ========================================
// 1.4 条件语句和循环语句
// 猜数字小游戏
// ========================================
#include <iostream>
using namespace std;

int main()
{
    // 设定一个"秘密数字"
    const int secret = 42;
    int guess = 0;
    int tries = 0;

    cout << "===== 猜数字游戏 =====" << endl;
    cout << "我心中有一个 1~100 之间的数字，来猜猜看！\n" << endl;

    // while 循环：只要没猜对就继续
    while (guess != secret) {
        cout << "请输入你的猜测：";
        cin >> guess;
        tries++;

        if (guess > secret) {
            cout << "太大了！往小了猜~" << endl;
        } else if (guess < secret) {
            cout << "太小了！往大了猜~" << endl;
        } else {
            cout << "\n🎉 恭喜你猜对了！答案就是 " << secret << "！" << endl;
            cout << "你一共猜了 " << tries << " 次。" << endl;

            // 用 if-else if 给出不同评价
            if (tries <= 3) {
                cout << "⭐ 太厉害了，简直是天才！" << endl;
            } else if (tries <= 7) {
                cout << "👍 不错不错，运气和实力兼备！" << endl;
            } else {
                cout << "💪 坚持就是胜利，你做到了！" << endl;
            }
        }
    }

    return 0;
}
