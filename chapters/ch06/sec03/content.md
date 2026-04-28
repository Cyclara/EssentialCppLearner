# 6.3 Template 类型参数的处理

## 作为参数传递时的讲究

当我们在写使用普通变数的函数时，如果想省点内存空间，我们常常用“引用传递（pass by reference）”：`void do_something(const HugeData& data)`。

**在模板的世界里，这件事变得同样重要，甚至更重要！**

当我们在 `template <typename T>` 下游写函数，并且要用到 `T` 类型的参数时，你绝不能自作主张把它写成按值传递（Pass by Value）！
```cpp
// 糟糕的做法
template <typename T>
void some_func(T arg) { ... }
```
为什么糟糕？试想一下，如果未来有人用 `vector<string>` 替换了你的 `T`，那每次调用这个函数，编译器都会在后台悄悄复制一整个巨大的 Vector 给你传进来！卡顿往往就是这么产生的。

**正确的做法是：由于你不知道 `T` 究竟会是简单数字还是庞大容器，请始终默认使用 `const 引用传递`：**

```cpp
// 最稳妥的通用传参方法
template <typename T>
void some_func(const T& arg) { ... }
```

## 在类模板里定义自己的类型（typedef）

当你使用别人的模板时，比如 `vector<int>`，你想知道它的迭代器长什么样，不用去死记硬背它内部那复杂的推导结果。STL 容器早就在里面为你备好了一份现成的名称映射表，就是利用 `typedef` 实现的。

在你自己的模板类里，也强烈建议提供这样的贴心功能：
```cpp
template <typename T>
class MyArray {
public:
    // 给外部使用者一个方便的代号
    typedef T value_type;
    typedef T* pointer;
    typedef T& reference;
    ...
};

// 于是用户可以这么简单地推断：
MyArray<string>::value_type variable = "Hello"; 
```
这对于高度复杂的泛型算法（像是前面章节提到过的），起到了至关重要的纽带作用。

## 🧪 动手试试
阅读右边的代码，留意参数是怎么通过 `const T&` 平安传递而不折损性能的。
