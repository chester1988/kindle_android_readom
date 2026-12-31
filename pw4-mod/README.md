# PW4 舒适补丁手册（v1.0.3-pw4mod-1）

本目录记录你在 **小蹦大侠（hbyxabc，Readom 原版）→ zmnqaz（PW4 移植版 v1.0.3）** 基础上新增的四项舒适补丁。所有改动直接作用于 Kindle 用户盘上的镜像文件与安装脚本，**不写原厂分区、不改引导**，随时可切回 Kindle 原厂系统。

> 来源声明：本仓库 fork 自 [zmnqaz/kindle_android_readom](https://github.com/zmnqaz/kindle_android_readom)，上游设计、代码与许可原样保留。

## 一、四项改动总览

| 补丁 | 修改位置 | 真机验证结果 |
|---|---|---|
| 前光最低档关闭 | `device/amazon/pw3/overlay/frameworks/base/core/res/res/values/config.xml` | 已验证：滑杆最左全灭，25 档不变 |
| 合盖休眠 / 开盖唤醒 | `device/amazon/pw4/porting/kernel/patches/0038-PW4-Android-rex_hall-report-SW_LID-for-cover.patch` | 已验证：随重建内核跑通 |
| 评论区滚动按钮 | `apps/CommentScrollPad/`（独立 APK 源码） | 已验证：弹层右下角 ▲/▼，不遮挡内容 |
| 亮度 25 格长条 | `patches/ToggleSeekBar-grid.smali` + `tools/` | 已验证：两处共用，点格选档、−/+ 不连发、0 全灭 |

## 二、逐项说明

### 01 · 前光最低档真正关闭

上游的 `config_screenBrightnessSettingMinimum` 为 1，导致亮度滑杆拉到最左仍留一点背光。改为 0 后，`brightness 0` 对应前光完全关闭，25 档总数不变；夜间阅读不受余光干扰。

### 02 · 合盖休眠 / 开盖唤醒

启用 `rex_hall` 的 `HALL_INPUT_EVENT`，并加入内核补丁 `0038-PW4-Android-rex_hall-report-SW_LID-for-cover.patch`，让保护盖合上/打开时上报 `SW_LID` 事件，由 Android 电源管理接管休眠与唤醒。

### 03 · 微信读书评论区滚动按钮

`apps/CommentScrollPad/` 是一个独立普通 APK（`org.readom.commentscrollpad`），通过无障碍服务识别「正文划线点开的评论弹层」，在右下角显示 ▲ / ▼ 两个小按钮：短距滑动只滚评论，不带动正文翻页，停靠在右侧不遮挡评论卡片。它不改动系统镜像，从本版 Release 单独安装并在「设置 → 无障碍」开启即可。

### 04 · 亮度 25 格方格条

`SystemUI` 的下拉面板与「设置 → 显示 → 亮度」弹窗共用 `com.android.systemui.settings.ToggleSeekBar`。本补丁把它改成 25 格横向长方格（每格约 27×18 px，格距 0.5dp，左 − 右 + 按钮 36dp、触区 46dp）：点格选档、−/+ 单击不连发、0 格全灭；自绘、无动画、仅档位变化时重绘，不增加耗电。

前后对比见 [`screenshots/04-before-settings-dialog.png`](screenshots/04-before-settings-dialog.png) 与 [`screenshots/04-after-dialog-mid.png`](screenshots/04-after-dialog-mid.png)，下拉面板见 [`screenshots/04-after-qspanel-mid.png`](screenshots/04-after-qspanel-mid.png)。

## 三、亮度方格条的构建链

因为 `SystemUI` 的 dex 内嵌在 `SystemUI.vdex`，只替换 APK 中的 `classes.dex` 不够，需要把新的 `odex` 与 `vdex` 一并写回 `system.img`。

1. 从设备取 `SystemUI.vdex`，用 `tools/dequicken.py` 去加速还原原始 dex；
2. baksmali 后替换 `ToggleSeekBar.smali` → smali 重新编译成 `classes.dex`；
3. 打包暂存 APK，在设备上用 `dex2oat` 生成新的 `SystemUI.odex` + `SystemUI.vdex` 并拉回；
4. `tools/ui-odex-patch.py` 将两文件写入 `system.img` 的 ext4 空闲区（原位改块位图、组描述符与 inode）；
5. `tools/build_ui_image.py` 重算 helper 与 `Readom.sh` 中两处系统哈希；
6. `tools/deploy_grid.py` 在 Kindle 原生系统（出现 U 盘）时写回并回读校验。

**构建避坑（留给以后迭代）**：必须以去加速得到的**干净 smali 树**为基底；对带 `#disallowed odex opcode` 的修补树做批量替换会静默失效，导致方法体末尾残留 `nop` 或把方法调用替成 `nop`，引发 `SystemUI` 的 `VerifyError`。编译后务必核对 `classes.dex` 校验和、`odex` 体积量级（约 9.29 MB）与 vdex 内嵌 checksum 三者一致，再写盘。

## 四、目录索引

```text
apps/CommentScrollPad/          # 评论区滚动按钮完整源码
patches/ToggleSeekBar-grid.smali# 实测通过的 v2 方格条源码
tools/dequicken.py              # vdex → 原始 dex
tools/ext4_tools.py             # ext4 镜像结构读写
tools/ui-odex-patch.py          # 原位替换 SystemUI.odex / .vdex
tools/build_ui_image.py         # 重算 helper 与 Readom.sh 哈希
tools/deploy_grid.py            # 原生系统下写盘并回读校验
docs/04-brightness-grid-log.md  # 完整调试、耗电与回退记录
docs/ISSUE_DRAFTS.md            # 给上游的 Issue 草稿（仅归档，不发送）
screenshots/                    # 真机前后对比截图
```

## 五、未发布的尝试

12-30 晚间曾改为单行竖长方格，因 smali 修补引发 SystemUI `VerifyError` 连续崩溃，已回退到这份实测通过的横向长方格版本；分析保留在 [`docs/04-brightness-grid-log.md`](docs/04-brightness-grid-log.md)，供以后重开时避坑。给上游的 Issue 草稿只作归档，不打扰原作者。
