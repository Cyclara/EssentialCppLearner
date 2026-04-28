# 6.5 用 Function Template 打造全能的输出！

## 为什么输出函数也要用 Template？

在第 4 章我们学过，你可以通过重载 `<<` 运算符来让你的类直接支持 `cout <<`。
但如果我们要输出刚刚亲手打造的 `MyVector` 呢？`MyVector` 可不是一个普通的类，它是一个泛型类！既然它是泛型类，那么能够输出它的这个 `<<` 运算符重载，也必须顺理成章地变成一个**Function Template（函数模板）**！

## 实现一剑破万法的输出技

给 `MyVector` 重载输出运算符，我们不能像第 4 章那样只写具体的参数类型，我们需要把 `T` 继续传递下去。

```cpp
template <typename T>
ostream& operator<<(ostream& os, const MyVector<T>& vec) {
    os << "[";
    for (int i = 0; i < vec.size(); i++) {
        os << vec.get(i);
        if (i < vec.size() - 1) os << ", "; // 不是最后一个元素就打印逗号
    }
    os << "]";
    return os;
}
```

瞧，这就是 `Function Template` 的威力。
只要你的这段代码一贴上去，不管是装满英雄名字的 `MyVector<string>`，还是装满剩余子弹数的 `MyVector<int>`，都可以直接被 `cout <<` 完美的打印出来！
你用一个模板函数，完美地“包裹”住了一个模板类！

## 🧪 动手试试
右侧代码展示了把上面的泛型 `operator<<` 拼接到我们 6.4 节代码上的表现效果。你会发现原来的手动 for 循环被我们抛弃了，现在一切都变得像系统原生功能一样流畅。
