# 大白龙抽卡模拟器（中文字体修复版）

本项目包含 Kivy 手机界面，并将简体中文字体随 APK 一起打包，修复 Android 上中文显示为方框的问题。

## 文件

- `main.py`：抽卡应用程序
- `buildozer.spec`：安卓打包配置，已将 `.otf` 字体加入打包范围
- `NotoSansSC-Regular.otf`：简体中文字体（Noto Sans SC，SIL Open Font License 1.1）

## 构建

将这三个文件放在 GitHub 仓库同一目录，提交后运行原来的 GitHub Actions 工作流即可。

如果你原来的仓库还有 `.github/workflows/android.yml`，请保留它，不需要用本项目覆盖或删除工作流。

## 本次修复

- 所有 Kivy 文字控件明确使用随项目打包的简体中文字体。
- `buildozer.spec` 增加 `otf` 文件打包支持。
- 保留原来的紫色界面、抽卡权重和十连保底逻辑。
- 统计区域加高，避免统计行显示拥挤。
- 隐藏彩蛋文字去掉可能无法显示的彩色 Emoji。
