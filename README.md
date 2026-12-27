# 大白龙抽卡模拟器（Android 项目初版）

这是把原来的命令行 Python 抽卡程序改成 Kivy 手机界面的初版。

## 当前功能
- 输入抽卡次数（1～10000）
- 开始抽卡按钮
- 显示每次抽卡结果，并按稀有度着色
- 显示抽卡统计和隐藏彩蛋
- 保留原程序的权重与保底逻辑

## 重要说明
当前目录是 APK 的项目源码，不是已经编译好的 APK。
Kivy/Buildozer 通常需要 Linux 构建环境。仅在 Android 的 Termux 里直接编译会比较折腾；
可以之后用 Linux 电脑，或配置 GitHub Actions 云端构建。

## Linux 构建命令（后续使用）
```bash
python3 -m pip install --user buildozer
buildozer android debug
```
首次构建会下载 Android SDK/NDK 等依赖，需要网络和较多磁盘空间。
生成的 APK 通常位于 `bin/` 目录。

## 运行逻辑备注
沿用原程序的 pity 计数方式：连续 10 次没有抽到五星后，下一次强制五星。
