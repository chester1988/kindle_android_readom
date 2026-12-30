# 项目 04：亮度滑杆改方格条（KPW4 / Readom）

状态：开发中（新 SystemUI 已编译，待设备 dex2oat + 部署 + 前后截图）

## 需求
- 下拉面板 + 设置→亮度弹窗 的滑动杆改为方格条（两处共用 `ToggleSeekBar`，改一处同步生效）
- 按实际档位：滑杆 max=25（0..25 共 26 个停靠位 = 原 Kindle 25 档 + max 位）→ 画 25 格
  - 进度 0 = 全空心，进度 25 = 全实心，中间逐格填实
- 最左 − 按钮，最右 + 按钮，稍大便于按；触区为整高、宽约 46dp
- −/+ 不做长按连发；单击/抬起在同按钮内 = ±1 档；点方格或拖动直接选档
- 不增加耗电、不卡顿（自绘，无动画，仅在档位变化时 invalidate/下发亮度）

## 技术方案
- 原生改 `SystemUI.apk` 内 `com.android.systemui.settings.ToggleSeekBar`：重写 onDraw / onTouchEvent，
  通过反射读回父类私有 `mOnSeekBarChangeListener` 复用既有回调链（BrightnessController）
- SystemUI.apk 本身不含 classes.dex，dex 内嵌于 `SystemUI.vdex`
  → 需在设备上用 dex2oat 由新 dex 重新生成匹配的 `SystemUI.odex` + `SystemUI.vdex`
  → 用 `fork-build-kit/ui-odex-patch.py` 将两文件迁入 system.img 的 group1 空闲区
     （改块位图 / 组描述符 CRC16 / 超级块空闲数 / inode size、blocks、extent）
- 设备 dex2oat 参数（照搬原 odex cmdline）：
  `--dex-location=/system/priv-app/SystemUI/SystemUI.apk --instruction-set=arm
   --instruction-set-variant=cortex-a9 --instruction-set-features=default
   --compiler-filter=speed --compile-pic --no-inline-from=core-oj.jar --force-determinism
   --no-generate-debug-info --generate-build-id --abort-on-hard-verifier-error`

## 产物与基线
- 基线镜像：`fork-build-kit/work/system.before-ui.img`
  SHA256 `1491ef75d33d3bb2d8a305700a7dba47c79512839b9aa7d483a9d204ef2591d0`
- 新 dex：`fork-build-kit/work/smali-out2/classes.dex`（5,239,036 B，dex 035）
- 暂存 APK：`fork-build-kit/work/ui-work/SystemUI-stage.apk`
  （4,260,601 B，SHA256 `b0ab7193cad43c4c0878624c1efa1ab0e7abc27663417361b2a0ebba09de894c`）
- 镜像补丁脚本：`fork-build-kit/ui-odex-patch.py`（已用原 odex/vdex 回灌自检 `IMAGE_OK`）

## 修订记录
- inode 写入 60 B 撑破 48 B 槽 → 镜像多 24 B；改为 `raw[0x28:0x64] = ib(60B)` 并校验镜像长度不变
- `initPaints` 判空写反（`if-nez` → `if-eqz`）
- `zoneForX` 左右/中间判定写反 → 修正为 `< boundL → −`，`> boundR → +`，否则 0
- `onTouchEvent` UP 分支 `if-eq` → `if-ne`（原来单击按钮不生效）
- 方格高度 15dp → `min(9dp, 0.6×格宽)`，保证窄宽度下仍为横向长方格
- 按钮尺寸 cap 到 `0.8×zoneW`（原 34dp 半宽会超出 46dp 触区并被裁切）

## 待办
1. 插线后先截「旧版」全屏截图：下拉面板滑杆 + 百分比、设置→亮度弹窗 + 百分比 → `docs/screenshots/before-*`
2. 设备 dex2oat 生成新 odex/vdex → 拉回
3. `ui-odex-patch.py` 生成 `work/system-ui.img`
4. 更新 Readom.sh / helper 哈希链（参考 `build_patched_image.py`）并部署
5. 截图「新版」全屏：两处界面 → `docs/screenshots/after-*`
6. 归档 `github-submit/04-brightness-grid.patch`（或等价说明）
7. 最终：剪视频（保留前后对比截图），发布 B站 / 小红书 / 抖音

## 部署进度（12-30）
- 旧版截图已拍：`work/shots-before/{01-dropdown-old,01b-qspanel-old,01c-qs-old,02-display-list-old,03-settings-dialog-old}.png`
- 新 dex 重编（改为「从 vdex 去加速取出原始 dex → 重新 smali」避免 disallowed odex opcode）：
  `work/smali-out3/classes.dex` 5,241,304 B；`ui-work/SystemUI-stage.apk` 4,261,063 B
  SHA `7b6be6ddd8643e546cb7bedb333cb385fd53baf2f2403eb4b31248c3c7313965`
- 设备 dex2oat 成功：`ui-work/oat/SystemUI.odex` 9,294,304 B、`SystemUI.vdex` 5,298,420 B
- 新镜像 `work/system-ui.img` SHA `c6597f79967e0a34ade44fc8f664586c4043c00fbb2eaeaa8c09b8ed373fea00`
  （`ui-odex-patch.py` 自检 `IMAGE_OK`，恰好 3564 块，空闲数不变）
- 新链产物：`work/helpers-ui.bin` SHA `66e06e17…`、`work/Readom-ui.sh` 16,832,714 B
  SHA `d084554976a27c83b194fde74cf51ef6bee7dd10c20d43ec29dbd3bce409d811`、`work/state-ui.txt`
- 部署脚本 `fork-build-kit/deploy_ui.py` 已备好（需 G: 盘，即 Kindle 原生系统 USB 存储模式）

## 真机验证（12-30 07:23 起，第二轮部署）
- 部署：`G:/android/system.img`=`2de946a2e5f2a9363f218c4c5bc1c96ec6c365dc97173eab756176bf15859b13`，
  `Readom.sh`=`29bd7334da909fe83501728103004b988a3b3f7eb66c65616a1545d1e9b7b0f3`（基于合盖修复内核），上一版备份 `backup/kindle-ui-v1/`
- 真机逐项通过：
  - 下拉/快捷面板：25 格横向长方格 + 左 − 右 + 圆角按钮；`settings get system screen_brightness` 0↔255 对应 0↔25 格
  - − 一次：122→133 变格 +1 / 133→122 变格 −1；+ 长按 3 秒仅 +1 次（不连发）
  - 点方格：点第 13 格 → 133（13 格实心）；点第 1 格 → 10；拖到最右 → 255 全实心；− 到 0 → 全空心、屏幕全灭
  - 设置 → 显示 → 亮度弹窗：同样方格条与 −/+，0%/92%/100% 与格数一致
- 截图已归档：`docs/screenshots/04-before-{dropdown,settings-dialog}.png`、`04-after-qspanel-{0,mid,full}.png`、`04-after-dialog-{0,mid}.png`
- 结论：功能验证通过，交用户日常试用；待观察拖动流畅度与耗电。

## v3 方格加大（12-30 07:40 离线改好，等设备回来走部署）
- 需求：弹窗 25 格过小；两处都加大方格，横竖皆可，排版好看实用。
- 方案（`patch_v3_grid.py`）：自适应布局。`cw1 < 11dp` 时改用两行：`cols=ceil(n/2)`（25→13+12，次行水平居中），否则单行。
  - 下拉面板：单行 25 格，格 27×27px（原 27×18，加高成方形）
  - 设置弹窗：两行 13/12，格 ≈31.7×31.7px（原 ≈14×18），格区总高 ≈67px 垂直居中
  - 新增字段 `mRows/mCols/mOff2/mCellH/mRowPitch`；`updateFromX(F,F)` 增加 y（>mCy 为下行），点/拖映射按行列计算
- 产物：`smali-out6/classes.dex` 5,241,756 B sha `ade54217…`；`ui-work/SystemUI-stage.apk` 4,261,345 B sha `4b0377e2…`
- 待设备：push → dex2oat → pull → `ui-odex-patch.py` → `build_ui_image.py` → 切原生系统 `deploy_ui.py` → 真机验证两处

## 回退到 v2（12-30 19:30）
- 晚间单行竖长方格版本连续三次 SystemUI 崩溃（VerifyError：先 FileProvider.<clinit>，后 KeyguardViewMediator.<clinit>；根因是对脏 smali 树做修补，末尾 nop / addFlags 调用被破坏），用户要求回退到 17:59 之前早上验证通过的版本。
- 目标：v2（07:13 部署，横向长方格 27×18，07:23 真机逐项通过）。备份 `backup/kindle-ui-v2/`：system.img `2de946a2…`、Readom.sh `29bd7334…`、state 一致。
- `fork-build-kit/rollback_ui_v2.py` 写回 G 盘并回读校验全部 OK（141s），`ROLLBACK_OK`。
- 待用户启动 Readom 确认无崩溃、方格条恢复。
- 19:44 回退验收通过：Readom 1.0.0 启动后 crash buffer 为空、SystemUI pid 331 存活；下拉面板恢复 v2 横向长方格（9 格实心对应 brightness 92），截图 `docs/screenshots/04-rollback-qspanel.png`。
