"""
AVG 视觉小说风格的对话框组件
具备打字机特效、立绘展示、及多段对话队列机制
"""
from __future__ import annotations
import json
from pathlib import Path
from PySide6.QtCore import Qt, QTimer, Signal, QRect
from PySide6.QtGui import QFont, QPixmap, QColor, QPainter, QPainterPath
from PySide6.QtWidgets import (
    QFrame,
    QVBoxLayout,
    QHBoxLayout,
    QLabel,
    QSizePolicy,
)

class AvatarLabel(QLabel):
    """自定义带圆角的立绘/头像遮罩标签"""
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setFixedSize(100, 100)
        self.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self._pixmap = None
        # 默认无图时的颜色
        self.setStyleSheet("background-color: #2F363D; border-radius: 12px;")

    def set_avatar(self, image_path: str):
        if Path(image_path).exists():
            self._pixmap = QPixmap(image_path).scaled(
                100, 100, 
                Qt.AspectRatioMode.KeepAspectRatioByExpanding, 
                Qt.TransformationMode.SmoothTransformation
            )
            self.setStyleSheet("background-color: transparent;") # 移除默认占位颜色
        else:
            self._pixmap = None
            self.setStyleSheet("background-color: #2F363D; border-radius: 12px; color: #8b9eb0;")
            self.setText("No\nAvatar")
        self.update()

    def paintEvent(self, event):
        if self._pixmap:
            painter = QPainter(self)
            painter.setRenderHint(QPainter.RenderHint.Antialiasing)
            path = QPainterPath()
            path.addRoundedRect(0, 0, self.width(), self.height(), 12, 12)
            painter.setClipPath(path)
            painter.drawPixmap(0, 0, self._pixmap)
        else:
            super().paintEvent(event)


class AVGDialogueBox(QFrame):
    """AVG视觉小说对话框核心引擎"""
    
    # 当一章的所有对话读完时触发
    dialogue_finished = Signal()

    def __init__(self, parent=None):
        super().__init__(parent)
        self.setObjectName("avgBox")
        self.setMinimumHeight(140)
        self.setMaximumHeight(180)
        
        # 核心状态机
        self._dialogues = []        # 当前正在播放的对话队列 [{speaker, expression, text}]
        self._current_index = 0     # 读到第几句了
        self._target_text = ""      # 当前这句话的完整内容
        self._current_text = ""     # 打字机目前敲出的内容
        self._char_index = 0        # 敲到第几个字了
        self._is_typing = False     # 是否正在打字机状态中
        
        # 打字机定时器
        self.type_timer = QTimer(self)
        self.type_timer.setInterval(40) # 每40毫秒吐一个字
        self.type_timer.timeout.connect(self._type_next_char)

        self._setup_ui()
        # 让整个区域可以响应点击
        self.setCursor(Qt.CursorShape.PointingHandCursor)

    def _setup_ui(self):
        main_layout = QHBoxLayout(self)
        main_layout.setContentsMargins(16, 12, 16, 12)
        main_layout.setSpacing(16)

        # 1. 角色立绘区域
        self.avatar_label = AvatarLabel()
        main_layout.addWidget(self.avatar_label)

        # 2. 文本内容区
        text_layout = QVBoxLayout()
        text_layout.setSpacing(4)
        
        self.speaker_label = QLabel("📘 助教小C")
        self.speaker_label.setObjectName("avgSpeaker")
        self.speaker_label.setFont(QFont("Microsoft YaHei", 12, QFont.Weight.Bold))
        
        self.text_label = QLabel("欢迎来到《Essential C++》学习器！点击左侧章节开始学习吧~")
        self.text_label.setObjectName("avgText")
        self.text_label.setWordWrap(True)
        self.text_label.setAlignment(Qt.AlignmentFlag.AlignTop | Qt.AlignmentFlag.AlignLeft)
        self.text_label.setSizePolicy(QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Expanding)
        # 用最小高度撑起占位，防止打字机时框体抖动
        self.text_label.setMinimumHeight(60) 

        text_layout.addWidget(self.speaker_label)
        text_layout.addWidget(self.text_label, 1)
        
        main_layout.addLayout(text_layout, 1)

    # 兼容老版旧代码接口，仅直接显示一条
    def set_dialogue(self, text: str, speaker: str = "📘 助教小C") -> None:
        self.load_dialogue_array([{"speaker": speaker, "expression": "neutral", "text": text}])

    # 真正的新版加载接口
    def load_dialogue_array(self, dialogues: list) -> None:
        """加载一系列对话剧情，并立刻播放第一句"""
        if not dialogues:
            dialogues = [{"speaker": "系统", "expression": "neutral", "text": "（此段落没有配置对话剧情）"}]
            
        self._dialogues = dialogues
        self._current_index = 0
        self._play_current_dialogue()

    def _play_current_dialogue(self):
        """开始播放数组中的当前句"""
        if self._current_index >= len(self._dialogues):
            self.dialogue_finished.emit()
            return
            
        data = self._dialogues[self._current_index]
        speaker = data.get("speaker", "神秘人")
        expression = data.get("expression", "neutral")
        text = data.get("text", "")
        
        # 设置UI展示内容（除了正文）
        self.speaker_label.setText(f"💬 {speaker}")
        
        # TODO: 以后可以在此结合 expression 去加载对应角色的图片
        # 假定工作目录有 assets/characters/Lina_happy.png 等
        from utils import resource_path
        avatar_path = resource_path(f"assets/characters/{speaker}_{expression}.png")
        self.avatar_label.set_avatar(avatar_path)
        
        # 启动打字机核心
        self._target_text = text
        self._current_text = ""
        self._char_index = 0
        self._is_typing = True
        self.text_label.setText("")
        self.type_timer.start()

    def _type_next_char(self):
        """定时器 Tick: 蹦出一个字"""
        if self._char_index < len(self._target_text):
            self._current_text += self._target_text[self._char_index]
            self.text_label.setText(self._current_text)
            self._char_index += 1
        else:
            # 打完了
            self._stop_typing()

    def _stop_typing(self):
        """停止打字，显示全文本"""
        self.type_timer.stop()
        self._is_typing = False
        self.text_label.setText(self._target_text)

    def mousePressEvent(self, event):
        """
        鼠标点击互动系统：
        1. 正在打字 -> 立即显示全本
        2. 已经打完 -> 播放下一句 / 结束
        """
        if event.button() == Qt.MouseButton.LeftButton:
            if self._is_typing:
                # 状态1：打断它，瞬间出字
                self._stop_typing()
            else:
                # 状态2：切下一句话
                self._current_index += 1
                if self._current_index < len(self._dialogues):
                    self._play_current_dialogue()
                else:
                    # 整幕播放结束
                    self.dialogue_finished.emit()
                    # 给个视觉反馈闪烁，提示用户去敲代码或者看右边了
                    pass
        super().mousePressEvent(event)

