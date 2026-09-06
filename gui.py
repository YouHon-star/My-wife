import sys
from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QWidget, QVBoxLayout, QHBoxLayout,
    QLabel, QPushButton, QLineEdit, QComboBox, QTextEdit, QTableWidget,
    QTableWidgetItem, QHeaderView, QStackedWidget, QFrame, QFileDialog,
    QMessageBox, QGridLayout, QScrollArea, QGroupBox, QSpinBox, QCheckBox,
    QDialog, QDialogButtonBox, QFormLayout,
)
from PyQt5.QtCore import Qt
from PyQt5.QtGui import QFont, QColor, QPixmap, QImage
from wife_manager import WifeManager


# ==========================================
# 颜色配置（Catppuccin Mocha 主题）
# ==========================================
COLORS = {
    "bg": "#1e1e2e",         # 背景色
    "sidebar": "#181825",    # 侧边栏背景
    "card": "#313244",       # 卡片背景
    "card_hover": "#45475a", # 卡片悬停
    "accent": "#f5c2e7",     # 主题强调色（粉色）
    "accent2": "#cba6f7",    # 强调色2（紫色）
    "accent3": "#89b4fa",    # 强调色3（蓝色）
    "text": "#cdd6f4",       # 主文字色
    "text_dim": "#a6adc8",   # 次要文字色
    "red": "#f38ba8",        # 红色（删除/危险）
    "green": "#a6e3a1",      # 绿色（成功）
    "yellow": "#f9e2af",     # 黄色（收藏星标）
    "orange": "#fab387",     # 橙色（警告）
    "pink": "#f5c2e7",       # 粉色
    "white": "#ffffff",      # 白色
}

# ==========================================
# 全局样式表
# ==========================================
STYLESHEET = f"""
QMainWindow, QWidget {{
    background-color: {COLORS['bg']};
    color: {COLORS['text']};
    font-family: 'Microsoft YaHei', 'Segoe UI', sans-serif;
    font-size: 13px;
}}
QPushButton {{
    background-color: {COLORS['card']};
    color: {COLORS['text']};
    border: none;
    border-radius: 8px;
    padding: 10px 20px;
    font-size: 13px;
    font-weight: bold;
}}
QPushButton:hover {{
    background-color: {COLORS['card_hover']};
}}
QPushButton#nav_btn {{
    background-color: transparent;
    text-align: left;
    padding: 12px 20px;
    border-radius: 8px;
    font-size: 14px;
}}
QPushButton#nav_btn:hover {{
    background-color: {COLORS['card']};
}}
QPushButton#nav_btn[active="true"] {{
    background-color: {COLORS['card']};
    color: {COLORS['accent']};
    border-left: 3px solid {COLORS['accent']};
}}
QPushButton#accent {{
    background-color: {COLORS['accent']};
    color: {COLORS['bg']};
}}
QPushButton#accent:hover {{
    background-color: {COLORS['accent2']};
}}
QPushButton#danger {{
    background-color: {COLORS['red']};
    color: {COLORS['bg']};
}}
QPushButton#danger:hover {{
    background-color: #e06080;
}}
QPushButton#fav_star {{
    background: transparent;
    border: none;
    font-size: 18px;
    padding: 4px 8px;
}}
QLineEdit, QTextEdit, QSpinBox, QComboBox {{
    background-color: {COLORS['card']};
    color: {COLORS['text']};
    border: 2px solid {COLORS['card_hover']};
    border-radius: 8px;
    padding: 8px 12px;
    font-size: 13px;
}}
QLineEdit:focus, QTextEdit:focus, QSpinBox:focus, QComboBox:focus {{
    border: 2px solid {COLORS['accent']};
}}
QComboBox::drop-down {{
    border: none;
    padding-right: 10px;
}}
QComboBox QAbstractItemView {{
    background-color: {COLORS['card']};
    color: {COLORS['text']};
    selection-background-color: {COLORS['accent']};
    border: none;
}}
QTableWidget {{
    background-color: {COLORS['card']};
    alternate-background-color: {COLORS['card_hover']};
    gridline-color: {COLORS['card_hover']};
    border: none;
    border-radius: 8px;
    selection-background-color: {COLORS['accent']};
    selection-color: {COLORS['bg']};
}}
QTableWidget::item {{
    padding: 8px;
}}
QHeaderView::section {{
    background-color: {COLORS['sidebar']};
    color: {COLORS['accent']};
    padding: 10px;
    border: none;
    font-weight: bold;
    font-size: 13px;
}}
QScrollBar:vertical {{
    background: {COLORS['sidebar']};
    width: 8px;
    border-radius: 4px;
}}
QScrollBar::handle:vertical {{
    background: {COLORS['card_hover']};
    border-radius: 4px;
    min-height: 30px;
}}
QScrollBar::add-line:vertical, QScrollBar::sub-line:vertical {{
    height: 0px;
}}
QCheckBox {{
    spacing: 8px;
    font-size: 13px;
    color: {COLORS['text']};
}}
QCheckBox::indicator {{
    width: 18px;
    height: 18px;
    border-radius: 4px;
    border: 2px solid {COLORS['card_hover']};
    background: {COLORS['card']};
}}
QCheckBox::indicator:checked {{
    background: {COLORS['accent']};
    border-color: {COLORS['accent']};
}}
QGroupBox {{
    background-color: {COLORS['card']};
    border-radius: 10px;
    margin-top: 10px;
    padding-top: 20px;
    font-weight: bold;
    color: {COLORS['accent']};
    font-size: 14px;
}}
QGroupBox::title {{
    subcontrol-origin: margin;
    left: 15px;
    padding: 0 8px;
}}
QLabel#title {{
    font-size: 22px;
    font-weight: bold;
    color: {COLORS['accent']};
}}
QLabel#subtitle {{
    font-size: 14px;
    color: {COLORS['text_dim']};
}}
QLabel#stat_num {{
    font-size: 36px;
    font-weight: bold;
    color: {COLORS['accent2']};
}}
QLabel#stat_label {{
    font-size: 12px;
    color: {COLORS['text_dim']};
}}
QMessageBox {{
    background-color: {COLORS['bg']};
}}
"""


# ==========================================
# 老婆信息表单对话框（添加/编辑共用）
# ==========================================
class WifeFormDialog(QDialog):
    def __init__(self, parent=None, wife=None):
        super().__init__(parent)
        self.wife = wife  # 传入wife对象则为编辑模式
        self.setWindowTitle("编辑老婆信息" if wife else "添加老婆信息")
        self.setMinimumWidth(460)
        self.setMinimumHeight(560)
        self.selected_image = wife.image if wife else ""  # 选中的图片文件名
        self.setup_ui()
        if wife:
            self.fill_data()  # 编辑模式下填充已有数据
            self.update_image_preview()  # 显示已有头像

    def setup_ui(self):
        """创建表单界面"""
        layout = QFormLayout(self)
        layout.setSpacing(12)
        layout.setContentsMargins(20, 20, 20, 20)

        # 创建各输入控件
        self.name_edit = QLineEdit()
        self.ip_edit = QLineEdit()
        self.age_spin = QSpinBox()
        self.age_spin.setRange(1, 999)
        self.birthday_edit = QLineEdit()
        self.birthday_edit.setPlaceholderText("例如: 8.25")
        self.love_edit = QLineEdit()
        self.love_edit.setPlaceholderText("多个喜好用逗号分隔")
        self.notes_edit = QTextEdit()
        self.notes_edit.setMaximumHeight(80)
        self.notes_edit.setPlaceholderText("可选备注...")
        self.fav_check = QCheckBox("收藏")

        # 图片选择区域（竖直排列：预览 + 按钮）
        image_box = QVBoxLayout()
        self.image_preview = QLabel("暂无图片")
        self.image_preview.setFixedSize(120, 120)
        self.image_preview.setAlignment(Qt.AlignCenter)
        self.image_preview.setStyleSheet(f"""
            background-color: {COLORS['card']};
            border: 2px dashed {COLORS['card_hover']};
            border-radius: 12px;
            color: {COLORS['text_dim']};
        """)
        image_box.addWidget(self.image_preview)

        img_btn_row = QHBoxLayout()
        self.select_img_btn = QPushButton("选择图片")
        self.select_img_btn.setObjectName("accent")
        self.select_img_btn.clicked.connect(self.on_select_image)
        self.remove_img_btn = QPushButton("移除图片")
        self.remove_img_btn.clicked.connect(self.on_remove_image)
        img_btn_row.addWidget(self.select_img_btn)
        img_btn_row.addWidget(self.remove_img_btn)
        image_box.addLayout(img_btn_row)

        # 添加到表单布局
        layout.addRow("头像:", image_box)
        layout.addRow("姓名:", self.name_edit)
        layout.addRow("IP/来源:", self.ip_edit)
        layout.addRow("年龄:", self.age_spin)
        layout.addRow("生日:", self.birthday_edit)
        layout.addRow("喜好:", self.love_edit)
        layout.addRow("收藏:", self.fav_check)
        layout.addRow("备注:", self.notes_edit)

        # 确定/取消按钮
        btns = QDialogButtonBox(QDialogButtonBox.Ok | QDialogButtonBox.Cancel)
        btns.accepted.connect(self.validate_and_accept)
        btns.rejected.connect(self.reject)
        for btn in btns.buttons():
            if btns.buttonRole(btn) == QDialogButtonBox.AcceptRole:
                btn.setObjectName("accent")  # 确定按钮使用强调色
            btn.setMinimumHeight(36)
        layout.addRow(btns)

    def on_select_image(self):
        """选择头像图片"""
        path, _ = QFileDialog.getOpenFileName(
            self, "选择头像图片", "", "图片文件 (*.png *.jpg *.jpeg *.gif *.bmp *.webp)")
        if path:
            filename = WifeManager._copy_image(path)
            if filename:
                self.selected_image = filename
                self.update_image_preview()
            else:
                QMessageBox.warning(self, "提示", "图片复制失败")

    def on_remove_image(self):
        """移除头像图片"""
        self.selected_image = ""
        self.update_image_preview()

    def update_image_preview(self):
        """在预览区显示当前头像"""
        path = WifeManager.image_path(self.selected_image)
        if path:
            pixmap = QPixmap(path)
            if not pixmap.isNull():
                self.image_preview.setPixmap(
                    pixmap.scaled(118, 118, Qt.KeepAspectRatio, Qt.SmoothTransformation))
            else:
                self.image_preview.setText("暂无图片")
        else:
            self.image_preview.setText("暂无图片")

    def fill_data(self):
        """用已有老婆数据填充表单（编辑模式）"""
        self.name_edit.setText(self.wife.name)
        self.ip_edit.setText(self.wife.ip)
        self.age_spin.setValue(self.wife.old)
        self.birthday_edit.setText(self.wife.birthday)
        self.love_edit.setText(self.wife.love)
        self.notes_edit.setText(self.wife.notes)
        self.fav_check.setChecked(self.wife.favorite)

    def validate_and_accept(self):
        """验证输入后关闭对话框"""
        if not self.name_edit.text().strip():
            QMessageBox.warning(self, "提示", "姓名不能为空")
            return
        if not self.ip_edit.text().strip():
            QMessageBox.warning(self, "提示", "IP/来源不能为空")
            return
        self.accept()

    def get_data(self):
        """获取表单中的所有数据"""
        return {
            "name": self.name_edit.text().strip(),
            "ip": self.ip_edit.text().strip(),
            "old": self.age_spin.value(),
            "birthday": self.birthday_edit.text().strip(),
            "love": self.love_edit.text().strip(),
            "notes": self.notes_edit.toPlainText().strip(),
            "favorite": self.fav_check.isChecked(),
            "image": self.selected_image,
        }


# ==========================================
# 老婆详情对话框（显示头像 + 完整信息）
# ==========================================
class WifeDetailDialog(QDialog):
    def __init__(self, wife, parent=None):
        super().__init__(parent)
        self.wife = wife
        self.setWindowTitle("老婆详情")
        self.setMinimumWidth(380)
        self.setup_ui()

    def setup_ui(self):
        """构建详情界面"""
        layout = QVBoxLayout(self)
        layout.setSpacing(14)
        layout.setContentsMargins(24, 24, 24, 24)

        # 头像（大图）
        self.avatar = QLabel()
        self.avatar.setFixedSize(200, 200)
        self.avatar.setAlignment(Qt.AlignCenter)
        self.avatar.setStyleSheet(f"""
            background-color: {COLORS['card']};
            border: 2px solid {COLORS['card_hover']};
            border-radius: 16px;
            color: {COLORS['text_dim']};
        """)
        img_path = WifeManager.image_path(self.wife.image)
        if img_path:
            pixmap = QPixmap(img_path)
            if not pixmap.isNull():
                self.avatar.setPixmap(
                    pixmap.scaled(196, 196, Qt.KeepAspectRatio, Qt.SmoothTransformation))
        else:
            self.avatar.setText("暂无图片")
        layout.addWidget(self.avatar, alignment=Qt.AlignCenter)

        # 姓名
        name_label = QLabel(f"{'★ ' if self.wife.favorite else ''}{self.wife.name}")
        name_label.setAlignment(Qt.AlignCenter)
        name_label.setStyleSheet(
            f"color: {COLORS['accent']}; font-size: 22px; font-weight: bold;")
        layout.addWidget(name_label)

        # 详细信息
        info = QLabel(
            f"IP/来源: {self.wife.ip}\n"
            f"年龄: {self.wife.old} 岁\n"
            f"生日: {self.wife.birthday}\n"
            f"喜好: {self.wife.love}\n"
            f"收藏: {'★ 是' if self.wife.favorite else '☆ 否'}\n"
            f"备注: {self.wife.notes or '无'}"
        )
        info.setAlignment(Qt.AlignLeft)
        info.setStyleSheet(f"color: {COLORS['text']}; font-size: 13px; padding: 8px;")
        info.setWordWrap(True)
        layout.addWidget(info)

        # 关闭按钮
        close_btn = QPushButton("关闭")
        close_btn.setObjectName("accent")
        close_btn.clicked.connect(self.accept)
        layout.addWidget(close_btn)


# ==========================================
# Dashboard 首页（统计总览 + 随机推荐 + 生日提醒）
# ==========================================
class DashboardPage(QWidget):
    def __init__(self, manager, parent=None):
        super().__init__(parent)
        self.manager = manager
        self.setup_ui()
        self.refresh()

    def setup_ui(self):
        """构建 Dashboard 页面布局"""
        layout = QVBoxLayout(self)
        layout.setSpacing(16)
        layout.setContentsMargins(24, 24, 24, 24)

        # 标题
        title = QLabel("Dashboard")
        title.setObjectName("title")
        layout.addWidget(title)

        subtitle = QLabel("My wife - Dashboard")
        subtitle.setObjectName("subtitle")
        layout.addWidget(subtitle)

        # 统计卡片区域（老婆总数、已收藏、生日临近、IP分类数）
        stats_layout = QHBoxLayout()
        self.stat_cards = []
        labels = ["老婆总数", "已收藏", "生日临近", "IP 分类"]
        icons = ["", "", "", ""]
        for i, (label, icon) in enumerate(zip(labels, icons)):
            card = QFrame()
            card.setStyleSheet(f"""
                QFrame {{
                    background-color: {COLORS['card']};
                    border-radius: 12px;
                    padding: 16px;
                }}
            """)
            card_layout = QVBoxLayout(card)
            num_label = QLabel("0")
            num_label.setObjectName("stat_num")
            num_label.setAlignment(Qt.AlignCenter)
            name_label = QLabel(f"{icon} {label}")
            name_label.setObjectName("stat_label")
            name_label.setAlignment(Qt.AlignCenter)
            card_layout.addWidget(num_label)
            card_layout.addWidget(name_label)
            stats_layout.addWidget(card)
            self.stat_cards.append(num_label)
        layout.addLayout(stats_layout)

        # 生日提醒区域
        birthday_group = QGroupBox("生日提醒")
        birthday_layout = QVBoxLayout(birthday_group)
        self.birthday_label = QLabel("暂无近期生日")
        self.birthday_label.setWordWrap(True)
        self.birthday_label.setStyleSheet(f"color: {COLORS['text']}; padding: 8px;")
        birthday_layout.addWidget(self.birthday_label)
        layout.addWidget(birthday_group)

        # 随机推荐区域
        random_group = QGroupBox("随机推荐")
        random_layout = QVBoxLayout(random_group)
        self.random_label = QLabel("")
        self.random_label.setWordWrap(True)
        self.random_label.setStyleSheet(f"color: {COLORS['text']}; padding: 8px;")
        random_btn = QPushButton("今日老婆")
        random_btn.setObjectName("accent")
        random_btn.clicked.connect(self.show_random)
        random_layout.addWidget(self.random_label)
        random_layout.addWidget(random_btn)
        layout.addWidget(random_group)

        layout.addStretch()

    def refresh(self):
        """刷新所有统计数据"""
        count = self.manager.get_wife_count()
        fav_count = len(self.manager.get_favorites())
        upcoming = self.manager.get_upcoming_birthdays(30)
        categories = self.manager.get_categories()

        # 更新统计卡片数字
        self.stat_cards[0].setText(str(count))
        self.stat_cards[1].setText(str(fav_count))
        self.stat_cards[2].setText(str(len(upcoming)))
        self.stat_cards[3].setText(str(len(categories)))

        # 更新生日提醒
        if upcoming:
            lines = []
            for wife, days in upcoming:
                lines.append(f"  {wife.name} ({wife.ip}) - 还有 {days} 天")
            self.birthday_label.setText("\n".join(lines))
        else:
            self.birthday_label.setText("30天内没有生日提醒")

        self.show_random()

    def show_random(self):
        """随机推荐一个老婆"""
        wife = self.manager.get_random_wife()
        if wife:
            countdown = wife.get_birthday_countdown()
            cd_text = f" | 生日倒计时: {countdown}天" if countdown >= 0 else ""
            self.random_label.setText(
                f"{wife.name} ({wife.ip})\n"
                f"年龄: {wife.old} | 生日: {wife.birthday}{cd_text}\n"
                f"喜好: {wife.love}\n"
                f"{'★ 已收藏' if wife.favorite else ''}"
            )
        else:
            self.random_label.setText("暂无老婆信息，快去添加吧喵~")


# ==========================================
# 老婆列表页面（搜索、排序、筛选、收藏、编辑、删除）
# ==========================================
class WifeListPage(QWidget):
    def __init__(self, manager, parent=None):
        super().__init__(parent)
        self.manager = manager
        self.setup_ui()
        self.refresh()

    def setup_ui(self):
        """构建老婆列表页面"""
        layout = QVBoxLayout(self)
        layout.setSpacing(12)
        layout.setContentsMargins(24, 24, 24, 24)

        # 顶部工具栏（搜索、排序、筛选、添加按钮）
        top = QHBoxLayout()
        title = QLabel("老婆列表")
        title.setObjectName("title")
        top.addWidget(title)
        top.addStretch()

        # 搜索框
        self.search_edit = QLineEdit()
        self.search_edit.setPlaceholderText("搜索姓名、IP、喜好")
        self.search_edit.setFixedWidth(250)
        self.search_edit.textChanged.connect(self.on_search)
        top.addWidget(self.search_edit)

        # 排序下拉框
        self.sort_combo = QComboBox()
        self.sort_combo.addItems(["按姓名", "按年龄", "按生日", "按添加时间"])
        self.sort_combo.setFixedWidth(130)
        self.sort_combo.currentIndexChanged.connect(self.on_sort)
        top.addWidget(self.sort_combo)

        # IP筛选下拉框（动态填充）
        self.filter_combo = QComboBox()
        self.filter_combo.setFixedWidth(140)
        self.filter_combo.currentIndexChanged.connect(self.on_filter)
        top.addWidget(self.filter_combo)

        # 仅收藏筛选
        self.fav_filter = QCheckBox("仅收藏")
        self.fav_filter.stateChanged.connect(self.on_filter)
        top.addWidget(self.fav_filter)

        # 添加按钮
        add_btn = QPushButton("+ 添加")
        add_btn.setObjectName("accent")
        add_btn.clicked.connect(self.on_add)
        top.addWidget(add_btn)

        layout.addLayout(top)

        # 数据表格
        self.table = QTableWidget()
        self.table.setColumnCount(8)
        self.table.setHorizontalHeaderLabels(["头像", "收藏", "姓名", "IP", "年龄", "生日", "喜好", "操作"])
        # 设置列宽
        self.table.horizontalHeader().setSectionResizeMode(0, QHeaderView.Fixed)
        self.table.horizontalHeader().resizeSection(0, 60)
        self.table.horizontalHeader().setSectionResizeMode(1, QHeaderView.Fixed)
        self.table.horizontalHeader().resizeSection(1, 40)
        self.table.horizontalHeader().setSectionResizeMode(2, QHeaderView.ResizeToContents)
        self.table.horizontalHeader().setSectionResizeMode(3, QHeaderView.ResizeToContents)
        self.table.horizontalHeader().setSectionResizeMode(4, QHeaderView.ResizeToContents)
        self.table.horizontalHeader().setSectionResizeMode(5, QHeaderView.ResizeToContents)
        self.table.horizontalHeader().setSectionResizeMode(6, QHeaderView.Stretch)
        self.table.horizontalHeader().setSectionResizeMode(7, QHeaderView.Fixed)
        self.table.horizontalHeader().resizeSection(7, 180)
        self.table.verticalHeader().setVisible(False)
        self.table.setAlternatingRowColors(True)
        self.table.setSelectionBehavior(QTableWidget.SelectRows)
        self.table.setEditTriggers(QTableWidget.NoEditTriggers)
        self.table.itemDoubleClicked.connect(self.on_item_double_click)  # 双击头像/姓名查看详情
        layout.addWidget(self.table)

    def refresh(self):
        """刷新列表数据"""
        self._refresh_filter_combo()
        self.on_filter()

    def _refresh_filter_combo(self):
        """动态刷新IP筛选下拉框选项"""
        self.filter_combo.blockSignals(True)
        current = self.filter_combo.currentText()
        self.filter_combo.clear()
        self.filter_combo.addItem("全部 IP")
        for ip in sorted(self.manager.get_categories().keys()):
            self.filter_combo.addItem(ip)
        idx = self.filter_combo.findText(current)
        if idx >= 0:
            self.filter_combo.setCurrentIndex(idx)
        self.filter_combo.blockSignals(False)

    def _current_filter(self):
        """获取当前筛选条件"""
        ip_filter = self.filter_combo.currentText()
        keyword = self.search_edit.text().strip()
        fav_only = self.fav_filter.isChecked()
        sort_keys = ["name", "age", "birthday", "created"]
        sort_key = sort_keys[self.sort_combo.currentIndex()]
        return ip_filter, keyword, fav_only, sort_key

    def on_search(self):
        """搜索框内容变化时触发筛选"""
        self.on_filter()

    def on_sort(self):
        """排序选项变化时触发筛选"""
        self.on_filter()

    def on_filter(self):
        """根据当前筛选条件刷新表格数据"""
        ip_filter, keyword, fav_only, sort_key = self._current_filter()

        # 先按关键词搜索
        if keyword:
            wives = self.manager.search_wives(keyword)
        else:
            wives = self.manager.get_all_wives()

        # 按IP筛选
        if ip_filter != "全部 IP":
            wives = [w for w in wives if w.ip == ip_filter]

        # 仅收藏筛选
        if fav_only:
            wives = [w for w in wives if w.favorite]

        # 排序（先全量排序再过滤，保证排序正确）
        sort_map = {"name": "name", "age": "age", "birthday": "birthday", "created": "created"}
        wives = self.manager.sort_wives(sort_map.get(sort_key, "name"))

        # 重新应用筛选
        if keyword:
            keyword_lower = keyword.lower()
            wives = [w for w in wives if keyword_lower in w.name.lower() or keyword_lower in w.ip.lower() or keyword_lower in w.love.lower()]
        if ip_filter != "全部 IP":
            wives = [w for w in wives if w.ip == ip_filter]
        if fav_only:
            wives = [w for w in wives if w.favorite]

        # 填充表格
        self.table.setRowCount(len(wives))
        for row, wife in enumerate(wives):
            # 头像缩略图
            img_path = WifeManager.image_path(wife.image)
            if img_path:
                img_label = QLabel()
                pixmap = QPixmap(img_path).scaled(
                    44, 44, Qt.KeepAspectRatioByExpanding, Qt.SmoothTransformation)
                # 居中裁剪为圆形
                if pixmap.width() > 44 or pixmap.height() > 44:
                    pixmap = pixmap.copy(
                        (pixmap.width() - 44) // 2, (pixmap.height() - 44) // 2, 44, 44)
                img_label.setPixmap(pixmap)
            else:
                img_label = QLabel("无图")
                img_label.setAlignment(Qt.AlignCenter)
                img_label.setStyleSheet(f"color: {COLORS['text_dim']}; font-size: 10px;")
            img_label.setAlignment(Qt.AlignCenter)
            self.table.setCellWidget(row, 0, img_label)

            # 收藏星标
            fav_item = QTableWidgetItem("★" if wife.favorite else "☆")
            fav_item.setTextAlignment(Qt.AlignCenter)
            if wife.favorite:
                fav_item.setForeground(QColor(COLORS["yellow"]))
            self.table.setItem(row, 1, fav_item)
            self.table.setItem(row, 2, QTableWidgetItem(wife.name))
            self.table.setItem(row, 3, QTableWidgetItem(wife.ip))
            age_item = QTableWidgetItem(str(wife.old))
            age_item.setTextAlignment(Qt.AlignCenter)
            self.table.setItem(row, 4, age_item)
            self.table.setItem(row, 5, QTableWidgetItem(wife.birthday))
            self.table.setItem(row, 6, QTableWidgetItem(wife.love))

            # 操作按钮区域（收藏、编辑、删除）
            ops_widget = QWidget()
            ops_layout = QHBoxLayout(ops_widget)
            ops_layout.setContentsMargins(4, 2, 4, 2)
            ops_layout.setSpacing(4)

            fav_btn = QPushButton("★" if wife.favorite else "☆")
            fav_btn.setObjectName("fav_star")
            fav_btn.setToolTip("收藏/取消")
            fav_btn.setStyleSheet(f"color: {COLORS['yellow'] if wife.favorite else COLORS['text_dim']}; font-size: 16px;")
            fav_btn.clicked.connect(lambda _, n=wife.name: self.toggle_fav(n))

            edit_btn = QPushButton("编辑")
            edit_btn.setStyleSheet(f"background-color: {COLORS['accent3']}; color: {COLORS['bg']}; padding: 4px 10px; border-radius: 4px; font-size: 12px;")
            edit_btn.clicked.connect(lambda _, n=wife.name: self.on_edit(n))

            del_btn = QPushButton("删除")
            del_btn.setObjectName("danger")
            del_btn.setStyleSheet(f"background-color: {COLORS['red']}; color: {COLORS['bg']}; padding: 4px 10px; border-radius: 4px; font-size: 12px;")
            del_btn.clicked.connect(lambda _, n=wife.name: self.on_delete(n))

            ops_layout.addWidget(fav_btn)
            ops_layout.addWidget(edit_btn)
            ops_layout.addWidget(del_btn)
            self.table.setCellWidget(row, 7, ops_widget)

    def toggle_fav(self, name):
        """切换收藏状态"""
        self.manager.toggle_favorite(name)
        self.on_filter()

    def on_add(self):
        """打开添加老婆对话框"""
        dlg = WifeFormDialog(self)
        if dlg.exec_() == QDialog.Accepted:
            data = dlg.get_data()
            success, msg = self.manager.add_wife(
                data["ip"], data["name"], data["old"],
                data["birthday"], data["love"],
                data["notes"], data["favorite"],
                data["image"],
            )
            if success:
                QMessageBox.information(self, "成功", msg)
            else:
                QMessageBox.warning(self, "提示", msg)
            self.refresh()

    def on_edit(self, name):
        """打开编辑老婆对话框"""
        wife = self.manager.get_wife(name)
        if not wife:
            return
        dlg = WifeFormDialog(self, wife)
        if dlg.exec_() == QDialog.Accepted:
            data = dlg.get_data()
            success, msg = self.manager.update_wife(
                name, data["ip"], data["name"], data["old"],
                data["birthday"], data["love"],
                data["notes"], data["favorite"],
                data["image"],
            )
            if success:
                QMessageBox.information(self, "成功", msg)
            else:
                QMessageBox.warning(self, "提示", msg)
            self.refresh()

    def on_item_double_click(self, item):
        """双击列表行查看详情"""
        row = item.row()
        name_item = self.table.item(row, 2)  # 姓名列
        if name_item:
            self.show_detail(name_item.text())

    def show_detail(self, name):
        """打开老婆详情对话框（显示头像）"""
        wife = self.manager.get_wife(name)
        if wife:
            dlg = WifeDetailDialog(wife, self)
            dlg.exec_()

    def on_delete(self, name):
        """删除老婆信息（需确认）"""
        reply = QMessageBox.question(
            self, "确认删除", f"确定要删除 {name} 的信息吗?",
            QMessageBox.Yes | QMessageBox.No, QMessageBox.No,
        )
        if reply == QMessageBox.Yes:
            success, msg = self.manager.delete_wife_by_name(name)
            if success:
                QMessageBox.information(self, "成功", msg)
            else:
                QMessageBox.warning(self, "提示", msg)
            self.refresh()


# ==========================================
# 分类管理页面（按IP来源分组展示）
# ==========================================
class CategoryPage(QWidget):
    def __init__(self, manager, parent=None):
        super().__init__(parent)
        self.manager = manager
        self.setup_ui()

    def setup_ui(self):
        """构建分类管理页面"""
        self.layout = QVBoxLayout(self)
        self.layout.setSpacing(12)
        self.layout.setContentsMargins(24, 24, 24, 24)

        title = QLabel("分类管理")
        title.setObjectName("title")
        self.layout.addWidget(title)

        subtitle = QLabel("按 IP / 来源分组查看老婆信息")
        subtitle.setObjectName("subtitle")
        self.layout.addWidget(subtitle)

        # 可滚动的内容区域
        self.scroll = QScrollArea()
        self.scroll.setWidgetResizable(True)
        self.scroll.setStyleSheet("QScrollArea { border: none; background: transparent; }")
        self.content = QWidget()
        self.content_layout = QVBoxLayout(self.content)
        self.content_layout.setSpacing(12)
        self.scroll.setWidget(self.content)
        self.layout.addWidget(self.scroll)

    def refresh(self):
        """刷新分类数据"""
        # 清空旧内容
        while self.content_layout.count():
            item = self.content_layout.takeAt(0)
            if item.widget():
                item.widget().deleteLater()

        categories = self.manager.get_categories()
        if not categories:
            empty = QLabel("暂无分类数据")
            empty.setAlignment(Qt.AlignCenter)
            empty.setStyleSheet(f"color: {COLORS['text_dim']}; font-size: 16px; padding: 40px;")
            self.content_layout.addWidget(empty)
            return

        # 按IP分组显示
        for ip, wives in categories.items():
            group = QGroupBox(f"{ip} ({len(wives)} 人)")
            group_layout = QVBoxLayout(group)
            for wife in wives:
                cd = wife.get_birthday_countdown()
                cd_text = f" | 生日倒计时: {cd}天" if cd >= 0 else ""
                info = QLabel(
                    f"{'★ ' if wife.favorite else ''}{wife.name} | {wife.old}岁 | "
                    f"{wife.birthday}{cd_text}\n喜好: {wife.love}"
                )
                info.setStyleSheet(f"color: {COLORS['text']}; padding: 4px; font-size: 13px;")
                info.setWordWrap(True)
                group_layout.addWidget(info)
            self.content_layout.addWidget(group)

        self.content_layout.addStretch()


# ==========================================
# 生日日历页面（按时间排序展示所有生日）
# ==========================================
class BirthdayPage(QWidget):
    def __init__(self, manager, parent=None):
        super().__init__(parent)
        self.manager = manager
        self.setup_ui()

    def setup_ui(self):
        """构建生日日历页面"""
        layout = QVBoxLayout(self)
        layout.setSpacing(12)
        layout.setContentsMargins(24, 24, 24, 24)

        title = QLabel("生日日历")
        title.setObjectName("title")
        layout.addWidget(title)

        subtitle = QLabel("按时间排序展示所有老婆的生日和倒计时")
        subtitle.setObjectName("subtitle")
        layout.addWidget(subtitle)

        # 生日表格
        self.table = QTableWidget()
        self.table.setColumnCount(5)
        self.table.setHorizontalHeaderLabels(["姓名", "IP", "生日", "倒计时(天)", "状态"])
        self.table.horizontalHeader().setSectionResizeMode(QHeaderView.Stretch)
        self.table.verticalHeader().setVisible(False)
        self.table.setAlternatingRowColors(True)
        self.table.setEditTriggers(QTableWidget.NoEditTriggers)
        layout.addWidget(self.table)

    def refresh(self):
        """刷新生日数据，按倒计时排序"""
        wives = self.manager.get_birthday_sorted()
        self.table.setRowCount(len(wives))
        for row, wife in enumerate(wives):
            self.table.setItem(row, 0, QTableWidgetItem(wife.name))
            self.table.setItem(row, 1, QTableWidgetItem(wife.ip))
            self.table.setItem(row, 2, QTableWidgetItem(wife.birthday))
            countdown = wife.get_birthday_countdown()
            cd_item = QTableWidgetItem(str(countdown) if countdown >= 0 else "-")
            cd_item.setTextAlignment(Qt.AlignCenter)
            self.table.setItem(row, 3, cd_item)

            # 根据倒计时设置状态标签和颜色
            if countdown == 0:
                status = "今天生日!"
                color = COLORS["pink"]
            elif 0 < countdown <= 7:
                status = "即将到来"
                color = COLORS["orange"]
            elif 0 < countdown <= 30:
                status = "近期"
                color = COLORS["yellow"]
            else:
                status = "还早"
                color = COLORS["text_dim"]

            status_item = QTableWidgetItem(status)
            status_item.setTextAlignment(Qt.AlignCenter)
            status_item.setForeground(QColor(color))
            self.table.setItem(row, 4, status_item)


# 数据统计页面（年龄统计、喜好偏好、IP分布）
class StatsPage(QWidget):
    def __init__(self, manager, parent=None):
        super().__init__(parent)
        self.manager = manager
        self.setup_ui()

    def setup_ui(self):
        """构建数据统计页面"""
        layout = QVBoxLayout(self)
        layout.setSpacing(12)
        layout.setContentsMargins(24, 24, 24, 24)

        title = QLabel("数据统计")
        title.setObjectName("title")
        layout.addWidget(title)

        # 可滚动的内容区域
        self.scroll = QScrollArea()
        self.scroll.setWidgetResizable(True)
        self.scroll.setStyleSheet("QScrollArea { border: none; background: transparent; }")
        self.content = QWidget()
        self.content_layout = QVBoxLayout(self.content)
        self.content_layout.setSpacing(12)
        self.scroll.setWidget(self.content)
        layout.addWidget(self.scroll)

    def refresh(self):
        """刷新统计数据"""
        # 清空旧内容
        while self.content_layout.count():
            item = self.content_layout.takeAt(0)
            if item.widget():
                item.widget().deleteLater()

        if self.manager.get_wife_count() == 0:
            empty = QLabel("暂无数据")
            empty.setAlignment(Qt.AlignCenter)
            self.content_layout.addWidget(empty)
            return

        # 获取统计数据
        age_stats = self.manager.get_age_stats()
        love_stats = self.manager.get_love_stats()

        # 年龄统计卡片
        age_group = QGroupBox("年龄统计")
        age_layout = QGridLayout(age_group)
        for i, (label, val) in enumerate([
            ("最小年龄", f"{age_stats['min']} 岁"),
            ("最大年龄", f"{age_stats['max']} 岁"),
            ("平均年龄", f"{age_stats['avg']:.1f} 岁"),
        ]):
            lbl = QLabel(label)
            lbl.setStyleSheet(f"color: {COLORS['text_dim']}; font-size: 12px;")
            val_lbl = QLabel(val)
            val_lbl.setStyleSheet(f"color: {COLORS['accent2']}; font-size: 20px; font-weight: bold;")
            age_layout.addWidget(lbl, 0, i * 2)
            age_layout.addWidget(val_lbl, 1, i * 2)
        self.content_layout.addWidget(age_group)

        # 喜好偏好top10
        if love_stats:
            love_group = QGroupBox("喜好偏好 TOP 10")
            love_layout = QVBoxLayout(love_group)
            for item, count in love_stats.most_common(10):
                row = QHBoxLayout()
                name_lbl = QLabel(item)
                name_lbl.setStyleSheet(f"color: {COLORS['text']};")
                bar = QLabel(f"{'█' * count} ({count})")
                bar.setStyleSheet(f"color: {COLORS['accent']};")
                row.addWidget(name_lbl)
                row.addWidget(bar)
                love_layout.addLayout(row)
            self.content_layout.addWidget(love_group)

        # IP来源分布
        cat_group = QGroupBox("IP 来源分布")
        cat_layout = QVBoxLayout(cat_group)
        categories = self.manager.get_categories()
        for ip, wives in sorted(categories.items(), key=lambda x: -len(x[1])):
            row = QHBoxLayout()
            name_lbl = QLabel(ip)
            name_lbl.setStyleSheet(f"color: {COLORS['text']};")
            count_lbl = QLabel(f"{len(wives)} 人")
            count_lbl.setStyleSheet(f"color: {COLORS['green']}; font-weight: bold;")
            bar_lbl = QLabel(f"{'█' * len(wives)}")
            bar_lbl.setStyleSheet(f"color: {COLORS['accent2']};")
            row.addWidget(name_lbl)
            row.addWidget(bar_lbl)
            row.addWidget(count_lbl)
            cat_layout.addLayout(row)
        self.content_layout.addWidget(cat_group)

        self.content_layout.addStretch()


# 导入导出页面（JSON/CSV 格式）

class ImportExportPage(QWidget):
    def __init__(self, manager, parent=None):
        super().__init__(parent)
        self.manager = manager
        self.setup_ui()

    def setup_ui(self):
        """构建导入导出页面"""
        layout = QVBoxLayout(self)
        layout.setSpacing(16)
        layout.setContentsMargins(24, 24, 24, 24)

        title = QLabel("导入 / 导出")
        title.setObjectName("title")
        layout.addWidget(title)

        # 导出区域
        export_group = QGroupBox("导出数据")
        export_layout = QHBoxLayout(export_group)

        self.export_json_btn = QPushButton("导出为 JSON")
        self.export_json_btn.setObjectName("accent")
        self.export_json_btn.clicked.connect(self.export_json)
        export_layout.addWidget(self.export_json_btn)

        self.export_csv_btn = QPushButton("导出为 CSV")
        self.export_csv_btn.clicked.connect(self.export_csv)
        export_layout.addWidget(self.export_csv_btn)

        layout.addWidget(export_group)

        # 导入区域
        import_group = QGroupBox("导入数据")
        import_layout = QHBoxLayout(import_group)

        self.import_json_btn = QPushButton("从 JSON 导入")
        self.import_json_btn.clicked.connect(self.import_json)
        import_layout.addWidget(self.import_json_btn)

        self.import_csv_btn = QPushButton("从 CSV 导入")
        self.import_csv_btn.clicked.connect(self.import_csv)
        import_layout.addWidget(self.import_csv_btn)

        layout.addWidget(import_group)

        # 提示信息
        info = QLabel("导入不会覆盖已有数据（以姓名为唯一标识，已存在则跳过）")
        info.setObjectName("subtitle")
        info.setWordWrap(True)
        layout.addWidget(info)

        layout.addStretch()

    def export_json(self):
        """导出为JSON文件"""
        path, _ = QFileDialog.getSaveFileName(self, "导出 JSON", "wives.json", "JSON Files (*.json)")
        if path:
            success, msg = self.manager.export_json(path)
            QMessageBox.information(self, "导出结果", msg)

    def export_csv(self):
        """导出为CSV文件"""
        path, _ = QFileDialog.getSaveFileName(self, "导出 CSV", "wives.csv", "CSV Files (*.csv)")
        if path:
            success, msg = self.manager.export_csv(path)
            QMessageBox.information(self, "导出结果", msg)

    def import_json(self):
        """从JSON文件导入"""
        path, _ = QFileDialog.getOpenFileName(self, "导入 JSON", "", "JSON Files (*.json)")
        if path:
            success, msg = self.manager.import_json(path)
            if success:
                QMessageBox.information(self, "导入结果", msg)
            else:
                QMessageBox.warning(self, "导入失败", msg)

    def import_csv(self):
        """从CSV文件导入"""
        path, _ = QFileDialog.getOpenFileName(self, "导入 CSV", "", "CSV Files (*.csv)")
        if path:
            success, msg = self.manager.import_csv(path)
            if success:
                QMessageBox.information(self, "导入结果", msg)
            else:
                QMessageBox.warning(self, "导入失败", msg)


# 主窗口（侧边栏导航 + 页面切换）


class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("My wife v2.0")
        self.setMinimumSize(1100, 700)
        self.resize(1200, 750)

        # 创建管理器并加载预设数据
        self.manager = WifeManager()
        self._add_default_data()

        # 主布局：侧边栏 + 分隔线 + 页面堆栈
        central = QWidget()
        self.setCentralWidget(central)
        main_layout = QHBoxLayout(central)
        main_layout.setContentsMargins(0, 0, 0, 0)
        main_layout.setSpacing(0)

        # 侧边栏
        self.sidebar = self._create_sidebar()
        main_layout.addWidget(self.sidebar)

        # 分隔线
        separator = QFrame()
        separator.setFrameShape(QFrame.VLine)
        separator.setStyleSheet(f"color: {COLORS['card_hover']};")
        main_layout.addWidget(separator)

        # 页面堆栈
        self.stack = QStackedWidget()
        main_layout.addWidget(self.stack)

        self.pages = {}
        self._create_pages()

        self.nav_buttons = []
        self._setup_nav()

        # 默认显示Dashboard页面
        self.switch_page("dashboard")

    def _add_default_data(self):
        """添加预设的老婆信息"""
        self.manager.add_wife("第五人格", "克洛伊", 27, "8.25", "有品位的奢侈品,高档食物", "求生者", True)
        self.manager.add_wife("崩坏三", "丽塔", 22, "3.1", "完美的料理,干净的工作环境", "女武神·暗蔷薇")
        self.manager.add_wife("赛马娘", "米浴", 6, "3.5", "蓝蔷薇,美好的事物", "伤心一击的黑色马娘")

    def _create_sidebar(self):
        """创建侧边栏导航"""
        sidebar = QFrame()
        sidebar.setObjectName("sidebar_frame")
        sidebar.setFixedWidth(220)
        sidebar.setStyleSheet(f"""
            QFrame#sidebar_frame {{
                background-color: {COLORS['sidebar']};
            }}
        """)
        layout = QVBoxLayout(sidebar)
        layout.setContentsMargins(12, 16, 12, 16)
        layout.setSpacing(4)

        # Logo
        logo = QLabel("My Wifes")
        logo.setAlignment(Qt.AlignCenter)
        logo.setStyleSheet(f"""
            font-size: 20px;
            font-weight: bold;
            color: {COLORS['accent']};
            padding: 12px;
            padding-bottom: 20px;
        """)
        layout.addWidget(logo)

        # 导航按钮数据
        self.nav_data = [
            ("dashboard", "  Dashboard"),
            ("list", "  老婆列表"),
            ("category", "  分类管理"),
            ("birthday", "  生日日历"),
            ("stats", "  数据统计"),
            ("import_export", "  导入/导出"),
        ]

        # 创建导航按钮
        self.nav_buttons = []
        for key, label in self.nav_data:
            btn = QPushButton(label)
            btn.setObjectName("nav_btn")
            btn.clicked.connect(lambda _, k=key: self.switch_page(k))
            layout.addWidget(btn)
            self.nav_buttons.append((key, btn))

        layout.addStretch()

        # 版本信息
        version = QLabel("v2.0 | PyQt5")
        version.setObjectName("subtitle")
        version.setAlignment(Qt.AlignCenter)
        layout.addWidget(version)

        return sidebar

    def _create_pages(self):
        """创建所有页面实例"""
        self.pages["dashboard"] = DashboardPage(self.manager)
        self.pages["list"] = WifeListPage(self.manager)
        self.pages["category"] = CategoryPage(self.manager)
        self.pages["birthday"] = BirthdayPage(self.manager)
        self.pages["stats"] = StatsPage(self.manager)
        self.pages["import_export"] = ImportExportPage(self.manager)

        for page in self.pages.values():
            self.stack.addWidget(page)

    def _setup_nav(self):
        """初始化导航（暂无需额外操作）"""
        pass

    def switch_page(self, key):
        """切换到指定页面"""
        if key in self.pages:
            self.stack.setCurrentWidget(self.pages[key])
            # 更新侧边栏按钮的激活状态
            for nav_key, btn in self.nav_buttons:
                btn.setProperty("active", nav_key == key)
                btn.style().unpolish(btn)
                btn.style().polish(btn)
            # 刷新页面数据
            self.pages[key].refresh()


# 程序入口

def main():
    """启动应用程序"""
    app = QApplication(sys.argv)
    app.setStyleSheet(STYLESHEET)  # 应用全局样式
    app.setFont(QFont("Microsoft YaHei", 10))  # 设置默认字体
    window = MainWindow()
    window.show()
    sys.exit(app.exec_())


if __name__ == "__main__":
    main()
