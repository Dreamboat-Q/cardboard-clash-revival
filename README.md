# 纸盒大乱斗：复活（Cardboard Clash Revival）

停服手游《纸盒大乱斗》（`com.netease.zhoff`）的非官方离线保存项目：Windows 上通过桌面启动器 + 雷电模拟器 14 运行离线 Android 客户端，1 名玩家与 23 名电脑对手完成单机吃鸡流程。

> 非官方、非商业粉丝保存项目，与网易及原开发团队无关。本仓库只放离线化说明、构建/启动配置与文档，不包含原版 APK、原版音频/美术资源或成品安装包；成品安装包见 [Releases](https://github.com/Dreamboat-Q/cardboard-clash-revival/releases)（最新 v1.7.0），源码仓库仍不存放原版资源与基线 APK。

## 同类项目参考

- [p3maker/ff7fs-pc](https://github.com/p3maker/ff7fs-pc)：FF7 The First Soldier 离线保存，Android 游戏跑在模拟器里，本地服务端替代官方服务，一键启动器。
- [Cynthia-wlan9509/offline-game-revival](https://github.com/Cynthia-wlan9509/offline-game-revival)：停服手游离线化工具集 / 流程与资料提取。
- [MobileGamesPreservationProject/Unofficial-JPB-Offline-Server-Emulator](https://github.com/MobileGamesPreservationProject/Unofficial-JPB-Offline-Server-Emulator)：手游本地服务端保存项目。

## 当前状态（2026-12-25 · v1.7.0）

- **v1.7.0 下载**：Windows 桌面完整包 [cardboard-clash-1.7.0-desktop.zip](https://github.com/Dreamboat-Q/cardboard-clash-revival/releases/download/v1.7.0/cardboard-clash-1.7.0-desktop.zip)，Android 离线客户端 [cardboard-clash-offline-1.7.0.apk](https://github.com/Dreamboat-Q/cardboard-clash-revival/releases/download/v1.7.0/cardboard-clash-offline-1.7.0.apk)，校验值 [SHA256SUMS-v1.7.0.txt](https://github.com/Dreamboat-Q/cardboard-clash-revival/releases/download/v1.7.0/SHA256SUMS-v1.7.0.txt)。
- **新增被动图鉴**：大厅「武器图鉴」右侧木牌打开，与武器图鉴同样的选择式卡片交互，包含 25 个可叠被动 + 9 个固定天赋；可查看名称、图标、效果说明、叠加上限与实战提示。
- **新增 3 个升级被动（29–31）**：「连杀狂潮」每次击杀本局伤害 +8%，最多 3 层（+24%）；「钢铁体魄」每层最大生命 +15，最多 3 层（+45）；「道具大师」每次使用主动道具回复 6% 最大生命，最多 3 层。所有可控角色的升级三选一池均已加入这 3 个新被动。
- **彻底删除伪装道具/机制**：图鉴、掉落、训练场、AI 道具白名单与相关代码入口全部移除；变大、变小道具继续保留。
- **新增 5 名可选英雄**：阿铭（耳机造型）、阿拳、小羽、风铃、小焰，使用原版未启用模型与对应头像，各自拥有独立基础属性、固定天赋和完整被动池；英雄选择页置顶排列并默认解锁。
- **新增 9 把武器（3 个家族，各 Lv1–Lv3）**：
  - **黑板擦** 601–603：大扇区近战挥击，范围约 ±75°，伤害为同阶平底锅 115%，射程 4.9 米。
  - **加特林** 701–703：快速直线弹道，连续命中叠加过热度，每层伤害 +6%，最多 3 层；停火超过 2.5 秒清零。
  - **伸缩拳** 801–803：超远直线冲拳，射程 8.5 米、扇区约 ±24°，伤害为同阶平底锅 92%。
- **新增 4 件特殊四级防具**：急救头盔（最大生命 +60）、龟甲背心（减伤 30%，额外最大生命 +20）、百宝背包（道具栏 +4）、火箭战靴（移速 +30%，额外基础移速 +0.35）；拾取自动替换同部位 1–3 级防具。
- **新增 3 张跟班召唤卡**：猫护士召唤卡、榴莲狗召唤卡、喇叭鸟召唤卡；使用后召唤对应跟班跟随本局，重复使用改为回复 15% 最大生命。3 种跟班同时接入对应跟班被动，并修复电脑触发跟班被动时把技能编号当跟班编号导致 KeyError 的问题。
- **训练场双篮球场重排**：主篮球场放木桩、武器与防具；道具整体挪到旁边另一块完整篮球场，中央过道和同类间距拉开。消耗品用完后约 0.3 秒原位重生，走开再回来可反复拾取；左侧伤害统计面板缩小，尽量不遮挡视野。
- **图鉴与界面同步**：武器图鉴扩展到 29 项（武器 7 组、防具 8 组、道具 14 项），新武器、新防具、召唤卡都有独立图标与完整属性说明；召唤卡、抗毒等主动道具都有文字标签；排位段位文案改为「青铜V · 1星」格式，避免误读成「青铜51星」。
- **保留 v1.6.0 全部内容**：24 人排位 Elo 记分与持久化、段位星级结算、胜利动画 2.5 秒 + 2 秒停顿、霰弹枪首轮当帧出弹、毒圈每轮缩完休整 8 秒、主画面安全区白圈与紫色预告圈、3000 个固定昵称与四档混合难度、伤害统一 ×0.9（空手 ×1.0）、死亡只掉实际持有物、落地持续 WASD、满槽替换主武器、双篮球场训练场与道具原地刷新等。

## 下载

- 最新版：<https://github.com/Dreamboat-Q/cardboard-clash-revival/releases/latest>
- v1.7.0 Windows 桌面完整包（启动器 + 离线客户端 + 说明，约 237 MB）：<https://github.com/Dreamboat-Q/cardboard-clash-revival/releases/download/v1.7.0/cardboard-clash-1.7.0-desktop.zip>
- v1.7.0 Android 离线客户端 APK（276 MB，供桌面启动器或雷电模拟器安装）：<https://github.com/Dreamboat-Q/cardboard-clash-revival/releases/download/v1.7.0/cardboard-clash-offline-1.7.0.apk>
- v1.7.0 SHA256 校验值：<https://github.com/Dreamboat-Q/cardboard-clash-revival/releases/download/v1.7.0/SHA256SUMS-v1.7.0.txt>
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

## 本版核查（v1.7.0）

- **英雄选择**：5 名新英雄在英雄选择页置顶且显示“选定”而非锁定；选择后大厅正确加载新模型（实测阿铭耳机造型）。
- **被动/武器图鉴**：被动图鉴显示 25 项可叠被动与 9 项固定天赋，新被动「连杀狂潮」等卡片可打开；武器图鉴显示 29 项，新武器、四级防具、召唤卡图标与详情正常，道具栏不再有伪装。
- **训练场**：日志确认 51 件物资生成（21 武器 + 16 防具 + 14 道具），道具位于另一块球场（x=50.5/54.5/58.5，z=-58.7…-46.3），木桩 4 个；消耗品原地重生且离开后可重复拾取；左侧面板已缩小。训练场完整流程已由本地训练脚本回归验证。
- **24 人休闲局**：两局自动挂机回归，第二局日志 Traceback 0；AI 实际拾取并使用了新武器 601/701/702/801/802，`LOCAL GUN FIRED/HIT` 记录到 701、702、801 命中；新召唤卡/新防具参与地图刷新；升级三选一正常触发，无 KeyError。
- **最终包**：Python 2.7 编译通过；APK v1/v2/v3 签名验证通过，versionCode 10317、versionName 1.7，276,311,815 字节，SHA256 `381cdc06f2b01e8bab7623e33d682f8d256c65554351b1f356b9003ea5cbabc6`；桌面包 ZIP 248,893,167 字节，SHA256 `fce2842e82f03a91c4e26eb1e570f250222f81a9ff992ff627a03f94a4a2e65e`。

## 本地工程结构

```
handover-20261117/stable/   离线本地逻辑（大厅、图鉴、扩展内容、社区、AI、枪械、物资、缩圈、训练场、桌面输入桥等）
handover-20261117/tools/    UI 图集/图标/徽章/道具文字生成与图集注入脚本
handover-20261117/rebuild.py 替换合并脚本并重签名的构建脚本
desktop/1.7/                Windows 交付包 v1.7.0（启动器 exe、APK、热键、README）
launcher-src/               C# 桌面启动器源码
scripts/rebuild.py          构建脚本副本（不含基线 APK / 私钥 / 原版资源）
```

## 已知事项

- 目前仍由雷电模拟器 14 承载 Android 客户端，尚未重写为独立 PC 引擎。
- 帧率实测多在 47～67 帧波动，缩圈切换和多人混战瞬间仍可能短暂掉帧，后续版本继续优化。
- 新英雄造型复用原版未启用模型，部分头像与旧英雄风格接近。
- 音效资源齐全、事件名已修正，但未逐项人工听辨全部武器/道具/设施音效。
- 新英雄、新武器、四级防具、召唤卡与排位星数均为本地离线实现，不等同于原版停服前的线上数值。
- 原始服务端、官方账号、云存档和联网功能未恢复。

## 版权

仅用于学习、研究与游戏保存；原游戏素材、商标与角色版权归原权利人所有。