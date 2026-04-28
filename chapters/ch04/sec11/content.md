# 4.11 指针，指向 Class Member Function

## 成员函数指针

在 2.8 节我们学过普通函数的指针。成员函数也可以有指针，但语法更复杂一些，因为成员函数必须通过对象来调用。

声明一个指向成员函数的指针：

```cpp
class Calculator {
public:
    int add(int a, int b) { return a + b; }
    int sub(int a, int b) { return a - b; }
    int mul(int a, int b) { return a * b; }
};

// 声明成员函数指针
int (Calculator::*op)(int, int);

Calculator calc;
op = &Calculator::add;       // 指向 add
cout << (calc.*op)(3, 4);    // 输出 7，通过对象调用

op = &Calculator::mul;       // 切换到 mul
cout << (calc.*op)(3, 4);    // 输出 12
```

关键语法：
- `类名::*指针名`：声明
- `&类名::函数名`：取地址
- `(对象.*指针名)(参数)`：通过对象调用
- `(指针->*指针名)(参数)`：通过指针调用

> 💡 成员函数指针在日常编码中不太常用，但它是理解 C++ 底层机制的重要一环。在回调系统、命令模式等设计模式中偶尔会用到。初学阶段了解即可。

## 🧪 动手试试

运行右边的代码，用一个数组存储多个成员函数指针，实现一个简单的"计算器菜单"。

> 💡 恭喜你完成了第四章！你已经掌握了 class 的核心知识：封装、构造/析构、const/mutable、this、static、friend、运算符重载。这些是 C++ 面向对象编程的地基！
