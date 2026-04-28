# 3.5 使用泛型算法

## 不用自己造轮子

STL 提供了大量**泛型算法**——排序、查找、计数、复制、替换……几乎所有常见操作都有现成的。它们定义在 `<algorithm>` 头文件中，可以作用于任何容器的迭代器区间。

```cpp
#include <algorithm>
vector<int> v = {5, 2, 8, 1, 9};

sort(v.begin(), v.end());              // 排序
auto it = find(v.begin(), v.end(), 8); // 查找
int c = count(v.begin(), v.end(), 2);  // 计数
```

常用泛型算法速查：

| 算法 | 功能 | 示例 |
|------|------|------|
| `sort` | 排序 | `sort(v.begin(), v.end())` |
| `find` | 查找 | `find(v.begin(), v.end(), 42)` |
| `count` | 计数 | `count(v.begin(), v.end(), 0)` |
| `reverse` | 反转 | `reverse(v.begin(), v.end())` |
| `accumulate` | 求和 | `accumulate(v.begin(), v.end(), 0)`（需 `<numeric>`）|
| `max_element` | 最大值 | `*max_element(v.begin(), v.end())` |

> 💡 泛型算法不关心你用的是 vector 还是 list——它只和迭代器打交道。这就是"泛型"的精髓。
