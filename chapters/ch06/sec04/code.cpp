// ========================================
// 6.4 实现一个 Class Template
// 从零手写简易版 std::vector
// ========================================
#include <iostream>
#include <string>
using namespace std;

template <typename T>
class MyVector {
private:
    T* data;         // 底层指向一块内存列队的指针
    int capacity;    // 背包容量
    int current_idx; // 当前装到了第几个

public:
    // 构造函数：分配内存地盘
    MyVector(int size = 10) {
        capacity = size;
        data = new T[capacity];
        current_idx = 0;
    }

    // 析构函数：由于是 new 出来的数组，绝不能忘记 delete[]！
    ~MyVector() {
        delete[] data;
    }

    // 绝招：添加元素，用上了上一节的 const T&
    void push_back(const T& element) {
        if (current_idx < capacity) {
            data[current_idx] = element;
            current_idx++;
        } else {
            cout << "❌ 警告：装不下了！" << endl;
        }
    }

    // 提供用来遍历的接口
    int size() const { return current_idx; }

    // 用上节学的招数，虽然直接返回 T 会带来微小拷贝，
    //但在初学阶段这非常直观。
    T get(int index) const {
        return data[index];
    }
};

int main() {
    // 实例化一个装 string 的神盾局成员名单
    MyVector<string> avengers(5);
    avengers.push_back("钢铁侠");
    avengers.push_back("美国队长");
    avengers.push_back("雷神");
    
    cout << "=== 英雄名单 ===" << endl;
    for (int i = 0; i < avengers.size(); i++) {
        cout << "- " << avengers.get(i) << endl;
    }

    // 实例化一个装 int 的弹匣容量记录
    MyVector<int> ammo(3);
    ammo.push_back(30);
    ammo.push_back(45);
    ammo.push_back(0); // 空弹匣
    ammo.push_back(99); // 这个会触发塞不下的警告

    cout << "\n=== 弹匣情况 ===" << endl;
    for (int i = 0; i < ammo.size(); i++) {
        cout << "第 " << i+1 << " 枪：剩余子弹 " << ammo.get(i) << endl;
    }

    return 0;
}
