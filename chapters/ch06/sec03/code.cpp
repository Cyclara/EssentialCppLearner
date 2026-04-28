// ========================================
// 6.3 Template 类型参数的处理
// 高效传参法则与便捷别名（typedef）
// ========================================
#include <iostream>
#include <string>
#include <vector>
using namespace std;

// 高效模板类范例
template <typename T>
class DataCarrier {
public:
    // 为内部泛型 T 创建通用的别名
    // 无论是谁在使用 DataCarrier，想要拿元素的类型，直接写 value_type 即可！
    typedef T value_type;
    typedef const T& const_req_type;

private:
    T payload;

public:
    // >>> 高效关键：使用 const_req_type (也就是 const T&) 传递参数！<<<
    // 因为即使 T 是一张 4k 画质的大图片，这样传也仅仅只耗费一个地址的时间！
    void load(const_req_type data) {
        payload = data;
        cout << "数据加载完毕！" << endl;
    }

    const_req_type get_payload() const {
        return payload;
    }
};

int main() {
    DataCarrier<string> carrier;
    
    // 我们甚至可以利用别名声明局部变量，显得极其专业！
    DataCarrier<string>::value_type msg = "绝密情报101";
    
    // 参数是按常量引用高效传递进去的
    carrier.load(msg);
    
    cout << "成功提取：" << carrier.get_payload() << endl;

    return 0;
}
