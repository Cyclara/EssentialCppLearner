# 6.8 Member Template Function

## 魔盒里的大魔术：模板里的模板

我们在 `6.1` 到 `6.4` 学习了 Class Template（也就是泛型类），在 `6.5` 学习了泛型的函数。
那如果**这两者套在一起**会怎么样呢？

想象你有一个普通的、甚至都不是泛型的类 `Printer`。你在 `Printer` 里写了一个方法去打印某样东西。但为了通用性，你不想把它写死成印 `int` 或 `string`，你想把这个成员函数写成泛型的。

这就是**成员模板函数（Member Template Function）**。

```cpp
class Printer {
public:
    // 这是一个普通的类，但它藏着一个泛型函数！
    template <typename T>
    void print(const T& item) {
        cout << "【打印机出图】" << item << endl;
    }
};

Printer p;
p.print(12345);      // 自动印出数字
p.print("Hello");    // 自动印出字符串
```

## 类是模板，里面的函数还是模板！

更极致的情况出现在标准库 STL 里：
类本身是一个模板（比如 `MyVector<T>`），但它内部的构造函数或者辅助函数，是另一个独立运作的模板！
这用来做什么呢？比如你的 `MyVector<string>`，你想把别人 `MyVector<const char*>`（C风格字符串对象）里面的东西一股脑复制过来！这就需要用到成员模板：

```cpp
// 外部模板 T
template <typename T>
class MyBox {
public:
    // 内部模板 U，专门接收外来的兼容类型
    template <typename U>
    void copy_from(const MyBox<U>& otherBox) {
        // ... 一些复杂的底层拷贝逻辑 ...
    }
};
```

初段的学习者不需要在这个阶段去手写复杂的内部模板互相推断。只要当你在看 STL 底层源码时，知道“噢，原来一个泛型类里面还可以再塞一个独立的泛型参数”，不会觉得两眼发晕被绕进去就足够了。

## 🧪 动手试试
阅读右侧代码。这是第六章的最后一节！体验一把“哪怕本体是个普通物体，也会施展变色龙魔法”的成员模板函数吧！
