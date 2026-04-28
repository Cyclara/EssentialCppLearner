# 3.7 使用 Map

## 键值对：通过"名字"查找数据

`map` 是一种**关联容器**，它把数据组织成**键值对（key-value）**的形式。你给一个键（key），它立刻还你对应的值（value）。就像字典——你查一个单词（键），得到它的解释（值）。

```cpp
#include <map>
map<string, int> scores;
scores["小明"] = 95;
scores["小红"] = 88;

cout << scores["小明"] << endl;  // 输出 95
```

遍历 map：
```cpp
for (auto& pair : scores) {
    cout << pair.first << ": " << pair.second << endl;
}
```

> 💡 map 内的元素会自动按**键的顺序**排列。查找效率是 O(log n)——非常快。
