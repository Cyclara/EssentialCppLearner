import os
import json
from pathlib import Path
from PySide6.QtCore import QObject, Signal

class ProgressManager(QObject):
    """
    负责管理全局的经验值(XP)、等级(Level)与成就(Achievements)
    作为一个单例模式使用
    """
    # 定义信号，用于通知 UI 更新
    xp_added = Signal(int, int, str)  # 增加的xp，当前总xp，原因
    level_up = Signal(int)            # 新等级
    achievement_unlocked = Signal(str, str) # 成就ID，成就名称

    _instance = None

    def __new__(cls, *args, **kwargs):
        if not cls._instance:
            cls._instance = super(ProgressManager, cls).__new__(cls, *args, **kwargs)
        return cls._instance

    def __init__(self):
        # 避免多次 init
        if hasattr(self, "_initialized") and self._initialized:
            return
            
        super().__init__()
        self._initialized = True
        
        # 确定存取路径
        app_data = Path(os.getenv('APPDATA', os.path.expanduser('~'))) / 'EssentialCppLearner'
        app_data.mkdir(parents=True, exist_ok=True)
        self.save_file = app_data / 'progress.json'
        
        # 核心数据
        self.xp = 0
        self.level = 1
        self.unlocked_achievements = []
        
        # 定义成就辞典
        self.ACHIEVEMENTS_DB = {
            "first_blood": "【第一滴血】: 首次成功编译运行 C++ 程序！",
            "error_hunter": "【错误猎手】: 首次查看并尝试理解编译报错。",
            "chapter_master": "【学海无涯】: 开始你的 C++ 学习之旅！"
        }
        
        self.load_data()

    def get_max_xp_for_next_level(self):
        """简单的升级公式：每一级需要 当前等级 * 100 的 XP"""
        return self.level * 100

    def get_title_for_level(self):
        titles = {
            1: "初学者",
            2: "见习码农",
            3: "C++ 熟练工",
            4: "指针杂耍者",
            5: "内存管理大师"
        }
        return titles.get(self.level, "模板宗师")

    def add_xp(self, amount: int, reason: str = ""):
        """核心接口：增加 XP"""
        self.xp += amount
        self.xp_added.emit(amount, self.xp, reason)
        
        # 检查是否升级
        while self.xp >= self.get_max_xp_for_next_level():
            self.xp -= self.get_max_xp_for_next_level()
            self.level += 1
            self.level_up.emit(self.level)
            
        self.save_data()

    def unlock_achievement(self, ach_id: str):
        """核心接口：解锁成就"""
        if ach_id in self.ACHIEVEMENTS_DB and ach_id not in self.unlocked_achievements:
            self.unlocked_achievements.append(ach_id)
            title = self.ACHIEVEMENTS_DB[ach_id]
            self.achievement_unlocked.emit(ach_id, title)
            # 附赠一点经验
            self.add_xp(50, f"解锁成就: {title}")
            self.save_data()

    def load_data(self):
        if self.save_file.exists():
            try:
                with open(self.save_file, 'r', encoding='utf-8') as f:
                    data = json.load(f)
                    self.xp = data.get('xp', 0)
                    self.level = data.get('level', 1)
                    self.unlocked_achievements = data.get('achievements', [])
            except Exception:
                pass

    def save_data(self):
        with open(self.save_file, 'w', encoding='utf-8') as f:
            json.dump({
                'xp': self.xp,
                'level': self.level,
                'achievements': self.unlocked_achievements
            }, f, ensure_ascii=False, indent=2)
