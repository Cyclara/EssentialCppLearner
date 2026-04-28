# Essential C++ 学习器 — 项目说明

## 项目定位
基于 PySide6 的 Windows 11 桌面学习程序，用于学习侯捷译本
《Essential C++》（Stanley Lippman 著）。面向"零基础计算机新手"，
目标是让用户一边读讲解、一边敲代码、一边运行，循序渐进地完全掌握
C++ 基础。风格是"AVG 视觉小说 + IDE + 课本"的融合体，带经验值
和等级成就系统。

## 技术栈
- Python 3.12+
- PySide6（LGPL 许可，不用 PyQt6）
- 外部依赖：g++（计划随程序分发 MinGW-w64 绿色版，
  用户无需自行安装编译器）

## 核心理念（所有功能决策都围绕这些）
1. **新手友好第一**：默认配置应让零基础用户"双击就能用"，
   不要求任何命令行或环境配置知识。
2. **讲解娓娓道来**：每节内容要像一位耐心的老师在聊天，不堆术语，
   循序渐进，每个新概念都给出"为什么要这个"的动机。
3. **沉浸式学习**：用 AVG 视觉小说的打字机效果、角色立绘、BGM、
   经验值升级等机制让枯燥的 C++ 学习变得有反馈有期待。
4. **报错即教学**：用户代码报错时不只是显示 g++ 原话，还要翻译成
   人话，提示常见原因和修正方向。

## 架构（拆分后目标）
- main.py                  主入口
- ui/main_window.py        MainWindow
- ui/avg_box.py            AVGDialogueBox（打字机效果、立绘、配音位）
- ui/highlighter.py        CppHighlighter
- ui/code_editor.py        带行号的代码编辑器（继承 QPlainTextEdit）
- ui/terminal.py           支持输入的交互式终端
- ui/error_translator.py   把 g++ 报错翻译成人话的组件
- ui/exp_bar.py            经验值条、等级、成就弹窗
- core/worker.py           CompileRunWorker（支持 stdin 交互）
- core/compiler_bootstrap.py  MinGW 自动检测 / 下载 / 解压
- core/progress.py         进度、经验值、成就持久化（JSON）
- core/error_db.py         常见报错模式库
- chapters/ch01.py ~ ch07.py
- chapters/__init__.py
- styles/dark.qss
- assets/                  立绘、音效、图标等资源

## 关键设计决策
1. PySide6 不用 PyQt6（许可证）
2. 代码编辑器：QPlainTextEdit + 自写行号栏 + CppHighlighter
3. 编译运行在 QThread，支持用户在终端输入（stdin 通过 QProcess
   或 subprocess.PIPE 交互式喂数据，不再用 DEVNULL）
4. Windows 下 subprocess 必须 CREATE_NO_WINDOW 隐藏黑窗
5. 经验值规则（初稿，可调）：
   - 完整阅读一节 +10 XP
   - 首次成功编译一节示例 +20 XP
   - 自己修改过示例后成功运行 +30 XP
   - 完成一节配套习题 +50 XP
   - 解决一次报错 +5 XP
6. 编译器分发策略：首次启动检测 PATH，若无则引导用户"一键下载
   MinGW-w64 绿色版到 %APPDATA%/EssentialCppLearner/mingw64/"，
   后续启动自动使用该路径（不污染系统 PATH）。

## 代码风格
- 类 PascalCase，函数/变量 snake_case，私有成员加 _
- QSS 配色常量集中在 styles/dark.qss
- 每节 content 用 Markdown，code_sample 现在允许使用 cin
- 讲解原创，不得抄袭任何出版物原文

## 版权边界（重要）
- 《Essential C++》原书内容不进入仓库
- 章节讲解参考原书知识点覆盖和顺序，但文字必须原创
- PDF 仅在开发时由我本地提供给 Claude 做备查，不提交 Git
- 程序代码计划 MIT 开源，MinGW-w64 随发布包分发时附带其 LICENSE

## 协作约定
- 大改动先 /superpowers:brainstorm，确认后 /superpowers:write-plan
- 小修改前缀 [小修改] 跳过完整流程
- 破坏性操作（删文件、rebase、force push、清空 git）必须先问我
- 每完成一步小里程碑就 git commit

## 我的身份
Python/C++ 初学者，不熟悉 Git 和 Claude Code。请把专业术语翻译
成人话、给出可复制命令、每个关键节点等我确认再继续。
