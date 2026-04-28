# 2.7 定义并使用模板函数

## 一个模子，适配所有类型

重载虽好，但如果你要给 int、double、string... 每种类型各写一遍几乎相同的函数，还是很累。**函数模板（function template）**让你写一份"通用版"代码，编译器会根据实际使用的类型自动生成对应版本：

```cpp
template <typename T>
T max_of(T a, T b)
{
    return (a > b) ? a : b;
}
```

`T` 是一个**占位符**，代表"任意类型"。调用时编译器自动推断：

```cpp
cout << max_of(3, 7) << endl;       // T 是 int
cout << max_of(3.14, 2.71) << endl; // T 是 double
```

> 💡 模板是 C++ 最强大的特性之一。标准库（STL）里的 `vector`、`sort` 等全都是模板实现的。学好模板，就掌握了 C++ 的核心武器。
