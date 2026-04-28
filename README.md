# Essential C++ 学习器

基于 PySide6 的 Windows 桌面 C++ 学习程序，融合 **AVG 视觉小说 + 代码编辑器 + 编译器**。面向零基础新手，边读讲解、边敲代码、边运行，循序渐进掌握 C++ 基础。

## 下载

👉 **[下载最新版本](../../releases/latest)**

- **EssentialCppLearner-Portable.zip** — 绿色便携版，解压双击即用
- **EssentialCppLearner-Setup.exe** — 安装版，带向导

系统要求：Windows 10/11 64 位，无需安装编译器或 Python。

## 特色

- **AVG 对话式教学** — 打字机效果、角色立绘、多段对话队列，像玩视觉小说一样学 C++
- **内置代码编辑器** — 行号显示、C++ 语法高亮、一键编译运行
- **报错翻译成人话** — g++ 的原生报错自动翻译为新手友好的提示
- **经验值 & 成就系统** — 阅读、编译、修改代码都能获得 XP，升级解锁成就
- **零配置开箱即用** — MinGW 编译器随安装包分发，无需手动配置环境
- **交互式终端** — 支持 `std::cin` 输入，程序运行时可以直接交互

## 技术栈

| 层 | 技术 |
|---|------|
| 框架 | Python 3.12 + PySide6 |
| 编辑器 | QPlainTextEdit + 自写行号栏 + CppHighlighter |
| 编译器 | MinGW-w64 (GCC 15.2)，随程序分发 |
| 打包 | PyInstaller + Inno Setup |
| 样式 | QSS 暗色主题 |

## 项目结构

```
├── main.py                  # 程序入口
├── ui/
│   ├── main_window.py       # 主窗口（聚合所有组件）
│   ├── avg_box.py           # AVG 对话引擎（打字机、立绘）
│   ├── code_editor.py       # 代码编辑器（行号、高亮）
│   ├── highlighter.py       # C++ 语法高亮器
│   ├── terminal.py          # 交互式终端（支持 stdin）
│   ├── error_translator.py  # 编译报错翻译
│   ├── md_renderer.py       # Markdown 渲染
│   ├── toast.py             # 成就/提示弹窗
│   └── mode_bar.py          # 模式切换栏
├── core/
│   ├── compiler_bootstrap.py # 编译器定位
│   ├── error_db.py           # 常见报错模式库
│   ├── file_manager.py       # 文件/模板管理
│   ├── progress.py           # 经验值/进度持久化
│   ├── settings.py           # 用户设置
│   └── paths.py              # 资源路径解析
├── styles/
│   └── dark.qss              # 暗色主题样式
├── chapters/                 # 章节内容（Markdown + code sample + dialogue）
├── assets/                   # 立绘、图标等资源
└── build_tools/              # Inno Setup 安装脚本
```

## 运行

```bash
pip install pyside6
python main.py
```

## 许可

MIT License

## 作者

个人学习项目。借助 Claude Code 辅助开发。
