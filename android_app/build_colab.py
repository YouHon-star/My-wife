# ============================================================
# 老婆信息管理系统 - Android APK 构建脚本
# 使用方法：在 Google Colab 中运行此脚本
# ============================================================

# 1. 挂载 Google Drive（可选，用于保存 APK）
from google.colab import drive
drive.mount('/content/drive')

# 2. 克隆项目或上传 android_app 文件夹
# 方法A：如果你已将 android_app 上传到 Google Drive
# !cp -r /content/drive/MyDrive/android_app /content/android_app

# 方法B：直接在 Colab 中创建文件（将下方内容替换为你的实际代码）
# !mkdir -p /content/android_app

# 3. 安装构建依赖
!apt-get update
!apt-get install -y build-essential git python3-pip autoconf libtool pkg-config \
    zlib1g-dev libncurses5-dev libncursesw5-dev cmake libffi-dev libssl-dev \
    automake zip unzip openjdk-17-jdk wget lld

!pip install buildozer cython

# 4. 构建 APK
%cd /content/android_app
!buildozer android debug --yes

# 5. 复制 APK 到 Google Drive
import glob
apk_files = glob.glob('/content/android_app/bin/*.apk')
if apk_files:
    for apk in apk_files:
        !cp {apk} /content/drive/MyDrive/
        print(f"APK saved: {apk}")
else:
    print("Build failed - no APK found")
