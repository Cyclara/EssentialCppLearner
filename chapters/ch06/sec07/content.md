# 6.7 以 Template 参数作为一种设计策略

## 模板不仅是工具，更是一种艺术

我们在 6.6 小节已经看到，模板不仅能吃“类型”，还能吃“数值”。那么，我们能给它喂点更高级的东西吗？

答案是：在高级 C++ 开发中，我们常常把**策略（一种专门的行为类）**作为参数喂给模板！

这就引出了鼎鼎大名的**Policy-Based Design（基于策略的设计）**。

## 什么是策略？

想象你要设计一个极品飞车里的 `Car` 模板。
一辆车有两个极其核心但又互相独立的功能组件：“引擎（加速行为）”和“悬挂（减震行为）”。

如果不用模板参数，你可能会在 `Car` 内部写死或者用虚函数来切换。
但如果我们把“引擎类型”和“悬挂类型”也作为泛型参数传进去呢？

```cpp
// 传入 EnginePolicy 和 SuspensionPolicy
template <typename EnginePolicy, typename SuspensionPolicy>
class Car {
private:
    EnginePolicy engine;
    SuspensionPolicy suspension;

public:
    void drive() {
        engine.accelerate();
        suspension.absorb_shock();
    }
};
```

## 极致的性能与自由

当我们真正在造车时，我们只要组合就行了：
```cpp
// 造一辆：拥有V8引擎和越野悬挂的车
Car<V8Engine, OffroadSuspension> monster_truck;

// 造一辆：拥有电动机和城市悬挂的车
Car<ElectricEngine, CitySuspension> cybertruck;
```

这不仅让你拥有了近乎无限的拼装可能性，最恐怖的是：**这一切全部发生在编译期**。因为没有用到继承里的那些虚函数多态（不需要虚函数表指针跳转），所以这辆拼装出来的车，跑起来就像你**为了它单独手写了一份高度定制的代码**一样快！

这，就是 C++ 模板作为架构设计策略时的神级威力所在。

## 🧪 动手试试
阅读右侧提供的这个“拼装车”的代码。通过策略组合，不需要写成百上千个虚函数重载，你就能随心所欲拼出无数种行为不同的强悍对象。
