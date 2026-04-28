// ========================================
// 1.6 指针带来弹性
// 体验指针的基本操作
// ========================================
#include <iostream>
using namespace std;

int main()
{
    // 定义一个普通变量
    int treasure = 100;
    cout << "宝箱里有 " << treasure << " 金币" << endl;
    cout << "宝箱的地址是：" << &treasure << endl;

    // 定义一个指针，让它指向 treasure
    int* map = &treasure;
    cout << "\n藏宝图（指针）记录的地址：" << map << endl;
    cout << "按照藏宝图找到的金币数：" << *map << endl;

    // 通过指针修改原始变量的值
    *map = 200;
    cout << "\n通过藏宝图往宝箱里又加了金币！" << endl;
    cout << "现在宝箱里有 " << treasure << " 金币" << endl;

    // 展示数组与指针的关系
    cout << "\n===== 数组与指针 =====" << endl;
    int scores[] = {90, 85, 78, 92, 88};

    for (int i = 0; i < 5; i++) {
        cout << "scores[" << i << "] = " << *(scores + i)
             << "  (地址：" << (scores + i) << ")" << endl;
    }

    return 0;
}
