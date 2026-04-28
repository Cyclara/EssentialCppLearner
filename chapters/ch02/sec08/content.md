# 2.8 函数指针带来更大的弹性

## 把函数当作"参数"传来传去

前面我们学了变量可以存数据。但在 C++ 中，函数也有地址——我们可以用一个特殊的指针指向函数，然后像传递数据一样传递函数！

这叫做**函数指针**。它的最大用途是"让调用者决定用哪个函数"，而不是写死在代码里。

```cpp
// 定义两个函数
int add(int a, int b) { return a + b; }
int multiply(int a, int b) { return a * b; }

// 定义一个函数指针，指向"接受两个 int、返回 int"的函数
int (*operation)(int, int);

operation = add;         // 指向 add
cout << operation(3, 4); // 输出 7

operation = multiply;    // 改指向 multiply
cout << operation(3, 4); // 输出 12
```

最常见的应用场景：把函数指针当参数传给另一个函数，让它变得灵活可配置。

> 💡 函数指针语法看起来很吓人，初学阶段了解概念即可。以后学了 lambda 表达式会有更简洁的替代方案。

## 🧪 动手试试

写一个 `calculate(int a, int b, int (*op)(int, int))` 函数，让调用者决定做加法还是乘法。
