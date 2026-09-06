import uuid
from datetime import datetime


class MyXP:
    """老婆信息数据模型类，用于存储单个角色的所有信息"""

    def __init__(self, ip, name, old, birthday, love, notes="", favorite=False, image=""):
        # 自动生成唯一ID（取前8位）
        self.id = str(uuid.uuid4())[:8]
        self.ip = ip          # 角色来源IP（如：游戏、动漫名称）
        self.name = name      # 角色姓名（作为唯一标识）
        self.old = old        # 角色年龄
        self.birthday = birthday  # 生日，格式为月/日
        self.love = love      # 角色喜好，多个用逗号分隔
        self.notes = notes    # 备注信息
        self.favorite = favorite  # 是否收藏
        self.image = image    # 头像图片路径（相对于 images 目录的文件名，空为无图）
        self.created_at = datetime.now().strftime("%Y-%m-%d %H:%M:%S")  # 创建时间

    def to_dict(self):
        """将对象转换为字典格式，用于数据导出"""
        return {
            "id": self.id,
            "ip": self.ip,
            "name": self.name,
            "old": self.old,
            "birthday": self.birthday,
            "love": self.love,
            "notes": self.notes,
            "favorite": self.favorite,
            "image": self.image,
            "created_at": self.created_at,
        }

    @classmethod
    def from_dict(cls, data):
        """从字典创建对象实例，用于数据导入"""
        obj = cls(
            data["ip"], data["name"], data["old"],
            data["birthday"], data["love"],
            data.get("notes", ""), data.get("favorite", False),
        )
        # 恢复原始ID和创建时间
        obj.id = data.get("id", obj.id)
        obj.created_at = data.get("created_at", obj.created_at)
        obj.image = data.get("image", "")
        return obj

    def show_info(self):
        """返回角色信息的格式化字符串"""
        return (
            f"ID: {self.id} | IP: {self.ip} | 姓名: {self.name} | "
            f"年龄: {self.old} | 生日: {self.birthday} | "
            f"喜好: {self.love} | "
            f"收藏: {'★' if self.favorite else '☆'} | 备注: {self.notes}"
        )

    def get_birthday_countdown(self):
        """计算距下次生日的天数，返回倒计时天数"""
        today = datetime.now()
        try:
            # 解析生日字符串（格式：月.日）
            bmonth, bday = self.birthday.split(".")
            this_year_birthday = today.replace(month=int(bmonth), day=int(bday))
        except (ValueError, AttributeError):
            return -1  # 日期格式错误返回-1
        # 如果今年生日已过，则计算明年的
        if this_year_birthday < today:
            this_year_birthday = this_year_birthday.replace(year=today.year + 1)
        return (this_year_birthday - today).days
