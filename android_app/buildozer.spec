[app]

# App 基本信息
title = 老婆信息管理系统
package.name = wifemanager
package.domain = org.wifemanager

# 源代码目录
source.dir = .
source.include_exts = py,png,jpg,kv,atlas,ttf,otf

# 版本
version = 2.0.0

# 依赖
requirements = python3,kivy

# 全局配置
fullscreen = 0
orientation = landscape
android.permissions = INTERNET

# 图标和启动画面
# icon.filename = %(source.dir)s/assets/icon.png
# presplash.filename = %(source.dir)s/assets/presplash.png

# Android 特定配置
android.api = 31
android.minapi = 21
android.ndk = 27c
android.accept_sdk_license = True
android.archs = arm64-v8a

# 包配置
android.add_gradle_m2_repository = True
android.add_local_python_sdk = False
android.add_ads = False

# 日志级别
log_level = 2

# 签名配置（发布时需要）
# android.release_artifact = apk
# android.debuggable = True

# P4A (python-for-android) 配置
p4a.branch = develop

# 窗口配置
window = 0

# 启动画面配置
presplash_color = #1e1e2e
presplash_color_dark = #1e1e2e

[buildozer]
warn_on_root = 0
