// ========================================
// 6.5 以 Function Template 打造输出运算符
// 真正强大的自定义打印机制
// ========================================
#include <iostream>
#include <string>
using namespace std;

// 【前置提示】如果要将泛型函数设为泛型类的 friend，
// 需要按如下的特殊写法（声明）才能正确运作：
template <typename T> class MyVector; 
template <typename T> ostream& operator<<(ostream& os, const MyVector<T>& vec);

template <typename T>
class MyVector {
    // 授予泛型函数以 friend 权限，允许它访问私有数据！
    // 注意结尾的 <T>，这是规定写法
    friend ostream& operator<< <T>(ostream& os, const MyVector<T>& vec);

private:
    T* data;         
    int capacity;    
    int current_idx; 

public:
    MyVector(int size = 10) : capacity(size), current_idx(0) {
        data = new T[capacity];
    }
    ~MyVector() { delete[] data; }

    void push_back(const T& element) {
        if (current_idx < capacity) data[current_idx++] = element;
    }
    int size() const { return current_idx; }
};

// =====================================
// 实现！泛型的重载输出符
// =====================================
template <typename T>
ostream& operator<<(ostream& os, const MyVector<T>& vec) {
    os << "[ ";
    for (int i = 0; i < vec.current_idx; i++) { // 因为是朋友，所以敢直接用私有的 current_idx!
        os << vec.data[i];
        if (i < vec.current_idx - 1) os << ", "; 
    }
    os << " ]";
    return os;
}

int main() {
    MyVector<string> avengers(5);
    avengers.push_back("钢铁侠");
    avengers.push_back("雷神");
    
    MyVector<int> ammo(4);
    ammo.push_back(30); ammo.push_back(12); ammo.push_back(0); 
    
    // 👇 见证奇迹：不管是装字符串还是整型的对象，一律完美打印！
    cout << "英雄阵容：" << avengers << endl;
    cout << "弹药情况：" << ammo << endl;

    return 0;
}
