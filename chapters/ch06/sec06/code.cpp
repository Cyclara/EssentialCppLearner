// ========================================
// 6.6 常量表达式与默认参数值
// 让数值在编译期就死死焊在内存上
// ========================================
#include <iostream>
#include <string>
using namespace std;

// 高手向代码：非类型模板参数
// SIZE 不再是类型，它是一个被传入的固定整数，且我们给了它默认值 10
template <typename T, int SIZE = 10>
class FixedInventory {
private:
    // 注意：这不是指针，这是实打实的数组。
    // 在编译那一刻，SIZE 就会变成具体的数字。不用任何 new 关键字。
    T slots[SIZE]; 
    int count;

public:
    FixedInventory() : count(0) {}

    void add(const T& item) {
        if (count < SIZE) {
            slots[count++] = item;
            cout << "成功放入，当前格子 " << count << "/" << SIZE << endl;
        } else {
            cout << "💥 警告：包裹已满！" << endl;
        }
    }
};

int main() {
    cout << "=== 使用带有 SIZE = 3 限制的背包 ===" << endl;
    FixedInventory<string, 3> my_bag; 
    
    my_bag.add("血瓶");
    my_bag.add("蓝瓶");
    my_bag.add("回城卷轴");
    
    // 这次会塞不下去！
    my_bag.add("无尽之刃");


    cout << "\n=== 使用默认 SIZE = 10 限制的背包 ===" << endl;
    
    // 我们故意不写后面的参数，它就会吃默认值 10
    FixedInventory<int> tiny_wallet; 
    tiny_wallet.add(100);
    tiny_wallet.add(200);

    return 0;
}
