# 4.10 重载 iostream 运算符

## 让你的类也能用 cout 和 cin

当你写 `cout << 42` 或 `cout << "hello"` 时，`<<` 运算符已经为内置类型和 string 做好了重载。但如果你有一个自定义的 class，直接 `cout << myObj` 是行不通的——编译器不知道怎么输出你的对象。

解决办法是**重载 `<<` 和 `>>` 运算符**：

```cpp
class Point {
    int x, y;
public:
    Point(int x, int y) : x(x), y(y) {}

    // 声明为 friend，这样它才能访问 private 成员
    friend ostream& operator<<(ostream& os, const Point& p);
    friend istream& operator>>(istream& is, Point& p);
};

ostream& operator<<(ostream& os, const Point& p) {
    os << "(" << p.x << ", " << p.y << ")";
    return os;   // 返回 os 以支持链式调用
}

istream& operator>>(istream& is, Point& p) {
    is >> p.x >> p.y;
    return is;
}
```

现在你就可以像对待内置类型一样使用了：
```cpp
Point p(3, 4);
cout << "坐标是：" << p << endl;  // 输出：坐标是：(3, 4)
```

> 💡 返回 `ostream&` / `istream&` 是为了支持**链式调用**：`cout << a << b << c;`。这是运算符重载中的标准做法。
