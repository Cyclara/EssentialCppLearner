# 5.9 在派生类中定义一个虚函数

## 差点“失联”的虚函数

现在我们知道，要实现多态，必须在基类声明虚函数，然后在子类去重写它。

但是，这中间隐藏着一个经典的陷阱：“同名不同参”导致多态失败。

假设基类规定了一个叫 `speak(int volume)` 的虚函数：
```cpp
class Animal {
public:
    virtual void speak(int volume) const { ... }
};
```
到了子类里，你马虎了，把参数写成了 `double`（或者忘了写后面的 `const`）：
```cpp
class Cat : public Animal {
public:
    // 注意！参数变成了 double！或者是漏掉了 const
    void speak(double volume) { ... }
};
```
这会导致什么后果？
C++ 会认为你是**新写了一个完全不相干的函数**，而不是去覆盖（ override ）那个作为契约存在的虚函数！多态，就这样不知不觉地“失联”了。更气人的是，编译器可能一句报错都不会给你，你的程序看似能运行，但死活跑不出多态的效果。

## 救世主：`override` 关键字

为了挽救无数抓狂的程序员，C++11 引入了 **`override`** 关键字。它是面向对象编程的强制质检员。

把 `override` 加在子类的虚函数后面：
```cpp
class Cat : public Animal {
public:
    void speak(double volume) override { ... }
};
```
这个时候，编译器就会严格去查：“老爸有没有一个叫 `speak` 且参数刚好是 `double` 并且不是 `const` 的虚函数？”一旦发现对不上，编译器会立刻抛出红色报错：**“老爸根本没发过这个命令，你重写个什么劲！”**

> 💡 **最佳实践**：从今天起，只要你想覆盖父类的虚函数，就把它加上 `override` 结尾。这不是可选项，这就是保命法宝。

## 🧪 动手试试
右边的代码特意留了一个“不小心写错签名”的陷阱。当你为它加上 `override` 这个护身符后，看看编译器有多尽责吧。
