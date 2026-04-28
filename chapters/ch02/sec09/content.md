# 2.9 设定头文件

## 组织代码：声明与定义的分离

当你的程序越写越大，所有函数堆在一个文件里会变得难以管理。C++ 的解决方案是把代码分成两种文件：

- **头文件（`.h`）**：存放函数的**声明**——告诉编译器"存在哪些函数，长什么样"
- **源文件（`.cpp`）**：存放函数的**定义**——实际的代码逻辑

```cpp
// math_utils.h —— 头文件
#ifndef MATH_UTILS_H
#define MATH_UTILS_H

int add(int a, int b);
int multiply(int a, int b);

#endif
```

```cpp
// math_utils.cpp —— 源文件
#include "math_utils.h"

int add(int a, int b) { return a + b; }
int multiply(int a, int b) { return a * b; }
```

使用时只需 `#include "math_utils.h"` 即可。

`#ifndef` / `#define` / `#endif` 叫做**头文件保护符（include guard）**，防止头文件被重复包含。这是标准做法，每个头文件都应该有。

> 💡 用尖括号 `<>` 包含的是**系统/标准库**的头文件（如 `<iostream>`），用双引号 `""` 包含的是**你自己写的**头文件。

## 🧪 动手试试

右边的代码展示了所有函数定义在同一个文件里的简单示例。你可以尝试把函数声明提取到头部，理解声明与定义的分离概念。
