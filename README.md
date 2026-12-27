# 大白龙抽卡模拟器 - 修复版安卓构建项目

本项目包含 Kivy 手机界面和 GitHub Actions 自动构建配置。

## 本次修复
- 固定 Buildozer 为 1.5.0，避免安装到未固定的开发版构建工具。
- 在 buildozer.spec 中固定 Android API 35 和 Build Tools 35.0.0，避免自动选择 `38.0.0rc2` 预览版本。
- GitHub Actions 会保留完整 build.log；失败时可从 Actions 的 Artifacts 下载 `Build-Error-Log`。

## 文件
- `main.py`：抽卡应用程序
- `buildozer.spec`：安卓打包配置
- `.github/workflows/android.yml`：GitHub 云端编译流程

## 使用
将以上文件按相同路径放进 GitHub 仓库并提交。然后打开 Actions，运行 `Build Android APK`。成功后在运行记录页面的 Artifacts 下载 `DabaiLong-Gacha-APK`。
