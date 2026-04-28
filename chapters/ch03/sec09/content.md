# 3.9 如何使用 Iterator Inserter

## 插入迭代器：向容器里"灌"数据

有时候你需要把算法的输出结果放进一个容器里，但容器可能还没有足够的空间。**插入迭代器（inserter）**解决了这个问题——它每次"写入"时，会自动在容器中插入新元素。

三种插入迭代器（定义在 `<iterator>` 中）：

| 名称 | 插入位置 |
|------|----------|
| `back_inserter(c)` | 尾部（调用 push_back） |
| `front_inserter(c)` | 头部（调用 push_front） |
| `inserter(c, pos)` | 指定位置 |

```cpp
#include <iterator>
vector<int> src = {1, 2, 3};
vector<int> dst;
copy(src.begin(), src.end(), back_inserter(dst));
// dst 现在是 {1, 2, 3}
```

> 💡 `copy` 算法配合 `back_inserter`，可以在不预分配空间的情况下把一个容器的内容复制到另一个。
