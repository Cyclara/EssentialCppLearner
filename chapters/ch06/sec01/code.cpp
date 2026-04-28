// ========================================
// 6.1 被参数化的类型
// 体验百变魔法箱
// ========================================
#include <iostream>
#include <string>
using namespace std;

// 这里定义了一个模板，T 是个“未知物”类型的代号
template <typename T>
class MagicBox {
private:
    T item; // 里面的宝贝可能是数字，也可能是字符串
public:
    void put_in(T obj) {
        item = obj;
        cout << "向魔法箱里放入了东西！" << endl;
    }
    
    T take_out() {
        return item;
    }
};

int main() {
    cout << "===== 第一天，我们需要存钱 =====" << endl;
    // 这时候 T 变成了 int！
    MagicBox<int> coin_box; 
    coin_box.put_in(999);
    cout << "拿出了数字：" << coin_box.take_out() << endl;

    cout << "\n===== 第二天，我们需要存纸条 =====" << endl;
    // 根本不用重新写一个 StringBox，把 T 换成 string 即可！
    MagicBox<string> letter_box;
    letter_box.put_in("勇者打败了恶龙！");
    cout << "拿出了文字：" << letter_box.take_out() << endl;

    return 0;
}
