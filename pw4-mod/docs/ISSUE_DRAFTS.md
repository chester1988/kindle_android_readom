# 提给原作者的 Issue 文案（可直接复制）

仓库：https://github.com/zmnqaz/kindle_android_readom
建议**一个 Issue 只发一件事**，按 01 → 02 → 03 顺序发，先发 01（只改 1 行，最容易被合并）。
发的时候把对应的 `.patch` 文件拖进输入框当附件即可。

---

## Issue 01：亮度最低档真正关闭前光

**标题**（复制这一行）：
```
PW4: 允许亮度滑杆最低档真正关闭前光（config_screenBrightnessSettingMinimum 1→0）
```

**正文**（复制以下全部）：
```
设备：Kindle Paperwhite 4（第十代，2018），原厂固件 5.18.1.1.1，Readom v1.0.3。

现象：进入 Android 后，把亮度滑杆拉到最左仍是最微弱亮度（LED 未断电），无法在亮屏状态下完全关闭前光；只有按电源键熄屏才全灭。

原因：framework 资源 `device/amazon/pw3/overlay/frameworks/base/core/res/res/values/config.xml:32` 把 `config_screenBrightnessSettingMinimum` 设为 1，UI 滑杆到不了 0，最左档写入 brightness=1，经 `lights.c` 映射到 PW4 前光表首项 1（微亮）。而 HAL 本身已支持 0：`device/amazon/pw3/lights/lights.c:110` `if (!brightness) return 0;` 会把 LED 输出置 0。

改动：仅把该下限由 1 改为 0（全局唯一定义）。25 档数量不变，第 1 档起仍是原厂亮度表；滑杆最左 = brightness 0 = 前光全灭。

补丁见附件 `01-frontlight-off-at-zero.patch`。

验证状态：已做静态源码核对；无 Apple Silicon Mac 构建环境，**尚未编译、未真机验证**。
```

---

## Issue 02：合盖休眠 / 开盖唤醒

**标题**（复制这一行）：
```
PW4: 启用 rex_hall 的 HALL_INPUT_EVENT 恢复合盖休眠与开盖唤醒
```

**正文**（复制以下全部）：
```
设备：Kindle Paperwhite 4（第十代，2018），原厂固件 5.18.1.1.1，Readom v1.0.3。

现象：进入 Android 后，磁吸盖合上不休眠、打开不唤醒，只能用电源键。

原因：PW4 的 Hall 驱动 `drivers/char/rex_hall.c:62` 显式 `#undef HALL_INPUT_EVENT`，只发 Lab126 私有 uevent（HALLSENSOR=closed/opened）与 sysfs，不注册 input 设备、不上报 `EV_SW/SW_LID`；而 AOSP 8.1 的 `config_lidControlsSleep=true`（PW4 继承自 PW3）只监听 `SW_LID`。这对应 `device/amazon/pw4/porting/phase0.md:87,134` 标记为「重写」未完成的部分。

调研结果：驱动里 `HALL_INPUT_EVENT` 分支的代码已经完整——probe 注册 EV_SW/SW_LID input 设备，`hall_detwq_handler` 调用 `input_report_switch(input, SW_LID, drv->hall_event)`（1=合盖，0=开盖）；`enable_irq_wake`、`IRQF_EARLY_RESUME`、`rex_hall_suspend` 均已在位。原厂内核配置 `CONFIG_INPUT=y`、`CONFIG_INPUT_EVDEV=y`（`porting/data/stock-kernel-config.txt:1614,1628`）；DT `imx6sll-rex.dts:49-53` 的 `amzn,rex_hall` 节点 `hall_int_n=<&gpio4 23 0>` 有效。

改动：把 `#undef HALL_INPUT_EVENT` 改为 `#define HALL_INPUT_EVENT`，仅 1 行，无需改 DT 或 framework。补丁 `device/amazon/pw4/porting/kernel/patches/0038-PW4-Android-rex_hall-report-SW_LID-for-cover.patch`（见附件 `02-rex-hall-SW_LID.patch`），基于亚马逊官方 GPL 包 `Kindle_src_5.18.1.1.1_4769680023.tar.gz` 内 `linux-4.1.15.tar.gz` 的原文件，`patch -p1 --dry-run` 通过。

已知未处理：原厂错误路径用 `pdata->hall_irq`（DT 启动时 pdata 为 NULL）及 `input_unregister_device` + `input_free_device` 双重释放，仅在 probe 失败时触发，未在本补丁中扩大改动。

验证状态：静态源码核对 + patch dry-run 通过；**尚未编译、未真机验证**，深度休眠（M/F mix）下 GPIO4-23 唤醒掩码仍需真机确认。
```

---

## Issue 03：微信读书评论区虚拟上下滚动按钮

**标题**（复制这一行）：
```
PW4: 新增 CommentScrollPad，在微信读书评论区提供右下角上下滚动按钮
```

**正文**（复制以下全部）：
```
设备：Kindle Paperwhite 4（第十代，2018），原厂固件 5.18.1.1.1，Readom v1.0.3。
目标应用：com.tencent.weread.eink（微信读书墨水屏版 2.1.2，系统内置 WeReadInstaller 安装）。

现象：阅读时点划线内容会弹出多条评论卡片浮层，上下移动必须按屏幕滑动；墨水屏刷新慢，很容易误触点进某条评论。

诉求与方案：新增系统级 priv-app `CommentScrollPad`（平台签名，不改微信读书 App）：
- 通过无障碍服务识别评论区浮层，仅评论区出现；
- 右下角显示两个半透明上/下按钮，点击向当前前台窗口注入短距 swipe，只滚动评论区、不承担正文翻页；
- 通过 `pw3.mk` 加入 PRODUCT_PACKAGES，并在 SettingsProvider `defaults.xml` 预置启用无障碍服务（自建 ROM 无需用户手动开启）。

补丁见附件 `03-comment-scroll-pad.patch`（8 个文件，+324 行，含 6 个新文件与 2 处接入）。

待调参 / 待确认：评论区浮层的无障碍节点特征与可滚动容器需真机 `uiautomator dump` 锁定；swipe 起点/距离/时长、按钮尺寸与透明度需在墨水屏上实测；注入事件在 Readom 输入栈上的实际效果也未验证。

验证状态：代码已落盘、patch 格式经 `git apply --stat` 校验；**尚未编译、未真机验证**。
```
