# 4.1 如何实现一个 Class

## 从"散装数据"到"打包发货"

前几章里，我们定义了各种变量和函数——但它们都是"散装"的。比如要描述一个学生，你可能写了 `string name`、`int age`、`double score`，再写几个函数处理这些数据。变量和函数之间的关系全靠程序员自己在脑子里记着。

**Class（类）** 就是把"数据"和"操作这些数据的函数"**打包在一起**的机制。你可以把它想象成一张"设计图纸"——按照这张图纸制造出来的每个产品叫做**对象（object）**。

## 定义第一个 class

```cpp
class Student {
public:    // 公开的部分——外界可以访问
    string name;
    int age;
    double score;

    // 成员函数——属于这个 class 的操作
    void introduce() {
        cout << "我叫" << name << "，今年" << age
             << "岁，成绩" << score << "分。" << endl;
    }

    bool is_passed() {
        return score >= 60.0;
    }
};
```

关键概念：
- **成员变量（member data）**：class 内的数据，如 `name`、`age`、`score`
- **成员函数（member function）**：class 内的函数，如 `introduce()`、`is_passed()`
- **`public`**：访问控制，表示这些成员可以从 class 外部访问
- 别忘了 class 定义结尾的**分号 `;`**！

## 使用 class 创建对象

```cpp
Student s1;            // 创建一个 Student 对象
s1.name = "小明";      // 用 . 运算符访问成员
s1.age = 18;
s1.score = 92.5;
s1.introduce();        // 调用成员函数
```

## public vs private：保护你的数据

好的 class 设计不应该让外界随意修改内部数据。想象你的银行账户——余额应该只能通过"存款"和"取款"操作来改变，而不是让任何人直接改数字。

**`private`** 关键字标示"只有 class 自己的成员函数才能访问"的部分：

```cpp
class BankAccount {
private:           // 外界不能直接访问
    double balance;

public:            // 外界通过这些接口操作
    void deposit(double amount) {
        if (amount > 0) balance += amount;
    }

    double get_balance() {
        return balance;
    }
};
```

> 💡 这种"隐藏数据、暴露接口"的设计思想叫做**封装（encapsulation）**。它是面向对象编程最重要的原则之一——让 class 自己管理自己的数据完整性，不让外部代码搞破坏。

## 🧪 动手试试

1. 修改示例中的 Student 类，把成员变量改成 private，然后提供 public 的 `set_score()` 和 `get_score()` 函数。
2. 在 `set_score()` 中加入检查：分数必须在 0~100 之间，超出范围的拒绝设置。
