# My wife

老婆信息管理系统 —— 桌面端 + 安卓端双平台支持

---

## 项目简介

一个用于收藏和管理“老婆”角色信息的小工具，支持按 IP 来源（游戏/动漫）分类、生日提醒、喜好统计、头像上传等功能。

- 🖥️ **桌面端**：基于 PyQt5，提供完整的 CRUD、搜索、排序、统计与导入/导出
- 📱 **安卓端**：使用原生 Java + Material Design，与桌面端功能保持一致，竖屏优化

---

## 功能列表

- 老婆信息增删改查（姓名、年龄、生日、IP 来源、喜好、备注、收藏状态）
- 头像图片上传（桌面端与安卓端均支持）
- 首页 Dashboard：统计卡片 + 生日提醒 + 随机推荐 + 图片轮播
- 列表页：搜索、按姓名/年龄/生日排序、收藏筛选
- 分类管理：按 IP 来源分组展示
- 生日日历：按倒计时排序，标识临近生日
- 数据统计：年龄统计、喜好词频、IP 分布
- 数据导入/导出（JSON / CSV，仅桌面端）
- 双端数据持久化（JSON 本地存储）

---

## 技术栈

| 端 | 技术 |
|---|---|
| 桌面 | Python 3.11+，PyQt5 |
| 安卓 | Java 17，Android Gradle (AGP 8.7.2)，Material Design |
| 构建 | GitHub Actions（自动构建 APK） |

---

## 桌面端使用

### 环境要求
- Python 3.11 或更高版本
- pip

### 安装与运行

```bash
# 克隆仓库
git clone https://github.com/YouHon-star/My-wife.git
cd My-wife

# 安装依赖
pip install PyQt5

# 运行
python main.py
```

### 数据存储
- 数据保存在项目目录下的 `wives_data.json`（需手动导入/导出）
- 头像图片存放在 `images/` 目录中

---

## 安卓端构建

### 本地构建（Android Studio）

1. 用 Android Studio 打开 `android_app/` 目录
2. 等待 Gradle 同步完成
3. 点击 `Build > Build Bundle(s) / APK(s) > Build APK(s)`

### GitHub Actions 自动构建

项目已配置 GitHub Actions 工作流，当 `android_app/` 下代码发生变动（或手动触发）时，会自动构建 APK 并作为 Artifact 提供。

1. 进入仓库 `Actions` 页面
2. 选择 `Build Android APK` 工作流
3. 点击 `Run workflow`（或等待 push 触发）
4. 构建完成后，在对应的运行记录中下载 `wifemanager-debug` Artifact

### 手动构建（命令行）

```bash
cd android_app
./gradlew assembleDebug
# APK 位于 app/build/outputs/apk/debug/app-debug.apk
```

---

## 截图预览

（由于项目仍在迭代中，截图暂缺）

---

## 数据兼容性

- 安卓端与桌面端使用相同的数据结构（JSON），字段包含 `id`, `ip`, `name`, `old`, `birthday`, `love`, `notes`, `favorite`, `image`, `created_at`
- 可将桌面端导出的 JSON 文件直接用于安卓端（需放置到对应存储目录）

---

## 许可证

本项目仅供个人学习与娱乐用途，无开源许可证。

---

## 作者

[YouHon-star](https://github.com/YouHon-star)

---

## 反馈与建议

欢迎在 GitHub Issues 中提出建议或报告问题。
