# PW4 舒适补丁（v1.0.3-pw4mod-1）

本目录记录你在 **小蹦大侠（Readom 原版）→ zmnqaz（PW4 移植版 v1.0.3）** 基础上新增的四项舒适补丁。所有改动直接作用于 Kindle 用户盘上的镜像文件与安装脚本，**不写原厂分区、不改引导**，随时可切回 Kindle 原厂系统。

## 四项改动与验证状态

| 补丁 | 位置 | 真机状态 |
|---|---|---|
| 前光最低档关闭 | `device/amazon/pw3/overlay/.../config.xml` | 已验证：滑杆最左全灭，25 档不变 |
| 合盖休眠 / 开盖唤醒 | `device/amazon/pw4/porting/kernel/patches/0038-*.patch` | 已验证：随重建内核跑通 |
| 评论区滚动按钮 | `apps/CommentScrollPad/`（独立 APK 源码） | 已验证：弹层右下角 ▲/▼，不遮挡内容 |
| 亮度 25 格长条 | `patches/ToggleSeekBar-grid.smali` + `tools/` | 已验证：两处共用，点格选档、−/+ 不连发、0 全灭 |

## 亮度方格条的原理

`SystemUI` 的下拉面板与「设置→亮度」弹窗共用 `com.android.systemui.settings.ToggleSeekBar`。源码树里的 `ToggleSeekBar-grid.smali` 是实测通过的 v2 单行 25 格横向长方格版本（每格约 27×18px，左 − 右 + 按钮 36dp、触区 46dp）；自绘、无动画、仅档位变化时刷新。

由于 SystemUI 的 dex 内嵌在 `SystemUI.vdex`，不能只替换 APK。构建/部署链：

1. 从设备取 `SystemUI.vdex`，用 `tools/dequicken.py` 去加速还原原始 dex；
2. baksmali 后替换 `ToggleSeekBar.smali` → smali 重新编译成 `classes.dex`；
3. 打包暂存 APK，在设备上用 `dex2oat` 生成新的 `SystemUI.odex` + `SystemUI.vdex` 并拉回；
4. `tools/ui-odex-patch.py` 将两文件写入 `system.img` 的 ext4 空闲区（原位改块位图、组描述符与 inode）；
5. `tools/build_ui_image.py` 重算 helper 与 `Readom.sh` 中两处系统哈希；
6. `tools/deploy_grid.py` 在 Kindle 原生系统（出现 U 盘）时写回并回读校验。

完整调试记录与前后对比截图见 `docs/04-brightness-grid-log.md`、`screenshots/`。

**未发布的尝试**：12-30 晚间曾改为单行竖长方格，因 smali 修补引发 SystemUI VerifyError 连续崩溃，已回退到上面这份实测通过的版本；相关分析保留在日志里，供以后重开时避坑。
