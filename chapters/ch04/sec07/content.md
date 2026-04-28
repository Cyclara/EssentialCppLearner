# 4.7 合作关系必须建立在友谊的基础上

## friend：打破封装的"特权通行证"

封装很好，但有时候两个类需要紧密合作，互相访问对方的 private 数据。如果什么都通过 public 接口去做，代码会变得又啰嗦又低效。

C++ 提供了 **`friend`** 机制——你可以把另一个函数或类声明为自己的"朋友"，允许它直接访问你的 private 成员：

```cpp
class Wallet {
    friend void check_balance(const Wallet& w);  // 声明友元函数
private:
    double money = 100.0;
};

void check_balance(const Wallet& w) {
    cout << "余额：" << w.money << endl;  // 可以直接访问 private！
}
```

也可以让整个类成为朋友：
```cpp
class Wallet {
    friend class Bank;  // Bank 类可以访问 Wallet 的所有 private 成员
    // ...
};
```

> ⚠️ **friend 会破坏封装**，应该谨慎使用。只在两个类确实有紧密关系时才用，不要滥用——否则 private 就形同虚设了。
