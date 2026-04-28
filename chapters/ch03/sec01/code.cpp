// 3.1 指针算术运算
#include <iostream>
using namespace std;

int* my_find(int* begin, int* end, int target) {
    for (int* p = begin; p != end; ++p)
        if (*p == target) return p;
    return end;
}

int main() {
    int arr[] = {15, 42, 8, 23, 99, 7, 56};
    int size = 7;

    cout << "数组内容：";
    for (int i = 0; i < size; i++) cout << arr[i] << " ";
    cout << endl;

    cout << "请输入要查找的数字：";
    int target; cin >> target;

    int* result = my_find(arr, arr + size, target);
    if (result != arr + size)
        cout << "找到了！位于第 " << (result - arr) << " 个位置（从0开始）" << endl;
    else
        cout << "没找到~" << endl;
    return 0;
}
