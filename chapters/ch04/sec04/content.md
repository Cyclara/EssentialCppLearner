# 4.4 什么是 this 指针

## 对象的"自我意识"

当你调用一个成员函数时，比如 `s1.introduce()`，函数怎么知道要操作的是 `s1` 的数据而不是 `s2` 的？答案是：每个成员函数内部都有一个隐藏的指针叫 **`this`**，它指向调用这个函数的那个对象。

```cpp
class Box {
    int size;
public:
    Box(int size) {
        this->size = size;  // 用 this-> 区分成员变量和参数
    }

    Box& grow(int amount) {
        size += amount;
        return *this;  // 返回自身的引用，支持链式调用
    }
};
```

`this` 最常见的两个用途：
1. **参数名和成员名冲突时**，用 `this->` 明确表示"我要的是成员变量"
2. **返回对象自身**（`return *this;`），实现链式调用：`box.grow(1).grow(2).grow(3);`

> 💡 `this` 是一个指针，类型是 `ClassName*`。在 const 成员函数中，它变成 `const ClassName*`。
