# 7.3 提炼异常

## 不要乱扔垃圾！设计规范的异常类

在前面的例子里，我们遇到了危险就开始乱扔东西：有时候抛出一个字符串（`throw "出错了"`），有时候抛出一个数字（`throw 404`）。
这种随地大小便的行为放在小项目里还能忍，如果放在大型游戏甚至系统内核里，这会让接盘的 `catch` 编织网直接崩溃——你到底会扔什么玩意儿过来？

于是，C++ 大佬们规定：**永远不要扔基本类型！建立专门的异常类！**

就像处理面向对象那样，我们可以设计一个专门用于报告错误的类（甚至是继承体系！），将“究竟发生了什么事”封装起来。

```cpp
// 设计一个异常类
class NetworkException {
private:
    string error_msg;
    int error_code;

public:
    NetworkException(int code, string msg) : error_code(code), error_msg(msg) {}
    
    // 给接锅侠提供一个详细报告
    string get_details() const {
        return "网络故障 [代号 " + to_string(error_code) + "] : " + error_msg;
    }
};
```

抛出异常的时候，优雅地扔出这个类的对象：
```cpp
throw NetworkException(404, "远端服务器断开连接");
```

接异常的时候，也显得专业无比（一定要用**引用传递**接）：
```cpp
catch (const NetworkException& ex) {
    cout << "系统警告：" << ex.get_details() << endl;
}
```

> 💡 **为什么要用 `const &` 接异常？**
如果按照传值（`catch (NetworkException ex)`）去接，当异常从底层抛射出来时，系统需要给它弄一个副本（拷贝）。这不仅浪费性能，如果是从多态派生出的子类异常，还会发生致命的**切片问题（Slicing）**，把子类异常的特色全砍光！所以，永远用引用接异常。

## 🧪 动手试试
右侧代码展示了异常如何从“野路子”进化成由类严密包装的正统军。
