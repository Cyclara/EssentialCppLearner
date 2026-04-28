# 4.9 实现一个 function object

## 让对象像函数一样被调用

**函数对象（function object / functor）**是一个重载了 `()` 运算符的类。它的实例可以像普通函数一样被"调用"：

```cpp
class Multiplier {
    int factor;
public:
    Multiplier(int f) : factor(f) {}

    int operator()(int x) const {
        return x * factor;
    }
};

Multiplier triple(3);
cout << triple(10);  // 输出 30——看起来像调用函数！
```

函数对象相比普通函数的优势：它可以**携带状态**（比如上面的 `factor`）。这让它成为泛型算法中自定义行为的利器：

```cpp
vector<int> v = {1, 2, 3, 4, 5};
transform(v.begin(), v.end(), v.begin(), Multiplier(10));
// v 变成 {10, 20, 30, 40, 50}
```

> 💡 C++11 的 **lambda 表达式**是函数对象的简洁替代，但理解函数对象有助于你理解 lambda 的底层原理。
