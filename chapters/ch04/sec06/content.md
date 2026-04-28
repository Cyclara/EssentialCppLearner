# 4.6 打造一个 Iterator Class

## 让你的类也能被遍历

STL 容器之所以能被 for 循环和泛型算法使用，是因为它们提供了**迭代器**。如果你自己设计一个容器类，也可以为它实现一个迭代器。

一个最简单的迭代器需要支持三个操作：
- `*`（解引用）：获取当前元素
- `++`（递增）：移到下一个元素
- `!=`（比较）：判断是否到达终点

```cpp
class IntRange {
    int start, stop;
public:
    IntRange(int s, int e) : start(s), stop(e) {}

    // 内嵌的迭代器类
    class Iterator {
        int current;
    public:
        Iterator(int v) : current(v) {}
        int operator*() { return current; }
        Iterator& operator++() { current++; return *this; }
        bool operator!=(const Iterator& other) { return current != other.current; }
    };

    Iterator begin() { return Iterator(start); }
    Iterator end() { return Iterator(stop); }
};
```

有了这个，你就可以用范围 for 循环了：
```cpp
for (int x : IntRange(1, 6)) {
    cout << x << " ";  // 输出 1 2 3 4 5
}
```

> 💡 这个例子展示了运算符重载（`*`、`++`、`!=`）和嵌套类的结合使用。初学阶段理解概念即可，后续章节会更深入。
