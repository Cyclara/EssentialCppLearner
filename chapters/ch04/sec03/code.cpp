// 4.3 const 与 mutable
#include <iostream>
using namespace std;

class Counter {
    mutable int read_count = 0;
    int value;
public:
    Counter(int v) : value(v) {}
    int get_value() const {
        read_count++;
        return value;
    }
    int get_reads() const { return read_count; }
    void set_value(int v) { value = v; }
};

int main() {
    const Counter c(42);
    cout << "值：" << c.get_value() << endl;
    cout << "值：" << c.get_value() << endl;
    cout << "值：" << c.get_value() << endl;
    cout << "被读取了 " << c.get_reads() << " 次" << endl;
    // c.set_value(100);  // 编译错误！const 对象不能调用非 const 函数
    return 0;
}
