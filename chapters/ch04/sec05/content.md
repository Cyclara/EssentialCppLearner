# 4.5 静态类成员

## 属于"全班"而非"个人"的数据

普通成员变量是每个对象各一份——小明有小明的成绩，小红有小红的成绩。但有些数据是所有对象共享的，比如"一共创建了多少个学生对象"。

**`static`** 成员变量属于**整个类**，而不是某个具体对象。所有对象共享同一份：

```cpp
class Student {
    string name;
    static int total_count;  // 所有 Student 共享

public:
    Student(string n) : name(n) { total_count++; }
    static int get_count() { return total_count; }
};

int Student::total_count = 0;  // 必须在类外初始化
```

**`static` 成员函数**同理——它不依赖任何具体对象，可以直接通过类名调用：

```cpp
cout << Student::get_count();  // 不需要创建对象也能调用
```

> ⚠️ static 成员函数中**没有 this 指针**，因此不能访问非 static 的成员变量。
