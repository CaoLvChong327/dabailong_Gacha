[app]
title = 大白龙抽卡模拟器
package.name = dabaiglongacha
package.domain = org.example
source.dir = .
source.include_exts = py,png,jpg,kv,atlas
version = 1.0
requirements = python3,kivy
p4a.branch = develop
orientation = portrait
fullscreen = 0


# 固定 Android SDK / Build Tools / NDK
android.api = 35
android.minapi = 24
android.build_tools_version = 35.0.0
android.ndk = 28c
android.sdk_path = /usr/local/lib/android/sdk
android.ndk_path = /usr/local/lib/android/sdk/ndk/28.2.13676358
android.skip_update = True
android.accept_sdk_license = True


[buildozer]
log_level = 2
warn_on_root = 1
