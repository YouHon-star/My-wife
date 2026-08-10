# -*- coding: utf-8 -*-
"""
老婆信息管理系统 - 安卓版 (Kivy) - 竖屏版
"""

import os
from kivy.app import App
from kivy.config import Config
from kivy.uix.screenmanager import ScreenManager, Screen
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.gridlayout import GridLayout
from kivy.uix.scrollview import ScrollView
from kivy.uix.popup import Popup
from kivy.uix.textinput import TextInput
from kivy.uix.button import Button
from kivy.uix.label import Label
from kivy.uix.checkbox import CheckBox
from kivy.uix.spinner import Spinner
from kivy.clock import Clock
from kivy.core.window import Window
from kivy.utils import platform

from myxp_class import MyXP
from wife_manager import WifeManager


# 设置中文字体
FONT_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "assets")
FONT_PATH = os.path.join(FONT_DIR, "simhei.ttf")
Config.set('kivy', 'default_font_name', FONT_PATH)


# ==========================================
# 颜色配置
# ==========================================
COLORS = {
    "bg": [0.118, 0.118, 0.180, 1],
    "sidebar": [0.094, 0.094, 0.145, 1],
    "card": [0.192, 0.196, 0.267, 1],
    "card_hover": [0.271, 0.278, 0.353, 1],
    "accent": [0.961, 0.761, 0.906, 1],
    "accent2": [0.796, 0.651, 0.969, 1],
    "accent3": [0.537, 0.706, 0.980, 1],
    "text": [0.804, 0.839, 0.957, 1],
    "text_dim": [0.651, 0.678, 0.784, 1],
    "red": [0.953, 0.545, 0.659, 1],
    "green": [0.651, 0.890, 0.631, 1],
    "yellow": [0.976, 0.886, 0.686, 1],
    "orange": [0.980, 0.702, 0.529, 1],
    "pink": [0.961, 0.761, 0.906, 1],
}


# ==========================================
# 主界面 - 竖屏布局
# ==========================================
class MainScreen(Screen):
    """主界面 - 顶部栏 + 内容区域 + 底部导航栏"""

    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.manager_app = App.get_running_app()
        self.wife_manager = self.manager_app.wife_manager

        # 主布局（垂直）
        main_layout = BoxLayout(orientation='vertical', spacing=0)

        # 顶部栏
        top_bar = self._create_top_bar()
        main_layout.add_widget(top_bar)

        # 内容区域
        self.content_area = BoxLayout(orientation='vertical', padding=[10, 5, 10, 5], spacing=8)
        main_layout.add_widget(self.content_area)

        # 底部导航栏
        bottom_nav = self._create_bottom_nav()
        main_layout.add_widget(bottom_nav)

        self.add_widget(main_layout)

        # 当前页面
        self.current_page = None
        self.switch_page('dashboard')

    def _create_top_bar(self):
        """创建顶部标题栏"""
        top_bar = BoxLayout(
            orientation='horizontal',
            size_hint_y=0.06,
            padding=[15, 5, 15, 5]
        )
        top_bar.background_color = COLORS['sidebar']

        title = Label(
            text='My Wifes',
            font_size=18,
            bold=True,
            color=COLORS['accent'],
            halign='left',
            size_hint_x=0.7
        )
        top_bar.add_widget(title)

        version = Label(
            text='v2.0',
            font_size=12,
            color=COLORS['text_dim'],
            halign='right',
            size_hint_x=0.3
        )
        top_bar.add_widget(version)

        return top_bar

    def _create_bottom_nav(self):
        """创建底部导航栏"""
        nav_bar = BoxLayout(
            orientation='horizontal',
            size_hint_y=0.08,
            padding=5,
            spacing=5
        )
        nav_bar.background_color = COLORS['sidebar']

        nav_items = [
            ('dashboard', '首页'),
            ('list', '列表'),
            ('category', '分类'),
            ('birthday', '生日'),
            ('stats', '统计'),
        ]

        self.nav_buttons = {}
        for key, label in nav_items:
            btn = Button(
                text=label,
                background_color=COLORS['card'],
                color=COLORS['text'],
                bold=True,
                font_size=12
            )
            btn.bind(on_press=lambda x, k=key: self.switch_page(k))
            self.nav_buttons[key] = btn
            nav_bar.add_widget(btn)

        return nav_bar

    def switch_page(self, key):
        """切换页面"""
        # 更新按钮状态
        for k, btn in self.nav_buttons.items():
            if k == key:
                btn.background_color = COLORS['accent']
                btn.color = COLORS['bg']
            else:
                btn.background_color = COLORS['card']
                btn.color = COLORS['text']

        # 清空内容区域
        self.content_area.clear_widgets()

        # 创建对应页面
        if key == 'dashboard':
            self._create_dashboard()
        elif key == 'list':
            self._create_list_page()
        elif key == 'category':
            self._create_category_page()
        elif key == 'birthday':
            self._create_birthday_page()
        elif key == 'stats':
            self._create_stats_page()

    def _create_dashboard(self):
        """创建Dashboard页面"""
        # 标题
        title = Label(
            text='首页',
            font_size=18,
            bold=True,
            color=COLORS['accent'],
            halign='left',
            size_hint_y=0.06
        )
        self.content_area.add_widget(title)

        # 统计卡片（2x2网格）
        stats_grid = GridLayout(cols=2, spacing=8, size_hint_y=0.2)
        count = self.wife_manager.get_wife_count()
        fav_count = len(self.wife_manager.get_favorites())
        upcoming = self.wife_manager.get_upcoming_birthdays(30)
        categories = self.wife_manager.get_categories()

        stats_data = [
            (str(count), '老婆总数'),
            (str(fav_count), '已收藏'),
            (str(len(upcoming)), '生日临近'),
            (str(len(categories)), 'IP分类')
        ]

        for num, label in stats_data:
            card = BoxLayout(orientation='vertical', padding=8, spacing=3)
            card.background_color = COLORS['card']
            num_lbl = Label(text=num, font_size=24, bold=True, color=COLORS['accent2'], size_hint_y=0.6)
            name_lbl = Label(text=label, font_size=11, color=COLORS['text_dim'], size_hint_y=0.4)
            card.add_widget(num_lbl)
            card.add_widget(name_lbl)
            stats_grid.add_widget(card)

        self.content_area.add_widget(stats_grid)

        # 生日提醒
        birthday_box = BoxLayout(orientation='vertical', padding=10, spacing=3, size_hint_y=0.22)
        birthday_box.background_color = COLORS['card']
        birthday_title = Label(text='生日提醒', font_size=13, bold=True,
                               color=COLORS['accent'], halign='left', size_hint_y=0.25)
        birthday_box.add_widget(birthday_title)

        if upcoming:
            for wife, days in upcoming[:3]:
                info = Label(
                    text=f'{wife.name} ({wife.ip}) - 还有 {days} 天',
                    font_size=11, color=COLORS['text'], halign='left', size_hint_y=0.25
                )
                birthday_box.add_widget(info)
        else:
            info = Label(text='30天内没有生日提醒', font_size=11,
                         color=COLORS['text_dim'], size_hint_y=0.3)
            birthday_box.add_widget(info)

        self.content_area.add_widget(birthday_box)

        # 随机推荐
        random_box = BoxLayout(orientation='vertical', padding=10, spacing=3, size_hint_y=0.32)
        random_box.background_color = COLORS['card']
        random_title = Label(text='随机推荐', font_size=13, bold=True,
                             color=COLORS['accent'], halign='left', size_hint_y=0.15)
        random_box.add_widget(random_title)

        wife = self.wife_manager.get_random_wife()
        if wife:
            countdown = wife.get_birthday_countdown()
            cd_text = f' | 生日倒计时: {countdown}天' if countdown >= 0 else ''
            info_text = (f'{wife.name} ({wife.ip})\n'
                         f'年龄: {wife.old} | 生日: {wife.birthday}{cd_text}\n'
                         f'喜好: {wife.love}')
            if wife.favorite:
                info_text += '\n★ 已收藏'
        else:
            info_text = '暂无老婆信息，快去添加吧!'

        info = Label(text=info_text, font_size=11, color=COLORS['text'],
                     halign='left', size_hint_y=0.6)
        random_box.add_widget(info)

        refresh_btn = Button(
            text='刷新推荐',
            size_hint_y=0.2,
            background_color=COLORS['accent'],
            color=COLORS['bg'],
            bold=True
        )
        refresh_btn.bind(on_press=lambda x: self.switch_page('dashboard'))
        random_box.add_widget(refresh_btn)

        self.content_area.add_widget(random_box)

    def _create_list_page(self):
        """创建老婆列表页面"""
        # 标题和操作栏
        header = BoxLayout(size_hint_y=0.07, spacing=8)

        title = Label(
            text='老婆列表',
            font_size=18,
            bold=True,
            color=COLORS['accent'],
            halign='left',
            size_hint_x=0.5
        )
        header.add_widget(title)

        add_btn = Button(
            text='+ 添加',
            size_hint_x=0.25,
            background_color=COLORS['accent'],
            color=COLORS['bg'],
            bold=True
        )
        add_btn.bind(on_press=self.show_add_dialog)
        header.add_widget(add_btn)

        self.content_area.add_widget(header)

        # 搜索框
        search_box = BoxLayout(size_hint_y=0.07, spacing=8)
        self.search_input = TextInput(
            hint_text='搜索姓名、IP...',
            size_hint_x=0.65,
            background_color=COLORS['card'],
            foreground_color=COLORS['text'],
            cursor_color=COLORS['text']
        )
        self.search_input.bind(text=self.on_search)
        search_box.add_widget(self.search_input)

        self.sort_spinner = Spinner(
            text='按姓名',
            values=['按姓名', '按年龄', '按生日'],
            size_hint_x=0.35,
            background_color=COLORS['card'],
            color=COLORS['text']
        )
        self.sort_spinner.bind(text=self.on_sort)
        search_box.add_widget(self.sort_spinner)

        self.content_area.add_widget(search_box)

        # 老婆列表
        scroll = ScrollView()
        self.wife_list = BoxLayout(
            orientation='vertical',
            spacing=8,
            padding=[0, 5],
            size_hint_y=None
        )
        self.wife_list.bind(minimum_height=self.wife_list.setter('height'))
        scroll.add_widget(self.wife_list)
        self.content_area.add_widget(scroll)

        # 加载数据
        self.refresh_wife_list()

    def refresh_wife_list(self):
        """刷新老婆列表"""
        self.wife_list.clear_widgets()

        keyword = self.search_input.text.strip() if hasattr(self, 'search_input') else ''
        if keyword:
            wives = self.wife_manager.search_wives(keyword)
        else:
            wives = self.wife_manager.get_all_wives()

        # 排序
        if hasattr(self, 'sort_spinner'):
            sort_text = self.sort_spinner.text
            if sort_text == '按年龄':
                wives = sorted(wives, key=lambda w: w.old)
            elif sort_text == '按生日':
                wives = sorted(wives, key=lambda w: w.birthday)
            else:
                wives = sorted(wives, key=lambda w: w.name)

        for wife in wives:
            card = self._create_wife_card(wife)
            self.wife_list.add_widget(card)

    def _create_wife_card(self, wife):
        """创建老婆信息卡片"""
        card = BoxLayout(
            orientation='vertical',
            padding=10,
            spacing=4,
            size_hint_y=None,
            height=90
        )
        card.background_color = COLORS['card']

        # 第一行：名称和操作按钮
        top_row = BoxLayout(size_hint_y=0.4)

        fav_text = '★ ' if wife.favorite else ''
        name_label = Label(
            text=f'{fav_text}{wife.name}',
            font_size=13,
            bold=True,
            color=COLORS['accent'] if wife.favorite else COLORS['text'],
            halign='left',
            size_hint_x=0.4
        )
        top_row.add_widget(name_label)

        # 操作按钮
        btn_box = BoxLayout(size_hint_x=0.6, spacing=4)

        fav_btn = Button(
            text='★' if wife.favorite else '☆',
            size_hint_x=0.2,
            background_color=COLORS['card'],
            color=COLORS['yellow'],
            font_size=14
        )
        fav_btn.bind(on_press=lambda x, n=wife.name: self.toggle_fav(n))
        btn_box.add_widget(fav_btn)

        edit_btn = Button(
            text='编辑',
            size_hint_x=0.4,
            background_color=COLORS['accent3'],
            color=COLORS['bg'],
            font_size=11
        )
        edit_btn.bind(on_press=lambda x, n=wife.name: self.show_edit_dialog(n))
        btn_box.add_widget(edit_btn)

        del_btn = Button(
            text='删除',
            size_hint_x=0.4,
            background_color=COLORS['red'],
            color=COLORS['bg'],
            font_size=11
        )
        del_btn.bind(on_press=lambda x, n=wife.name: self.delete_wife(n))
        btn_box.add_widget(del_btn)

        top_row.add_widget(btn_box)
        card.add_widget(top_row)

        # 第二行：详细信息
        countdown = wife.get_birthday_countdown()
        cd_text = f' | 倒计时:{countdown}天' if countdown >= 0 else ''
        info_text = f'{wife.ip} | {wife.old}岁 | {wife.birthday}{cd_text} | 喜好: {wife.love}'

        info_label = Label(
            text=info_text,
            font_size=10,
            color=COLORS['text_dim'],
            halign='left',
            size_hint_y=0.3
        )
        card.add_widget(info_label)

        # 备注
        if wife.notes:
            notes_label = Label(
                text=f'备注: {wife.notes}',
                font_size=9,
                color=COLORS['text_dim'],
                halign='left',
                size_hint_y=0.3
            )
            card.add_widget(notes_label)

        return card

    def on_search(self, instance, text):
        """搜索框内容变化"""
        self.refresh_wife_list()

    def on_sort(self, instance, text):
        """排序选项变化"""
        self.refresh_wife_list()

    def toggle_fav(self, name):
        """切换收藏状态"""
        self.wife_manager.toggle_favorite(name)
        self.refresh_wife_list()

    def delete_wife(self, name):
        """删除老婆信息"""
        self.wife_manager.delete_wife_by_name(name)
        self.refresh_wife_list()

    def show_add_dialog(self, *args):
        """显示添加对话框"""
        content = WifeFormWidget(callback=self.add_wife)
        popup = Popup(
            title='添加老婆信息',
            content=content,
            size_hint=(0.95, 0.85)
        )
        content.popup = popup
        popup.open()

    def show_edit_dialog(self, name):
        """显示编辑对话框"""
        wife = self.wife_manager.get_wife(name)
        if wife:
            content = WifeFormWidget(wife=wife, callback=self.update_wife)
            popup = Popup(
                title='编辑老婆信息',
                content=content,
                size_hint=(0.95, 0.85)
            )
            content.popup = popup
            popup.open()

    def add_wife(self, data):
        """添加老婆"""
        success, msg = self.wife_manager.add_wife(
            data['ip'], data['name'], data['old'],
            data['birthday'], data['love'],
            data['notes'], data['favorite']
        )
        self.refresh_wife_list()
        return success, msg

    def update_wife(self, data, old_name=None):
        """更新老婆信息"""
        if not old_name:
            old_name = data['name']
        success, msg = self.wife_manager.update_wife(
            old_name, data['ip'], data['name'], data['old'],
            data['birthday'], data['love'],
            data['notes'], data['favorite']
        )
        self.refresh_wife_list()
        return success, msg

    def _create_category_page(self):
        """创建分类管理页面"""
        title = Label(
            text='分类管理',
            font_size=18,
            bold=True,
            color=COLORS['accent'],
            halign='left',
            size_hint_y=0.06
        )
        self.content_area.add_widget(title)

        subtitle = Label(
            text='按 IP / 来源分组查看',
            font_size=12,
            color=COLORS['text_dim'],
            halign='left',
            size_hint_y=0.05
        )
        self.content_area.add_widget(subtitle)

        scroll = ScrollView()
        content = BoxLayout(
            orientation='vertical',
            spacing=8,
            padding=5,
            size_hint_y=None
        )
        content.bind(minimum_height=content.setter('height'))

        categories = self.wife_manager.get_categories()
        if not categories:
            empty = Label(text='暂无分类数据', color=COLORS['text_dim'], size_hint_y=0.1)
            content.add_widget(empty)
        else:
            for ip, wives in categories.items():
                group = BoxLayout(
                    orientation='vertical',
                    padding=10,
                    spacing=4,
                    size_hint_y=None,
                    height=len(wives) * 55 + 35
                )
                group.background_color = COLORS['card']

                group_title = Label(
                    text=f'{ip} ({len(wives)} 人)',
                    font_size=13,
                    bold=True,
                    color=COLORS['accent'],
                    halign='left',
                    size_hint_y=0.3
                )
                group.add_widget(group_title)

                for wife in wives:
                    countdown = wife.get_birthday_countdown()
                    cd_text = f' | 倒计时:{countdown}天' if countdown >= 0 else ''
                    fav_text = '★ ' if wife.favorite else ''
                    info = Label(
                        text=f'{fav_text}{wife.name} | {wife.old}岁 | {wife.birthday}{cd_text}\n喜好: {wife.love}',
                        font_size=10,
                        color=COLORS['text'],
                        halign='left',
                        size_hint_y=0.15
                    )
                    group.add_widget(info)

                content.add_widget(group)

        scroll.add_widget(content)
        self.content_area.add_widget(scroll)

    def _create_birthday_page(self):
        """创建生日日历页面"""
        title = Label(
            text='生日日历',
            font_size=18,
            bold=True,
            color=COLORS['accent'],
            halign='left',
            size_hint_y=0.06
        )
        self.content_area.add_widget(title)

        subtitle = Label(
            text='按时间排序展示所有生日',
            font_size=12,
            color=COLORS['text_dim'],
            halign='left',
            size_hint_y=0.05
        )
        self.content_area.add_widget(subtitle)

        scroll = ScrollView()
        content = BoxLayout(
            orientation='vertical',
            spacing=6,
            padding=5,
            size_hint_y=None
        )
        content.bind(minimum_height=content.setter('height'))

        wives = self.wife_manager.get_birthday_sorted()
        for wife in wives:
            countdown = wife.get_birthday_countdown()

            if countdown == 0:
                status = '今天生日!'
                status_color = COLORS['pink']
            elif 0 < countdown <= 7:
                status = '即将到来'
                status_color = COLORS['orange']
            elif 0 < countdown <= 30:
                status = '近期'
                status_color = COLORS['yellow']
            else:
                status = '还早'
                status_color = COLORS['text_dim']

            card = BoxLayout(
                orientation='horizontal',
                padding=10,
                spacing=8,
                size_hint_y=None,
                height=45
            )
            card.background_color = COLORS['card']

            name_lbl = Label(
                text=f'{wife.name} ({wife.ip})',
                font_size=11,
                color=COLORS['text'],
                halign='left',
                size_hint_x=0.35
            )
            card.add_widget(name_lbl)

            bd_lbl = Label(
                text=wife.birthday,
                font_size=11,
                color=COLORS['text'],
                size_hint_x=0.2
            )
            card.add_widget(bd_lbl)

            cd_lbl = Label(
                text=f'{countdown}天' if countdown >= 0 else '-',
                font_size=11,
                color=COLORS['text'],
                size_hint_x=0.15
            )
            card.add_widget(cd_lbl)

            status_lbl = Label(
                text=status,
                font_size=11,
                color=status_color,
                bold=True,
                size_hint_x=0.2
            )
            card.add_widget(status_lbl)

            content.add_widget(card)

        scroll.add_widget(content)
        self.content_area.add_widget(scroll)

    def _create_stats_page(self):
        """创建数据统计页面"""
        title = Label(
            text='数据统计',
            font_size=18,
            bold=True,
            color=COLORS['accent'],
            halign='left',
            size_hint_y=0.06
        )
        self.content_area.add_widget(title)

        scroll = ScrollView()
        content = BoxLayout(
            orientation='vertical',
            spacing=8,
            padding=5,
            size_hint_y=None
        )
        content.bind(minimum_height=content.setter('height'))

        if self.wife_manager.get_wife_count() == 0:
            empty = Label(text='暂无数据', color=COLORS['text_dim'], size_hint_y=0.1)
            content.add_widget(empty)
        else:
            # 年龄统计
            age_stats = self.wife_manager.get_age_stats()
            age_group = BoxLayout(
                orientation='vertical',
                padding=10,
                spacing=6,
                size_hint_y=None,
                height=100
            )
            age_group.background_color = COLORS['card']

            age_title = Label(
                text='年龄统计',
                font_size=13,
                bold=True,
                color=COLORS['accent'],
                halign='left',
                size_hint_y=0.3
            )
            age_group.add_widget(age_title)

            age_grid = GridLayout(cols=3, size_hint_y=0.7)
            for label, val in [
                ('最小', f'{age_stats["min"]} 岁'),
                ('最大', f'{age_stats["max"]} 岁'),
                ('平均', f'{age_stats["avg"]:.1f} 岁')
            ]:
                box = BoxLayout(orientation='vertical')
                box.add_widget(Label(text=label, font_size=9, color=COLORS['text_dim']))
                box.add_widget(Label(text=val, font_size=16, bold=True, color=COLORS['accent2']))
                age_grid.add_widget(box)
            age_group.add_widget(age_grid)
            content.add_widget(age_group)

            # 喜好统计
            love_stats = self.wife_manager.get_love_stats()
            if love_stats:
                love_group = BoxLayout(
                    orientation='vertical',
                    padding=10,
                    spacing=3,
                    size_hint_y=None,
                    height=min(len(love_stats) * 22 + 35, 220)
                )
                love_group.background_color = COLORS['card']

                love_title = Label(
                    text='喜好偏好 TOP 10',
                    font_size=13,
                    bold=True,
                    color=COLORS['accent'],
                    halign='left',
                    size_hint_y=0.18
                )
                love_group.add_widget(love_title)

                for item, count in love_stats.most_common(10):
                    row = BoxLayout(size_hint_y=0.08)
                    row.add_widget(Label(
                        text=item,
                        font_size=10,
                        color=COLORS['text'],
                        halign='left',
                        size_hint_x=0.35
                    ))
                    row.add_widget(Label(
                        text=f'{"█" * count} ({count})',
                        font_size=10,
                        color=COLORS['accent'],
                        halign='left',
                        size_hint_x=0.65
                    ))
                    love_group.add_widget(row)

                content.add_widget(love_group)

            # IP分布
            categories = self.wife_manager.get_categories()
            cat_group = BoxLayout(
                orientation='vertical',
                padding=10,
                spacing=3,
                size_hint_y=None,
                height=len(categories) * 28 + 35
            )
            cat_group.background_color = COLORS['card']

            cat_title = Label(
                text='IP 来源分布',
                font_size=13,
                bold=True,
                color=COLORS['accent'],
                halign='left',
                size_hint_y=0.18
            )
            cat_group.add_widget(cat_title)

            for ip, wives in sorted(categories.items(), key=lambda x: -len(x[1])):
                row = BoxLayout(size_hint_y=0.18)
                row.add_widget(Label(
                    text=ip,
                    font_size=10,
                    color=COLORS['text'],
                    halign='left',
                    size_hint_x=0.3
                ))
                row.add_widget(Label(
                    text=f'{"█" * len(wives)}',
                    font_size=10,
                    color=COLORS['accent2'],
                    halign='left',
                    size_hint_x=0.4
                ))
                row.add_widget(Label(
                    text=f'{len(wives)} 人',
                    font_size=10,
                    bold=True,
                    color=COLORS['green'],
                    size_hint_x=0.3
                ))
                cat_group.add_widget(row)

            content.add_widget(cat_group)

        scroll.add_widget(content)
        self.content_area.add_widget(scroll)


# ==========================================
# 老婆表单组件
# ==========================================
class WifeFormWidget(BoxLayout):
    """老婆信息表单（添加/编辑共用）"""

    def __init__(self, wife=None, callback=None, **kwargs):
        super().__init__(**kwargs)
        self.orientation = 'vertical'
        self.spacing = 8
        self.padding = 12
        self.wife = wife
        self.callback = callback
        self.popup = None

        # 姓名
        self.add_widget(Label(text='姓名:', halign='left', size_hint_y=0.08))
        self.name_input = TextInput(
            hint_text='输入姓名',
            size_hint_y=0.08,
            background_color=COLORS['card'],
            foreground_color=COLORS['text']
        )
        self.add_widget(self.name_input)

        # IP/来源
        self.add_widget(Label(text='IP/来源:', halign='left', size_hint_y=0.08))
        self.ip_input = TextInput(
            hint_text='如：崩坏三、第五人格',
            size_hint_y=0.08,
            background_color=COLORS['card'],
            foreground_color=COLORS['text']
        )
        self.add_widget(self.ip_input)

        # 年龄
        self.add_widget(Label(text='年龄:', halign='left', size_hint_y=0.08))
        self.age_input = TextInput(
            hint_text='输入年龄',
            input_filter='int',
            size_hint_y=0.08,
            background_color=COLORS['card'],
            foreground_color=COLORS['text']
        )
        self.add_widget(self.age_input)

        # 生日
        self.add_widget(Label(text='生日 (格式: 月.日):', halign='left', size_hint_y=0.08))
        self.birthday_input = TextInput(
            hint_text='例如: 8.25',
            size_hint_y=0.08,
            background_color=COLORS['card'],
            foreground_color=COLORS['text']
        )
        self.add_widget(self.birthday_input)

        # 喜好
        self.add_widget(Label(text='喜好 (多个用逗号分隔):', halign='left', size_hint_y=0.08))
        self.love_input = TextInput(
            hint_text='输入喜好',
            size_hint_y=0.08,
            background_color=COLORS['card'],
            foreground_color=COLORS['text']
        )
        self.add_widget(self.love_input)

        # 备注
        self.add_widget(Label(text='备注:', halign='left', size_hint_y=0.08))
        self.notes_input = TextInput(
            hint_text='可选备注',
            size_hint_y=0.08,
            background_color=COLORS['card'],
            foreground_color=COLORS['text']
        )
        self.add_widget(self.notes_input)

        # 收藏
        fav_box = BoxLayout(size_hint_y=0.08)
        self.fav_checkbox = CheckBox()
        self.fav_checkbox.active = wife.favorite if wife else False
        fav_box.add_widget(self.fav_checkbox)
        fav_box.add_widget(Label(text='收藏', halign='left'))
        self.add_widget(fav_box)

        # 按钮
        btn_box = BoxLayout(size_hint_y=0.12, spacing=10)

        cancel_btn = Button(
            text='取消',
            background_color=COLORS['card'],
            color=COLORS['text']
        )
        cancel_btn.bind(on_press=self.cancel)
        btn_box.add_widget(cancel_btn)

        save_btn = Button(
            text='保存',
            background_color=COLORS['accent'],
            color=COLORS['bg'],
            bold=True
        )
        save_btn.bind(on_press=self.save)
        btn_box.add_widget(save_btn)

        self.add_widget(btn_box)

        # 如果是编辑模式，填充数据
        if wife:
            self.name_input.text = wife.name
            self.ip_input.text = wife.ip
            self.age_input.text = str(wife.old)
            self.birthday_input.text = wife.birthday
            self.love_input.text = wife.love
            self.notes_input.text = wife.notes

    def save(self, *args):
        """保存数据"""
        name = self.name_input.text.strip()
        ip = self.ip_input.text.strip()

        if not name:
            return
        if not ip:
            return

        try:
            old = int(self.age_input.text) if self.age_input.text else 0
        except ValueError:
            old = 0

        data = {
            'name': name,
            'ip': ip,
            'old': old,
            'birthday': self.birthday_input.text.strip(),
            'love': self.love_input.text.strip(),
            'notes': self.notes_input.text.strip(),
            'favorite': self.fav_checkbox.active
        }

        old_name = self.wife.name if self.wife else None
        success, msg = self.callback(data, old_name) if old_name else self.callback(data)

        if self.popup:
            self.popup.dismiss()

    def cancel(self, *args):
        """取消"""
        if self.popup:
            self.popup.dismiss()


# ==========================================
# 主应用
# ==========================================
class WifeManagerApp(App):
    """老婆信息管理系统安卓版"""

    def build(self):
        # 设置窗口背景色
        Window.clearcolor = COLORS['bg']

        # 创建管理器
        self.wife_manager = WifeManager()

        # 加载预设数据
        self._add_default_data()

        # 尝试从本地存储加载数据
        self.storage_path = self._get_storage_path()
        self.wife_manager.load_from_storage(self.storage_path)

        return MainScreen()

    def _get_storage_path(self):
        """获取本地存储路径"""
        if platform == 'android':
            from android.storage import app_storage_path
            return os.path.join(app_storage_path(), 'wives_data.json')
        else:
            return 'wives_data.json'

    def _add_default_data(self):
        """添加预设数据"""
        self.wife_manager.add_wife("第五人格", "克洛伊", 27, "8.25", "有品位的奢侈品,高档食物", "求生者", True)
        self.wife_manager.add_wife("崩坏三", "丽塔", 22, "3.1", "完美的料理,干净的工作环境", "女武神·暗蔷薇")
        self.wife_manager.add_wife("赛马娘", "米浴", 6, "3.5", "蓝蔷薇,美好的事物", "伤心一击的黑色马娘")

    def on_pause(self):
        """应用暂停时保存数据"""
        self.wife_manager.save_to_storage(self.storage_path)
        return True

    def on_stop(self):
        """应用关闭时保存数据"""
        self.wife_manager.save_to_storage(self.storage_path)


# ==========================================
# 程序入口
# ==========================================
if __name__ == '__main__':
    WifeManagerApp().run()
