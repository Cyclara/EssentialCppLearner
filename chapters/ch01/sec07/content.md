# 1.7 文件的读写

## 数据不能只活在屏幕上

到目前为止，我们所有的数据都是"一次性"的——程序一关，输入的名字、算出的平均分，全部灰飞烟灭。就好像你精心做了一顿饭，吃完就没了，连菜谱都没留下。

如果想让数据**持久保存**，我们需要把它写进文件里。下次打开程序时，再从文件里读出来。这就是**文件的读写**——让你的程序学会"记笔记"和"查笔记"。

## 准备工作：fstream 头文件

C++ 的文件操作由 **`fstream`** 库提供。其中有两个最核心的工具：

- **`ofstream`**："o" 代表 output，负责**写文件**（数据从程序流向文件）
- **`ifstream`**："i" 代表 input，负责**读文件**（数据从文件流向程序）

```cpp
#include <fstream>
```

## 写入文件：把数据存下来

用 `ofstream` 写文件，跟用 `cout` 输出到屏幕几乎一模一样——只不过数据的目的地从屏幕变成了文件：

```cpp
#include <fstream>
#include <iostream>
using namespace std;

int main()
{
    // 创建一个写文件对象，指定文件名
    ofstream outfile("diary.txt");

    if (!outfile) {
        cout << "无法创建文件！" << endl;
        return 1;
    }

    outfile << "今天是学习 C++ 的第一天。" << endl;
    outfile << "我学会了变量、循环和数组！" << endl;

    outfile.close();   // 写完记得关闭文件
    cout << "日记已保存到 diary.txt！" << endl;

    return 0;
}
```

程序运行后，当前目录下就会多出一个 `diary.txt` 文件，里面有你刚才写入的两行文字。

> 💡 使用 `ofstream` 创建文件时，如果文件已经存在，默认会被**覆盖**。如果想在文件末尾追加内容而不是覆盖，可以这样写：`ofstream outfile("diary.txt", ios::app);`

## 读取文件：把数据取回来

用 `ifstream` 读文件也很直觉，跟用 `cin` 从键盘读输入异曲同工：

```cpp
ifstream infile("diary.txt");

if (!infile) {
    cout << "文件不存在！" << endl;
    return 1;
}

string line;
while (getline(infile, line)) {
    cout << line << endl;
}

infile.close();
```

这段代码用 `getline()` 一行一行地读取文件内容，直到读完为止。`getline` 比 `>>` 运算符好用在于它可以读取包含空格的整行文字。

## 检查文件是否成功打开

文件操作有时会失败——比如文件不存在、没有读写权限、磁盘已满等。所以**打开文件后一定要检查是否成功**：

```cpp
ifstream infile("data.txt");
if (!infile) {
    cout << "打开文件失败！" << endl;
    return 1;
}
```

这是一个好习惯，能帮你避免很多莫名其妙的运行时错误。

## 实际应用：简易记事本

把读写结合起来，我们就能做一个迷你记事本了——用户输入内容保存到文件，下次还能读出来：

```cpp
// 写入模式
ofstream outfile("notes.txt");
string input;
cout << "请输入一条笔记（输入 quit 结束）：" << endl;
while (getline(cin, input)) {
    if (input == "quit") break;
    outfile << input << endl;
}
outfile.close();
```

## 🧪 动手试试

1. 运行右边的示例程序，先写入几条笔记，然后读取并显示。
2. 修改程序，让它记录每条笔记的"写入时间"（可以用简单的编号代替）。
3. 尝试用 `ios::app` 模式，多次运行程序，看看文件内容是不是在不断追加。
