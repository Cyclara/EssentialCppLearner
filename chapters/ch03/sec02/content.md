# 3.2 了解 Iterator（泛型指针）

## 迭代器：指针的高级替身

指针可以遍历数组，但它只能用于连续内存（数组）。如果是链表、树这类数据结构呢？标准库设计了**迭代器（iterator）**——它的用法跟指针几乎一样，但可以适配任何容器。

```cpp
vector<int> v = {10, 20, 30, 40};
vector<int>::iterator it = v.begin();  // 指向第一个元素

cout << *it << endl;   // 10（解引用，跟指针一样）
++it;                   // 移到下一个
cout << *it << endl;   // 20
```

- `v.begin()`：返回指向第一个元素的迭代器
- `v.end()`：返回指向**最后一个之后**的迭代器（哨兵）

用迭代器遍历 vector：
```cpp
for (vector<int>::iterator it = v.begin(); it != v.end(); ++it) {
    cout << *it << " ";
}
```

> 💡 C++11 引入了 **`auto`** 关键字，让你不用写那么长的类型名：`for (auto it = v.begin(); ...)`
