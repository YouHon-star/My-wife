# 老婆信息管理系统 - 安卓版

## 项目说明

本项目是"老婆信息管理系统"的安卓移植版，使用 Kivy 框架重写了 UI 界面。

## 目录结构

```
android_app/
├── main.py              # 主应用入口（Kivy UI）
├── myxp_class.py        # 数据模型类
├── wife_manager.py      # 管理器类
├── buildozer.spec       # Buildozer 配置文件
├── assets/              # 资源文件目录
└── README.md            # 本说明文件
```

## 功能特性

- Dashboard 总览（统计卡片、生日提醒、随机推荐）
- 老婆列表（搜索、排序、收藏、编辑、删除）
- 分类管理（按 IP 来源分组）
- 生日日历（倒计时排序、状态标记）
- 数据统计（年龄统计、喜好偏好、IP 分布）
- 本地数据持久化存储

## 构建 APK

### 环境要求

- Linux 系统（推荐 Ubuntu 20.04+）
- Python 3.8+
- Buildozer

### 安装 Buildozer

```bash
pip install buildozer
```

### 构建步骤

1. 将 `android_app` 目录复制到 Linux 环境

2. 进入项目目录：
   ```bash
   cd android_app
   ```

3. 初始化 Buildozer（首次）：
   ```bash
   buildozer init
   ```

4. 构建 Debug APK：
   ```bash
   buildozer android debug
   ```

5. 构建 Release APK：
   ```bash
   buildozer android release
   ```

### APK 输出位置

构建完成后，APK 文件位于：
```
android_app/bin/
```

## 在 Google Colab 中构建（无需本地 Linux）

如果只有 Windows/Mac，可以使用 Google Colab 构建：

1. 打开 Google Colab
2. 运行以下命令：

```python
!pip install buildozer
!sudo apt-get install -y python3-pip build-essential git ffmpeg \
    libsdl2-dev libsdl2-image-dev libsdl2-mixer-dev libsdl2-ttf-dev \
    libportmidi-dev libswscale-dev libavformat-dev libavcodec-dev \
    zlib1g-dev libgstreamer1.0 gstreamer1.0-plugins-good \
    gstreamer1.0-plugins-bad automake autoconf libtool
!buildozer android debug
```

## 注意事项

1. 首次构建会下载 Android SDK/NDK，需要较长时间（约 10-30 分钟）
2. 构建需要稳定的网络连接
3. Release 版本需要配置签名密钥
4. 建议在 Linux 环境或 Google Colab 中构建
