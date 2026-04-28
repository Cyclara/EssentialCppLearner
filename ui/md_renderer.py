"""
Markdown -> HTML 迷你转换器（只为章节讲解服务）。

不引入外部依赖。覆盖范围：
- ATX 标题 (# ## ### ...)
- 段落（空行分段）
- 围栏代码块 ```lang ... ```
- 行内代码 `code`
- 粗体 **bold** / 斜体 *italic*
- 引用 > quote
- 无序列表（-、*）/ 有序列表（1.）
- 水平分割线 --- 或 ***
- 链接 [text](url) 与图片 ![alt](url)
- 支持保留 emoji / 中英文混排

输出是 Qt QTextEdit 可渲染的 HTML 子集 + 内联 <style> 标签。
"""
from __future__ import annotations

import html
import re


_CSS = """
body { color: #d4d4d4; font-family: "Microsoft YaHei UI", "Microsoft YaHei"; font-size: 14px; }
h1 { color: #4ec9b0; font-size: 22px; padding-bottom: 6px; border-bottom: 1px solid #3e3e42; }
h2 { color: #569cd6; font-size: 18px; }
h3 { color: #dcdcaa; font-size: 15px; }
h4 { color: #c586c0; font-size: 14px; }
p  { color: #d4d4d4; line-height: 170%; }
code { color: #ce9178; background-color: #2d2d30; font-family: "Consolas","Cascadia Mono"; }
pre { background-color: #0c0c0c; padding: 10px; font-family: "Consolas","Cascadia Mono"; font-size: 13px; color: #d4d4d4; }
pre > code { color: #d4d4d4; background-color: transparent; }
blockquote { border-left: 3px solid #fca311; background-color: #2a2410; color: #fca311; padding: 4px 12px; }
ul, ol { color: #d4d4d4; }
li { line-height: 170%; }
strong, b { color: #dcdcaa; font-weight: bold; }
em, i { color: #ce9178; font-style: italic; }
a { color: #4ec9b0; }
hr { height: 1px; background: #3e3e42; border: 0; }
"""

_FENCE_RE = re.compile(r"^```(.*)$")
_HEADING_RE = re.compile(r"^(#{1,6})\s+(.*)$")
_HR_RE = re.compile(r"^(-{3,}|\*{3,})\s*$")
_BLOCKQUOTE_RE = re.compile(r"^>\s?(.*)$")
_UL_RE = re.compile(r"^[-*]\s+(.*)$")
_OL_RE = re.compile(r"^(\d+)\.\s+(.*)$")

_INLINE_CODE_RE = re.compile(r"`([^`]+)`")
_BOLD_RE = re.compile(r"\*\*([^*]+)\*\*")
_ITALIC_RE = re.compile(r"(?<!\*)\*([^*]+)\*(?!\*)")
_IMG_RE = re.compile(r"!\[([^\]]*)\]\(([^)]+)\)")
_LINK_RE = re.compile(r"\[([^\]]+)\]\(([^)]+)\)")


def _inline(text: str) -> str:
    """行内转换：code -> bold -> italic -> img -> link（顺序重要）。"""
    # 先提取行内代码，用占位符替换，避免里面的 * 被当成强调
    placeholders: list[str] = []

    def _stash_code(m: re.Match) -> str:
        placeholders.append(f"<code>{html.escape(m.group(1))}</code>")
        return f"\x00CODE{len(placeholders) - 1}\x00"

    text = _INLINE_CODE_RE.sub(_stash_code, text)
    text = html.escape(text)

    text = _IMG_RE.sub(lambda m: f'<img alt="{m.group(1)}" src="{m.group(2)}"/>', text)
    text = _LINK_RE.sub(lambda m: f'<a href="{m.group(2)}">{m.group(1)}</a>', text)
    text = _BOLD_RE.sub(r"<strong>\1</strong>", text)
    text = _ITALIC_RE.sub(r"<em>\1</em>", text)

    # 还原行内代码
    for i, code_html in enumerate(placeholders):
        text = text.replace(f"\x00CODE{i}\x00", code_html)
    return text


def md_to_html(md: str) -> str:
    """把 markdown 转成 Qt QTextEdit 可以渲染的 HTML 片段。"""
    lines = md.replace("\r\n", "\n").split("\n")
    out: list[str] = []
    i = 0
    n = len(lines)

    def close_list(stack: list[str]) -> None:
        while stack:
            out.append(f"</{stack.pop()}>")

    list_stack: list[str] = []

    while i < n:
        line = lines[i]

        # 围栏代码块
        m = _FENCE_RE.match(line)
        if m:
            close_list(list_stack)
            i += 1
            buf: list[str] = []
            while i < n and not lines[i].startswith("```"):
                buf.append(html.escape(lines[i]))
                i += 1
            i += 1  # skip closing fence
            out.append(f"<pre><code>{chr(10).join(buf)}</code></pre>")
            continue

        # 空行 → 关闭所有打开的列表
        if not line.strip():
            close_list(list_stack)
            i += 1
            continue

        # 标题
        m = _HEADING_RE.match(line)
        if m:
            close_list(list_stack)
            level = len(m.group(1))
            out.append(f"<h{level}>{_inline(m.group(2).strip())}</h{level}>")
            i += 1
            continue

        # 水平线
        if _HR_RE.match(line):
            close_list(list_stack)
            out.append("<hr/>")
            i += 1
            continue

        # 引用（多行合并）
        if _BLOCKQUOTE_RE.match(line):
            close_list(list_stack)
            buf = []
            while i < n and _BLOCKQUOTE_RE.match(lines[i]):
                bq = _BLOCKQUOTE_RE.match(lines[i])
                buf.append(_inline(bq.group(1)))
                i += 1
            out.append(f"<blockquote>{'<br/>'.join(buf)}</blockquote>")
            continue

        # 无序列表
        m = _UL_RE.match(line)
        if m:
            if not list_stack or list_stack[-1] != "ul":
                close_list(list_stack)
                out.append("<ul>")
                list_stack.append("ul")
            out.append(f"<li>{_inline(m.group(1))}</li>")
            i += 1
            continue

        # 有序列表
        m = _OL_RE.match(line)
        if m:
            if not list_stack or list_stack[-1] != "ol":
                close_list(list_stack)
                out.append("<ol>")
                list_stack.append("ol")
            out.append(f"<li>{_inline(m.group(2))}</li>")
            i += 1
            continue

        # 普通段落（收集到下一个空行/特殊 block）
        close_list(list_stack)
        buf = [_inline(line)]
        i += 1
        while i < n and lines[i].strip() and not (
            _HEADING_RE.match(lines[i])
            or _FENCE_RE.match(lines[i])
            or _HR_RE.match(lines[i])
            or _BLOCKQUOTE_RE.match(lines[i])
            or _UL_RE.match(lines[i])
            or _OL_RE.match(lines[i])
        ):
            buf.append(_inline(lines[i]))
            i += 1
        out.append(f"<p>{'<br/>'.join(buf)}</p>")

    close_list(list_stack)

    body = "\n".join(out)
    return f'<html><head><style type="text/css">{_CSS}</style></head><body>{body}</body></html>'
