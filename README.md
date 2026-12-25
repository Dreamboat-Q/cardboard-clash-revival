# 纸盒大乱斗：复活（Cardboard Clash Revival）

停服手游《纸盒大乱斗》（`com.netease.zhoff`）的非官方离线保存项目：Windows 上通过桌面启动器 + 雷电模拟器 14 运行离线 Android 客户端，1 名玩家与 23 名电脑对手完成单机吃鸡流程。

> 非官方、非商业粉丝保存项目，与网易及原开发团队无关。本仓库只放离线化说明、构建/启动配置与文档，不包含原版 APK、原版音频/美术资源或成品安装包；成品安装包见 [Releases](https://github.com/Dreamboat-Q/cardboard-clash-revival/releases)（最新 v1.7.1），源码仓库仍不存放原版资源与基线 APK。

## 同类项目参考

- [p3maker/ff7fs-pc](https://github.com/p3maker/ff7fs-pc)：FF7 The First Soldier 离线保存，Android 游戏跑在模拟器里，本地服务端替代官方服务，一键启动器。
- [Cynthia-wlan9509/offline-game-revival](https://github.com/Cynthia-wlan9509/offline-game-revival)：停服手游离线化工具集 / 流程与资料提取。
- [MobileGamesPreservationProject/Unofficial-JPB-Offline-Server-Emulator](https://github.com/MobileGamesPreservationProject/Unofficial-JPB-Offline-Server-Emulator)：手游本地服务端保存项目。

## 当前状态（2026-12-26 · v1.7.1）

- **v1.7.1 下载**：Windows 桌面完整包 [cardboard-clash-1.7.1-desktop.zip](https://github.com/Dreamboat-Q/cardboard-clash-revival/releases/download/v1.7.1/cardboard-clash-1.7.1-desktop.zip)，Android 离线客户端 [cardboard-clash-offline-1.7.1.apk](https://github.com/Dreamboat-Q/cardboard-clash-revival/releases/download/v1.7.1/cardboard-clash-offline-1.7.1.apk)，校验值 [SHA256SUMS-v1.7.1.txt](https://github.com/Dreamboat-Q/cardboard-clash-revival/releases/download/v1.7.1/SHA256SUMS-v1.7.1.txt)。
- **新英雄与图鉴修复**：4 名可选英雄阿拳、小羽、兔兔、糯米，各有独立属性、专属固定被动（拳王体魄 / 微风步伐 / 甜心护佑 / 铜皮铁骨）、头像、选择卡与名牌；修复英雄选择页里被动显示成其他角色被动的问题。英雄选择卡放大到 160×190，名牌 320×112，固定被动徽章 128×128。
- **被动图鉴与统一画风图标**：大厅「武器图鉴」右侧木牌打开被动图鉴；25 个升级被动图标全部重绘为统一的贴纸风圆徽章，和原版图标放在一起不违和；图鉴共 25 个升级被动 + 13 个固定天赋（含 4 个新英雄专属）。图鉴背景改为满屏显示；从人物 / 武器 / 被动图鉴返回大厅后，左上头像、好友、排行和右下开始按钮不再消失。
- **武器图鉴 29 项**：7 个武器家族 × Lv1–Lv3、8 组防具（含 4 件特殊四级防具）、14 项道具，全部有图标与完整属性说明。
- **训练场真实三维模型全部补齐**（此前召唤卡用二维图、新武器/防具复用旧模型的问题已修）：
  - 9 把新武器各有独立可拾取 3D 模型：黑板擦（601–603）、加特林（701–703）、伸缩拳（801–803）。
  - 4 件特殊四级防具各有独立 3D 模型：急救头盔、龟甲背心、百宝背包、火箭战靴。
  - 3 张跟班召唤卡直接使用对应宠物 3D 模型：猫护士、榴莲狗、喇叭鸟。
  - 14 种训练场道具全部可见、互不重复：假酒、放大药剂（紫色魔法帽造型）、缩小药剂（青色钻石造型）、3 张召唤卡、动力鞋、汉堡包、防毒面具、隐身衣、雷达、小炮台、弹射平台、小飞机。
- **AI 拆件组合造型**：用原版人物上可拆的配件混搭出 4 种 AI 专属造型「拟态玩家1–4」（小乖/阿铭身体 + 狗头帽、耳机、背包、小乖配件），每局 23 个电脑对手中各出现 1 个；不占玩家可选英雄图鉴。
- **修复 AI 拾取报错**：新英雄固定被动引用了不存在的 buff，导致部分电脑对手拾取物资时抛 `KeyError`；改用有效 buff 后休闲局实测 0 次报错，电脑对手正常拾取、战斗。
- **保留 v1.7.0 全部内容**：24 人排位 Elo 记分与持久化、段位星级结算、胜利动画 2.5 秒 + 2 秒停顿、霰弹枪首轮当帧出弹、毒圈每轮缩完休整 8 秒、主画面安全区白圈与紫色预告圈、全被动接入、3000 个固定昵称与四档混合难度、伤害统一 ×0.9（空手 ×1.0）、死亡只掉实际持有物、落地持续 WASD、满槽替换主武器、双篮球场训练场与道具原地刷新等。

## 下载

- 最新版：<https://github.com/Dreamboat-Q/cardboard-clash-revival/releases/latest>
- v1.7.1 Windows 桌面完整包（启动器 + 离线客户端 + 说明，约 238 MB）：<https://github.com/Dreamboat-Q/cardboard-clash-revival/releases/download/v1.7.1/cardboard-clash-1.7.1-desktop.zip>
- v1.7.1 Android 离线客户端 APK（276,901,639 字节，约 276 MB，供桌面启动器或雷电模拟器安装）：<https://github.com/Dreamboat-Q/cardboard-clash-revival/releases/download/v1.7.1/cardboard-clash-offline-1.7.1.apk>
- v1.7.1 SHA256 校验值：<https://github.com/Dreamboat-Q/cardboard-clash-revival/releases/download/v1.7.1/SHA256SUMS-v1.7.1.txt>
- 历史版本下载见 [Releases](https://github.com/Dreamboat-Q/cardboard-clash-revival/releases)。每次发布新版本都会同步更新本仓库的 Release 与下载链接。

## 怎么启动

1. 安装雷电模拟器 14（默认路径 `C:\leidian\LDPlayer14`，也可用环境变量 `LDPLAYER_HOME` 指定）。
2. 解压 Windows 桌面完整包到同一文件夹，双击 `CardboardClashDesktop.exe`（不要单独移动 exe 或 APK）。
3. 点 **▶ 开始游戏**，启动器会启动模拟器、校验并安装离线客户端；首次或更新后约 30～50 秒。
4. 进入大厅后在右下模式卡切换 **单人排位 / 休闲匹配 / 训练模式**，点开始匹配。

## 操作

| 动作 | 默认操作 |
| --- | --- |
| 移动 | `W` `A` `S` `D`（按住跳伞、落地后不用松开重按） |
| 瞄准 / 攻击 / 跳伞 | 鼠标移动 / 鼠标左键（跳伞可点屏幕任意位置或空格） |
| 拾取 / 换枪 / 道具 | 靠近自动拾取；武器满槽时点原生“替换”卡（替换主武器、保留副武器）；道具和技能可在雷电模拟器按键设置里绑定 |
| 退出战斗 | 右上齿轮（或小地图旁齿轮）→ 退出战斗 → 确定 |

## 本版核查（v1.7.1）

- **训练场模型**：连续截图确认 14 种道具全部有独立可见模型（猫护士 / 榴莲狗 / 喇叭鸟为真实宠物模型，放大药剂为紫色魔法帽、缩小药剂为青色钻石、假酒为带耳机的造型）；21 件武器与 16 件防具（含 9 把新武器、4 件特殊防具）均为独立 3D 模型，没有重复模型。
- **大厅与图鉴**：重打包后连续打开人物图鉴、武器图鉴、被动图鉴再返回大厅，左上头像、好友、排行与右下开始按钮均保持可见；被动图鉴满屏背景、25 个升级被动图标、被动详情与英雄选择页新 4 英雄卡片/名牌/固定被动均已检查。
- **休闲匹配**：日志确认 23 名电脑对手包含 4 个 AI 组合造型（31–34 号各 1 个），`KeyError` 为 0；电脑对手正常拾取物资、移动与战斗。
- **最终包**：Python 2.7 编译通过，`stable/*.py` 无任何非 ASCII 字节；APK v1/v2/v3 签名验证通过，versionCode `10318`、versionName `1.7`，276,901,639 字节，SHA256 `d2fa575e635fd7fcee48bee14f11d166e4c387d0c47027317f36e10ead483a71`；桌面包 ZIP 249,443,401 字节，SHA256 `e873f10eca32558ce1a67dc9f933207f13842403510e11798c2fa610481c2c52`。

## 本地工程结构

```
handover-20261117/stable/   离线本地逻辑（大厅、图鉴、扩展内容、社区、AI、枪械、物资、缩圈、训练场、桌面输入桥等）
handover-20261117/tools/    UI 图集/图标/徽章/道具文字生成与图集注入脚本
handover-20261117/rebuild.py 替换合并脚本并重签名的构建脚本
desktop/1.7.1/              Windows 交付包 v1.7.1（启动器 exe、APK、热键、README）
launcher-src/               C# 桌面启动器源码
scripts/rebuild.py          构建脚本副本（不含基线 APK / 私钥 / 原版资源）
```

## 已知事项

- 目前仍由雷电模拟器 14 承载 Android 客户端，尚未重写为独立 PC 引擎。
- 帧率实测多在 47～67 帧波动，缩圈切换和多人混战瞬间仍可能短暂掉帧，后续版本继续优化。
- 开始匹配按钮下方纸箱上的印刷图案是原版大厅贴图，不是本版新增。
- 新英雄是 4 名（阿拳、小羽、兔兔、糯米）；AI 组合造型「拟态玩家1–4」为电脑对手专属，不占玩家可选英雄。
- 音效资源齐全、事件名已修正，但未逐项人工听辨全部武器/道具/设施音效。
- 新英雄、新武器、四级防具、召唤卡与排位星数均为本地离线实现，不等同于原版停服前的线上数值。
- 原始服务端、官方账号、云存档和联网功能未恢复。

## 版权

仅用于学习、研究与游戏保存；原游戏素材、商标与角色版权归原权利人所有。