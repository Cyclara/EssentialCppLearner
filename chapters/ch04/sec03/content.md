# 4.3 何谓 mutable 和 const

## 保护对象不被意外修改

当你把一个对象声明为 `const` 时，意味着"这个对象创建后就不准改了"。但问题来了——你连调用它的成员函数都可能被编译器拦住，因为编译器不知道你的函数会不会偷偷修改数据。

解决方案是把不修改数据的成员函数标记为 **`const`**：

```cpp
class Circle {
private:
    double radius;
public:
    Circle(double r) : radius(r) {}

    // const 成员函数——承诺不修改任何成员变量
    double area() const {
        return 3.14159 * radius * radius;
    }

    void set_radius(double r) {  // 非 const，会修改数据
        radius = r;
    }
};
```

```cpp
const Circle c(5.0);
cout << c.area();       // OK，area() 是 const 的
// c.set_radius(10);    // 错误！const 对象不能调用非 const 函数
```

## mutable：const 中的例外

偶尔你有一个成员变量，即使在 `const` 函数中也需要修改——比如一个"访问计数器"。用 **`mutable`** 标记它：

```cpp
class Data {
    mutable int access_count = 0;  // 允许在 const 函数中修改
    int value;
public:
    int get_value() const {
        access_count++;  // OK，因为是 mutable
        return value;
    }
};
```

> 💡 `const` 是对调用者的承诺——"我不会改你的数据"。养成给所有不修改数据的成员函数加 `const` 的好习惯。
