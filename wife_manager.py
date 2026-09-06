import json
import csv
import random
import os
import shutil
from collections import Counter
from myxp_class import MyXP


class WifeManager:
    """老婆信息管理器，负责所有数据的增删改查和统计分析"""

    # 头像图片存储目录（相对于项目根目录）
    IMAGES_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "images")

    def __init__(self):
        # 使用字典存储老婆信息，键为姓名，值为MyXP对象
        self.wife_objects = {}
        # 确保图片目录存在
        os.makedirs(self.IMAGES_DIR, exist_ok=True)

    @classmethod
    def _copy_image(cls, source_path):
        """将选中的图片复制到 images 目录，返回文件名；失败返回空字符串"""
        if not source_path:
            return ""
        try:
            import uuid
            ext = os.path.splitext(source_path)[1].lower()
            if ext not in (".png", ".jpg", ".jpeg", ".gif", ".bmp", ".webp"):
                ext = ".jpg"
            filename = f"{uuid.uuid4().hex[:8]}{ext}"
            dest = os.path.join(cls.IMAGES_DIR, filename)
            shutil.copy2(source_path, dest)
            return filename
        except Exception:
            return ""

    @classmethod
    def image_path(cls, filename):
        """拼接图片完整路径，无图返回 None"""
        if not filename:
            return None
        p = os.path.join(cls.IMAGES_DIR, filename)
        return p if os.path.exists(p) else None

    def add_wife(self, ip, name, old, birthday, love, notes="", favorite=False, image=""):
        """添加新的老婆信息，返回(成功标志, 提示消息)"""
        if name in self.wife_objects:
            return False, f"{name}的信息已存在，无需重复添加"
        try:
            old = int(old)
        except ValueError:
            return False, "年龄必须是数字"
        self.wife_objects[name] = MyXP(ip, name, old, birthday, love, notes, favorite, image)
        return True, f"{name}的信息已添加成功"

    def update_wife(self, old_name, ip, name, old, birthday, love, notes="", favorite=False, image=None):
        """更新指定老婆的信息，支持修改姓名"""
        if old_name != name and name in self.wife_objects:
            return False, f"{name}已存在，不能使用此名称"
        try:
            old = int(old)
        except ValueError:
            return False, "年龄必须是数字"
        if old_name in self.wife_objects:
            obj = self.wife_objects.pop(old_name)
            # 更新所有字段
            obj.ip = ip
            obj.name = name
            obj.old = old
            obj.birthday = birthday
            obj.love = love
            obj.notes = notes
            obj.favorite = favorite
            if image is not None:  # image 为 None 表示不修改图片
                obj.image = image
            self.wife_objects[name] = obj
            return True, f"{name}的信息已更新"
        return False, f"未找到{old_name}的信息"

    def delete_wife_by_name(self, target_name):
        """按姓名删除老婆信息"""
        if target_name in self.wife_objects:
            del self.wife_objects[target_name]
            return True, f"{target_name}的信息已删除"
        return False, f"未找到{target_name}的信息"

    def get_wife(self, name):
        """根据姓名获取单个老婆信息"""
        return self.wife_objects.get(name)

    def get_all_wives(self):
        """获取所有老婆信息列表"""
        return list(self.wife_objects.values())

    def get_wife_count(self):
        """获取老婆总数"""
        return len(self.wife_objects)

    def show_all_wives(self):
        """显示所有老婆（兼容旧接口）"""
        if not self.wife_objects:
            return []
        return list(self.wife_objects.values())

    def search_wives(self, keyword):
        """按关键词搜索老婆（搜索姓名、IP、喜好、备注）"""
        keyword = keyword.lower()
        results = []
        for wife in self.wife_objects.values():
            if (keyword in wife.name.lower() or keyword in wife.ip.lower()
                    or keyword in wife.love.lower() or keyword in wife.notes.lower()):
                results.append(wife)
        return results

    def get_by_category(self, ip):
        """按IP来源筛选老婆"""
        return [w for w in self.wife_objects.values() if w.ip == ip]

    def get_categories(self):
        """获取所有IP分类，返回{IP: [老婆列表]}字典"""
        categories = {}
        for wife in self.wife_objects.values():
            categories.setdefault(wife.ip, []).append(wife)
        return categories

    def get_birthday_sorted(self):
        """按生日倒计时排序所有老婆"""
        wives = list(self.wife_objects.values())
        wives.sort(key=lambda w: w.get_birthday_countdown() if w.get_birthday_countdown() >= 0 else 9999)
        return wives

    def get_upcoming_birthdays(self, days=30):
        """获取指定天数内即将过生日的老婆列表"""
        result = []
        for wife in self.wife_objects.values():
            countdown = wife.get_birthday_countdown()
            if 0 <= countdown <= days:
                result.append((wife, countdown))
        result.sort(key=lambda x: x[1])  # 按倒计时升序排列
        return result

    def sort_wives(self, key="name", reverse=False):
        """按指定字段排序老婆列表"""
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
        """切换老婆的收藏状态"""
        if name in self.wife_objects:
            self.wife_objects[name].favorite = not self.wife_objects[name].favorite
            status = "收藏" if self.wife_objects[name].favorite else "取消收藏"
            return True, f"{name}已{status}"
        return False, f"未找到{name}"

    def get_favorites(self):
        """获取所有已收藏的老婆"""
        return [w for w in self.wife_objects.values() if w.favorite]

    def get_random_wife(self):
        """随机推荐一个老婆"""
        if not self.wife_objects:
            return None
        return random.choice(list(self.wife_objects.values()))

    def get_love_stats(self):
        """统计喜好偏好，返回喜好词频计数"""
        all_loves = []
        for wife in self.wife_objects.values():
            # 支持中英文逗号分隔
            items = [x.strip() for x in wife.love.replace("，", ",").split(",") if x.strip()]
            all_loves.extend(items)
        return Counter(all_loves)

    def get_age_stats(self):
        """获取年龄统计信息（最小、最大、平均）"""
        ages = [w.old for w in self.wife_objects.values()]
        if not ages:
            return {"min": 0, "max": 0, "avg": 0}
        return {"min": min(ages), "max": max(ages), "avg": sum(ages) / len(ages)}

    def export_json(self, filepath):
        """导出所有数据为JSON文件"""
        data = [wife.to_dict() for wife in self.wife_objects.values()]
        with open(filepath, "w", encoding="utf-8") as f:
            json.dump(data, f, ensure_ascii=False, indent=2)
        return True, f"已导出 {len(data)} 条记录到 {filepath}"

    def import_json(self, filepath):
        """从JSON文件导入数据（跳过已存在的记录）"""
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

    def export_csv(self, filepath):
        """导出所有数据为CSV文件"""
        with open(filepath, "w", encoding="utf-8-sig", newline="") as f:
            writer = csv.writer(f)
            # 写入表头
            writer.writerow(["ID", "IP", "姓名", "年龄", "生日", "喜好", "收藏", "备注", "创建时间"])
            for wife in self.wife_objects.values():
                writer.writerow([
                    wife.id, wife.ip, wife.name, wife.old,
                    wife.birthday, wife.love,
                    "是" if wife.favorite else "否", wife.notes, wife.created_at,
                ])
        return True, f"已导出 {len(self.wife_objects)} 条记录到 {filepath}"

    def import_csv(self, filepath):
        """从CSV文件导入数据（跳过已存在的记录）"""
        try:
            count = 0
            with open(filepath, "r", encoding="utf-8-sig") as f:
                reader = csv.DictReader(f)
                for row in reader:
                    if row["姓名"] not in self.wife_objects:
                        fav = row.get("收藏", "否") == "是"
                        self.wife_objects[row["姓名"]] = MyXP(
                            row["IP"], row["姓名"], row["年龄"],
                            row["生日"], row["喜好"],
                            row.get("备注", ""), fav,
                        )
                        count += 1
            return True, f"成功导入 {count} 条新记录"
        except Exception as e:
            return False, f"导入失败: {str(e)}"
