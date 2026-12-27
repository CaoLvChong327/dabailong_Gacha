[app]
title = 大白龙抽卡模拟器
package.name = dabaiglongacha
package.domain = org.example
source.dir = .
source.include_exts = py,png,jpg,kv,atlas,otf
version = 1.0
requirements = python3,kivy
p4a.branch = develop
orientation = portrait
fullscreen = 0

# 固定 Android SDK / Build Tools 到稳定版本，避免自动挑选预览版
android.api = 35
android.minapi = 24
android.build_tools_version = 35.0.0

[buildozer]
log_level = 2
warn_on_root = 1
