# 3.6 如何设计一个泛型算法

## Function Object：让算法更灵活

泛型算法的强大之处在于，很多算法可以接受一个**函数对象（function object）**作为参数，让你自定义行为。比如 `sort` 默认从小到大排，但你可以传个函数让它从大到小排：

```cpp
bool descending(int a, int b) { return a > b; }
sort(v.begin(), v.end(), descending);  // 从大到小
```

STL 还预定义了一些函数对象，在 `<functional>` 头文件中：

```cpp
#include <functional>
sort(v.begin(), v.end(), greater<int>());  // 用预定义的"大于"
```

> 💡 函数对象（也叫仿函数）是一个重载了 `()` 运算符的对象。它可以像函数一样被调用，但比函数指针更灵活。这是 C++ 泛型编程的核心机制之一。
