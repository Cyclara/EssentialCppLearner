# 6.2 Class Template 的定义

## 如何念出这句魔法咒语？

我们上一节已经初步见识过了。现在，我们来仔细看看怎么打造一个正规的 Class Template。

要定义类模板，你必须在类的定义正前方加上这个：
```cpp
template <typename T>
```
或者
```cpp
template <class T>
```
这两者在定义类的类型参数时是完全等价的！（`typename` 是后来加进 C++ 标准的，因为看起来更直白：意思就是告诉编译器，后面的这个变量名叫 T 的家伙，代表某种**类型名称（type name）**）。

## 当成员函数定义在类外面时...

如果你把类的函数定义全塞在 `{}` 里面，那是没问题的。但如果我们把函数的实现写在外面，你的语法会变得非常“刺眼”：

```cpp
template <typename T>
class StatusMonitor {
public:
    void print_status(T current_status);
};

// 在类外部实现函数：
template <typename T>  // 每次写外面的实现，都得重新念一遍这句咒语！
void StatusMonitor<T>::print_status(T current_status) {
    // 函数体
}
```

注意到了吗？有两个最容易写错的地方：
1. 每一段属于这个模板类的外部函数实现，头上都要挂着 `template <typename T>`。
2. 作用域必须写成 `StatusMonitor<T>::`，必须带上 `<T>` 这个尾巴！因为它不仅是一个基类，它是一个被泛化的模板。

> 💡 **这玩意其实不是实体代码**
编译器在看到 `template` 开头的代码时，它**不会马上编译**它！编译器把它当成一份“制模草图”。直到真有别人写出类似于 `StatusMonitor<int>` 这行代码时，编译器才会照着这份草图，现场为你赶制一份全都是 `int` 的真实代码。这叫做**模板实例化（Template Instantiation）**。
