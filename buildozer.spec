[app]
title = 大白龙抽卡模拟器
package.name = dabaiglongacha
package.domain = org.example
source.dir = .
source.include_exts = py,png,jpg,kv,atlas
version = 1.0
requirements = python3,kivy
orientation = portrait
fullscreen = 0

# 固定 Android SDK / Build Tools 到稳定版本，避免自动挑选预览版
android.api = 35
android.minapi = 23
android.build_tools_version = 35.0.0
android.skip_update = True
android.accept_sdk_license = True

[buildozer]
log_level = 2
warn_on_root = 1
