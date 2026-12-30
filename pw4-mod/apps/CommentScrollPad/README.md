# CommentScrollPad（微信读书评论区滚动按钮）

源码对应真机实测通过的独立普通 APK `org.readom.commentscrollpad`（16,952 B，SHA-256 `f4bab81ade695b80702bbe4ab8349eb604cc7932f712953743469ccb8bc588e6`），成品 APK 附在本仓库 Release 中。

- 通过无障碍服务识别「正文划线点开的评论弹层」，仅在该弹层出现时于右下角显示 ▲/▼ 两个半透明按钮。
- 按钮 frame `[966,1072] × [1049,1253]`（1072×1448 屏幕），评论卡片右缘 911，不遮挡内容。
- 点击注入短距 swipe，只滚动评论区，不承担正文翻页。
- 真机验证：弹层打开显示按钮，点击上下可滚动；正文页不显示；1.2 秒轮询无调试日志。

安装：下载 Release 中的 `CommentScrollPad.apk`，在 Android 中安装后到「设置 → 无障碍」启用「评论区滚动按钮」。
重新构建时注意：云端每次签名会变化，重装前先 `pm uninstall org.readom.commentscrollpad`，否则无障碍服务会被关闭。
