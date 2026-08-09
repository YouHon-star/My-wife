import uuid
from datetime import datetime


class MyXP:
    """老婆信息数据模型类，用于存储单个角色的所有信息"""

    def __init__(self, ip, name, old, birthday, love, notes="", favorite=False):
        self.id = str(uuid.uuid4())[:8]
        self.ip = ip
        self.name = name
        self.old = old
        self.birthday = birthday
        self.love = love
        self.notes = notes
        self.favorite = favorite
        self.created_at = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    def to_dict(self):
        return {
            "id": self.id,
            "ip": self.ip,
            "name": self.name,
            "old": self.old,
            "birthday": self.birthday,
            "love": self.love,
            "notes": self.notes,
            "favorite": self.favorite,
            "created_at": self.created_at,
        }

    @classmethod
    def from_dict(cls, data):
        obj = cls(
            data["ip"], data["name"], data["old"],
            data["birthday"], data["love"],
            data.get("notes", ""), data.get("favorite", False),
        )
        obj.id = data.get("id", obj.id)
        obj.created_at = data.get("created_at", obj.created_at)
        return obj

    def get_birthday_countdown(self):
        today = datetime.now()
        try:
            bmonth, bday = self.birthday.split(".")
            this_year_birthday = today.replace(month=int(bmonth), day=int(bday))
        except (ValueError, AttributeError):
            return -1
        if this_year_birthday < today:
            this_year_birthday = this_year_birthday.replace(year=today.year + 1)
        return (this_year_birthday - today).days
