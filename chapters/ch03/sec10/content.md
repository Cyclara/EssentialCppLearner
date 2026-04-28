# 3.10 使用 iostream Iterator

## 把输入输出也当成迭代器

STL 的泛型思想贯彻到底——连标准输入输出都可以用迭代器来操作！

- **`istream_iterator<T>`**：从输入流读取数据的迭代器
- **`ostream_iterator<T>`**：向输出流写入数据的迭代器

```cpp
#include <iterator>

// 从 cin 读取所有整数，直到输入结束
istream_iterator<int> in(cin), eof;
vector<int> v(in, eof);  // 用两个迭代器构造 vector

// 把 vector 内容输出到 cout，用空格分隔
ostream_iterator<int> out(cout, " ");
copy(v.begin(), v.end(), out);
```

这种写法虽然看着有点"高级"，但它展示了 STL 设计哲学的精髓：**一切皆迭代器**。输入是迭代器、输出是迭代器、容器也通过迭代器操作——算法只认迭代器，不关心数据从哪来、到哪去。

> 💡 恭喜你读完了第三章！你已经掌握了 STL 的三大支柱：容器、迭代器、算法。这三者的组合是 C++ 最强大的工具箱。
