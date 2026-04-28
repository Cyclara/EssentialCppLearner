// ========================================
// 6.8 Member Template Function
// 类内模板：赋予普通类千变万化的魔法
// ========================================
#include <iostream>
#include <string>
#include <vector>
using namespace std;

// 这是一个极其普通，没有任何外部泛型参数的类！
class UniversalPrinter {
public:
    // 但在它的内部，我们悄悄塞入了一个泛型函数！
    template <typename T>
    void print(const T& item) const {
        cout << "📠 打印机吐出一张纸，上面写着: " << item << endl;
    }

    // 甚至可以在里面再套一个需要两个参数的泛型函数！
    template <typename T1, typename T2>
    void print_pair(const T1& first, const T2& second) const {
        cout << "📠 组合打印: [ " << first << " | " << second << " ]" << endl;
    }
};

int main() {
    UniversalPrinter printer;
    
    cout << "=== 测试万能打印机 ===" << endl;
    
    // 我们并没有指定什么 UniversalPrinter<int>，因为它依然是个普通类
    printer.print(9527);           
    printer.print(3.14159);        
    printer.print("魔法少女Lina"); 
    
    cout << "\n=== 测试组合打印 ===" << endl;
    printer.print_pair("玩家血量", 1500);
    printer.print_pair(99.9, "这是什么奇怪的匹配");

    return 0;
}
