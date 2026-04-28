"""
常见报错模式规则库
"""
import re
from dataclasses import dataclass
from typing import List, Optional

@dataclass
class ErrorTranslation:
    pattern: re.Pattern
    category: str
    plain_zh: str
    hint: List[str]
    example_fix: str = ""

def rule(regex_str, cat, zh, hints, ex=""):
    return ErrorTranslation(re.compile(regex_str), cat, zh, hints, ex)

ERROR_DB = [
    rule(r"expected ';' before", "语法错误", "缺个分号！", ["检查标出的那一行，或者它的上一行末尾，是不是漏了英语半角的分号 ';'。"], "修改前：int a = 1\n修改后：int a = 1;"),
    rule(r"was not declared in this scope", "未声明", "使用了我不认识的变量或函数！", ["这个名字可能是拼写错了，注意 C++ 区分大小写。", "或者你还没定义就开始用了？", "如果是标准库的东西比如 cout、string，看看是不是忘了 #include 或者 using namespace std;？"], "修改前：cout << \"hello\";\n修改后：std::cout << \"hello\";"),
    rule(r"no match for 'operator<<'", "类型错误或没引入头文件", "cout 不知道怎么输出这种类型！", ["如果是自定义类型，可能没有重载 <<。", "如果是 string 等类型，注意有没有 #include <string>。"], ""),
    rule(r"undefined reference to `main'", "链接错误", "程序没有入口函数！", ["每个可执行的 C++ 程序都必须有一个叫做 main 的函数。", "看看是不是把 main 拼成了 Main 或者是 mian？"], "修改前：int mian() {}\n修改后：int main() {}"),
    rule(r"invalid conversion from .* to .*", "类型不匹配", "数据类型对不上！", ["你正在试图把一种类型的数据塞给另一种类型的变量，它们不兼容。", "是不是传给函数的参数类型错了？"], ""),
    rule(r"stray '\\\d+' in program", "字符错误", "代码里混入了非法符号（比如中文全角标点）！", ["比如中文的引号、逗号、或者全角空格。", "删除报错的那一行代码附近的可疑符号，切换成英文输入法重新打一次。"], ""),
    rule(r"stray '.*' in program", "字符错误", "同上，有非法符号进入了代码。", ["切换为英文半角重新打代码！"], ""),
    rule(r"missing terminating \" character", "语法错误", "字符串少了一半的双引号！", ["双引号必须成对出现！如果在中间换行，也会导致这个问题。"], "修改前：string s = \"hello;\n修改后：string s = \"hello\";"),
]

def analyze_error(stderr_output: str):
    """
    匹配输出日志，返回所有包含文件行号信息的错误
    格式：(line_num, match, ErrorTranslation)
    """
    results = []
    lines = stderr_output.split('\n')
    for line in lines:
        if "error:" in line:
             line_match = re.search(r':(\d+):\d+: error:', line)
             line_num = int(line_match.group(1)) if line_match else None
             
             matched_rule = None
             for r in ERROR_DB:
                 if r.pattern.search(line):
                     matched_rule = r
                     break
             if matched_rule:
                 results.append((line_num, line.strip(), matched_rule))
    return results
