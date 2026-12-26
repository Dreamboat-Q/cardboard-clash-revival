# 纸盒大乱斗：复活（Cardboard Clash Revival）

停服手游《纸盒大乱斗》（`com.netease.zhoff`）的非官方离线保存项目：Windows 上通过桌面启动器 + 雷电模拟器 14 运行离线 Android 客户端，1 名玩家与 23 名电脑对手完成单机吃鸡流程。

> 非官方、非商业粉丝保存项目，与网易及原开发团队无关。本仓库只放离线化说明、构建/启动配置与文档，不包含原版 APK、原版音频/美术资源或成品安装包；成品安装包见 [Releases](https://github.com/Dreamboat-Q/cardboard-clash-revival/releases)（最新 v1.7.2），源码仓库仍不存放原版资源与基线 APK。

## 封存状态（2026-12-26）

- **v1.7.2 为本项目最终封存版**。本地工程、雷电模拟器、Android SDK 与临时目录已全部清理；以后想玩请直接从 [Release v1.7.2](https://github.com/Dreamboat-Q/cardboard-clash-revival/releases/tag/v1.7.2) 下载。
- 完整可恢复归档（全部源码、工具、反编译工作区、构建基线 APK、原版参考客户端、签名密钥、日志与测试证据）保存在私有归档仓库 `Dreamboat-Q/cardboard-clash-revival-archive` 的 Release `archive-v1.7.2`，后续需要继续修改时从该归档下载恢复即可。
- 本公开仓库只保留说明、更新记录、启动器相关配置与公开成品 Release；原始客户端与素材未取得公开再发行许可，不放入公开仓库。

## 同类项目参考

- [p3maker/ff7fs-pc](https://github.com/p3maker/ff7fs-pc)：FF7 The First Soldier 离线保存，Android 游戏跑在模拟器里，本地服务端替代官方服务，一键启动器。
- [Cynthia-wlan9509/offline-game-revival](https://github.com/Cynthia-wlan9509/offline-game-revival)：停服手游离线化工具集 / 流程与资料提取。
- [MobileGamesPreservationProject/Unofficial-JPB-Offline-Server-Emulator](https://github.com/MobileGamesPreservationProject/Unofficial-JPB-Offline-Server-Emulator)：手游本地服务端保存项目。

## 当前状态（2026-12-26 · v1.7.2 · 已封存）

- **v1.7.2 下载**：Windows 桌面完整包 [cardboard-clash-1.7.2-desktop.zip](https://github.com/Dreamboat-Q/cardboard-clash-revival/releases/download/v1.7.2/cardboard-clash-1.7.2-desktop.zip)，Android 离线客户端 [cardboard-clash-offline-1.7.2.apk](https://github.com/Dreamboat-Q/cardboard-clash-revival/releases/download/v1.7.2/cardboard-clash-offline-1.7.2.apk)，校验值 [SHA256SUMS-v1.7.2.txt](https://github.com/Dreamboat-Q/cardboard-clash-revival/releases/download/v1.7.2/SHA256SUMS-v1.7.2.txt)。
- **图鉴图标全部补齐**：被动图鉴 25 个升级被动 + 13 个角色固定天赋全部有统一贴纸风圆章图标；武器图鉴中加特林、黑板擦、伸缩拳、歪脖子树、街角路灯改用 3D 物件图标，4 件四级特殊防具和 3 张跟班召唤卡同样使用 3D 模型观感图标；新武器图标不再借用平底锅等旧图。
- **新武器机制实装**：
  - 加特林：按住攻击键站定连射，约 2.6 秒内射速逐步加快、伤害由低到高；移动、松手或体力耗尽自动停转。
  - 伸缩拳：不再套用平底锅扇形范围，改为向前弹出一条直线拳臂（最远 12 米）并造成直线命中；拾取模型改用原始橙色弹簧拳套。
  - 黑板擦：近战扇形 4.9 米、±75°。
  - 歪脖子树：近处伤害低、越远到树尖越高（0.5～1.0 倍）；主目标命中后 2.2 米内飞叶溅射最多 2 个目标（50%）。
  - 街角路灯：命中标记目标 3 秒，被标记目标后续受伤提高 15%。
- **训练场与物资**：训练场新增 5 组新武器（黑板擦、加特林、伸缩拳、歪脖子树、街角路灯各 3 级，共 15 件）；4 件特殊防具单独一行放在玩家正前方；物资刷新对全部新武器、4 级防具、3 张召唤卡做保底展示并提高权重。
- **等级上限 6 → 8**：新增 Lv7、Lv8，死亡掉落经验沿用原版曲线延伸到 8 级；底部被动栏由 5 格扩到 7 格（加固定天赋共 8 格）。
- **4 名新英雄平衡**：阿拳 105 血 / 23 攻 / 4.6 速，固定被动「拳王体魄」近战武器伤害 +8%；小羽 90 / 22.5 / 4.85，固定被动「微风步伐」命中后 2 秒移速 +10%；兔兔 102 / 22.0 / 4.6，固定被动「甜心护佑」吃汉堡包立刻额外回 8 血；糯米 100 / 24.0 / 4.5，固定被动「铜皮铁骨」生命低于 50% 时受伤 -8%。去掉了与基础属性条重复的加最大生命、开局移速等超模设计。
- **保留 v1.7.1 全部内容**：4 名可选英雄、被动图鉴满屏背景、AI 拆件组合造型「拟态玩家1–4」、14 种训练场道具模型等。
- **保留 v1.7.0 全部内容**：24 人排位 Elo 记分与持久化、段位星级结算、胜利动画 2.5 秒 + 2 秒停顿、霰弹枪首轮当帧出弹、毒圈每轮缩完休整 8 秒、主画面安全区白圈与紫色预告圈、全被动接入、3000 个固定昵称与四档混合难度、伤害统一 ×0.9（空手 ×1.0）、死亡只掉实际持有物、落地持续 WASD、满槽替换主武器、双篮球场训练场与道具原地刷新等。

## 下载

- 最新版：<https://github.com/Dreamboat-Q/cardboard-clash-revival/releases/latest>
- v1.7.2 Windows 桌面完整包（启动器 + 离线客户端 + 说明，约 239 MB）：<https://github.com/Dreamboat-Q/cardboard-clash-revival/releases/download/v1.7.2/cardboard-clash-1.7.2-desktop.zip>
- v1.7.2 Android 离线客户端 APK（277,262,087 字节，约 276 MB，供桌面启动器或雷电模拟器安装）：<https://github.com/Dreamboat-Q/cardboard-clash-revival/releases/download/v1.7.2/cardboard-clash-offline-1.7.2.apk>
- v1.7.2 SHA256 校验值：<https://github.com/Dreamboat-Q/cardboard-clash-revival/releases/download/v1.7.2/SHA256SUMS-v1.7.2.txt>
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
| 瞄准 / 攻击 / 跳伞 | 鼠标移动 / 鼠标左键（跳伞可点屏幕任意位置或空格）；加特林需按住左键保持站立 |
| 拾取 / 换枪 / 道具 | 靠近自动拾取；武器满槽时点原生“替换”卡（替换主武器、保留副武器）；道具和技能可在雷电模拟器按键设置里绑定 |
| 退出战斗 | 右上齿轮（或小地图旁齿轮）→ 退出战斗 → 确定 |

## 本版核查（v1.7.2）

- **图鉴**：被动图鉴 25 项升级被动、13 项角色天赋图标全部显示；武器图鉴 9 武器 / 8 防具 / 14 道具全部显示，加特林、黑板擦、伸缩拳、歪脖子树、街角路灯、4 件特殊防具、3 张召唤卡均为 3D 图标，伸缩拳不再显示平底锅。
- **训练场**：面板连续点击升级从 Lv1 到 Lv8，显示“已满级 Lv8”，底部出现 7 个被动槽；日志有 `LOCAL PASSIVE BAR SEVEN READY 7`、`LOCAL GATLING INPUT HOOKS READY`、`LOCAL TRAINING GEAR READY 57 DUMMIES 4`；新武器、缩放后的小圣诞树/路灯、4 件特殊防具均可见。
- **最终包**：Python 2.7 编译通过，APK v1/v2/v3 签名验证通过，versionCode `10319`、versionName `1.8`，277,262,087 字节，SHA256 `ac1bd6263c10cfd0b42de450a4b080e38fd112ab6e692ad3e9b1d6bcffd62bad`；桌面包 ZIP 250,963,739 字节，SHA256 `2cc7a8bf83cc3a7083746e460cbfe117d5851a6025c9fa030567551e6e18b2e3`。

## 已知事项

- 目前仍由雷电模拟器 14 承载 Android 客户端，尚未重写为独立 PC 引擎。
- 帧率实测多在 47～67 帧波动，缩圈切换和多人混战瞬间仍可能短暂掉帧，后续版本继续优化。
- 开始匹配按钮下方纸箱上的印刷图案是原版大厅贴图，不是本版新增。
- 环境武器「歪脖子树」实机模型取自原版圣诞树缩放到 0.26 倍；「街角路灯」取自原版水泥路灯杆缩放到 0.22 倍。
- 4 件四级特殊防具的拾取模型复用三级防具同款拾取网格（靠名称、图标和属性区分）。
- 新英雄、新武器、四级防具、召唤卡与排位星数均为本地离线实现，不等同于原版停服前的线上数值。
- 原始服务端、官方账号、云存档和联网功能未恢复。

## 本地工程结构

```
handover-20261117/stable/   离线本地逻辑（大厅、图鉴、扩展内容、社区、AI、枪械、物资、缩圈、训练场、桌面输入桥等）
handover-20261117/tools/    UI 图集/图标/徽章/道具文字生成与图集注入脚本
handover-20261117/rebuild.py 替换合并脚本并重签名的构建脚本
desktop/1.7.2/              Windows 交付包 v1.7.2（启动器 exe、APK、热键、README）
launcher-src/               C# 桌面启动器源码
scripts/rebuild.py          构建脚本副本（不含基线 APK / 私钥 / 原版资源）
```

## 版权

仅用于学习、研究与游戏保存；原游戏素材、商标与角色版权归原权利人所有。