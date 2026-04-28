# 4.8 实现一个 copy assignment operator

## 对象之间的赋值

当你写 `a = b;`（a 和 b 是同一个 class 的对象），C++ 会调用**拷贝赋值运算符（copy assignment operator）**。编译器会自动生成一个默认版本，逐个复制所有成员变量。

大多数情况下默认版本就够用了。但如果你的类管理了**动态内存**（用 `new` 分配的），就必须自己写，否则两个对象会指向同一块内存，导致一个被删了另一个也跟着出问题（这叫**浅拷贝问题**）。

```cpp
class MyString {
    char* data;
public:
    // 拷贝赋值运算符
    MyString& operator=(const MyString& other) {
        if (this != &other) {        // 防止自我赋值
            delete[] data;            // 释放旧内存
            data = new char[strlen(other.data) + 1];
            strcpy(data, other.data); // 深拷贝
        }
        return *this;
    }
};
```

> 💡 **三法则**：如果你的类需要自定义析构函数、拷贝构造函数、拷贝赋值运算符中的任何一个，通常三个都需要自定义。
