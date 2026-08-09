import json
import csv
import random
from collections import Counter
from myxp_class import MyXP


class WifeManager:
    """老婆信息管理器"""

    def __init__(self):
        self.wife_objects = {}

    def add_wife(self, ip, name, old, birthday, love, notes="", favorite=False):
        if name in self.wife_objects:
            return False, f"{name}的信息已存在"
        try:
            old = int(old)
        except ValueError:
            return False, "年龄必须是数字"
        self.wife_objects[name] = MyXP(ip, name, old, birthday, love, notes, favorite)
        return True, f"{name}已添加"

    def update_wife(self, old_name, ip, name, old, birthday, love, notes="", favorite=False):
        if old_name != name and name in self.wife_objects:
            return False, f"{name}已存在"
        try:
            old = int(old)
        except ValueError:
            return False, "年龄必须是数字"
        if old_name in self.wife_objects:
            obj = self.wife_objects.pop(old_name)
            obj.ip = ip
            obj.name = name
            obj.old = old
            obj.birthday = birthday
            obj.love = love
            obj.notes = notes
            obj.favorite = favorite
            self.wife_objects[name] = obj
            return True, f"{name}已更新"
        return False, f"未找到{old_name}"

    def delete_wife_by_name(self, target_name):
        if target_name in self.wife_objects:
            del self.wife_objects[target_name]
            return True, f"{target_name}已删除"
        return False, f"未找到{target_name}"

    def get_wife(self, name):
        return self.wife_objects.get(name)

    def get_all_wives(self):
        return list(self.wife_objects.values())

    def get_wife_count(self):
        return len(self.wife_objects)

    def search_wives(self, keyword):
        keyword = keyword.lower()
        return [w for w in self.wife_objects.values()
                if keyword in w.name.lower() or keyword in w.ip.lower()
                or keyword in w.love.lower() or keyword in w.notes.lower()]

    def get_categories(self):
        categories = {}
        for wife in self.wife_objects.values():
            categories.setdefault(wife.ip, []).append(wife)
        return categories

    def get_birthday_sorted(self):
        wives = list(self.wife_objects.values())
        wives.sort(key=lambda w: w.get_birthday_countdown() if w.get_birthday_countdown() >= 0 else 9999)
        return wives

    def get_upcoming_birthdays(self, days=30):
        result = []
        for wife in self.wife_objects.values():
            countdown = wife.get_birthday_countdown()
            if 0 <= countdown <= days:
                result.append((wife, countdown))
        result.sort(key=lambda x: x[1])
        return result

    def sort_wives(self, key="name", reverse=False):
        if key == "name":
            return sorted(self.wife_objects.values(), key=lambda w: w.name, reverse=reverse)
        elif key == "age":
            return sorted(self.wife_objects.values(), key=lambda w: w.old, reverse=reverse)
        elif key == "birthday":
            return sorted(self.wife_objects.values(), key=lambda w: w.birthday, reverse=reverse)
        elif key == "created":
            return sorted(self.wife_objects.values(), key=lambda w: w.created_at, reverse=reverse)
        return list(self.wife_objects.values())

    def toggle_favorite(self, name):
        if name in self.wife_objects:
            self.wife_objects[name].favorite = not self.wife_objects[name].favorite
            return True
        return False

    def get_favorites(self):
        return [w for w in self.wife_objects.values() if w.favorite]

    def get_random_wife(self):
        if not self.wife_objects:
            return None
        return random.choice(list(self.wife_objects.values()))

    def get_love_stats(self):
        all_loves = []
        for wife in self.wife_objects.values():
            items = [x.strip() for x in wife.love.replace("，", ",").split(",") if x.strip()]
            all_loves.extend(items)
        return Counter(all_loves)

    def get_age_stats(self):
        ages = [w.old for w in self.wife_objects.values()]
        if not ages:
            return {"min": 0, "max": 0, "avg": 0}
        return {"min": min(ages), "max": max(ages), "avg": sum(ages) / len(ages)}

    def export_json(self, filepath):
        data = [wife.to_dict() for wife in self.wife_objects.values()]
        with open(filepath, "w", encoding="utf-8") as f:
            json.dump(data, f, ensure_ascii=False, indent=2)
        return True, f"已导出 {len(data)} 条记录"

    def import_json(self, filepath):
        try:
            with open(filepath, "r", encoding="utf-8") as f:
                data = json.load(f)
            count = 0
            for item in data:
                if item["name"] not in self.wife_objects:
                    self.wife_objects[item["name"]] = MyXP.from_dict(item)
                    count += 1
            return True, f"成功导入 {count} 条新记录"
        except Exception as e:
            return False, f"导入失败: {str(e)}"

    def save_to_storage(self, filepath):
        data = [wife.to_dict() for wife in self.wife_objects.values()]
        with open(filepath, "w", encoding="utf-8") as f:
            json.dump(data, f, ensure_ascii=False, indent=2)

    def load_from_storage(self, filepath):
        try:
            with open(filepath, "r", encoding="utf-8") as f:
                data = json.load(f)
            for item in data:
                self.wife_objects[item["name"]] = MyXP.from_dict(item)
        except (FileNotFoundError, json.JSONDecodeError):
            pass
