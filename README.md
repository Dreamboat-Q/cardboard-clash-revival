# 纸盒大乱斗：复活（Cardboard Clash Revival）

停服手游《纸盒大乱斗》（`com.netease.zhoff`）的非官方离线保存项目：Windows 上通过桌面启动器 + 雷电模拟器 14 运行离线 Android 客户端，1 名玩家与 23 名电脑对手完成单机吃鸡流程。

> 非官方、非商业粉丝保存项目，与网易及原开发团队无关。本仓库只放离线化说明、构建/启动配置与文档，不包含原版 APK、原版音频/美术资源或成品安装包；成品安装包见 [Releases](https://github.com/Dreamboat-Q/cardboard-clash-revival/releases)（最新 v1.2.0），源码仓库仍不存放原版资源与基线 APK。

## 同类项目参考

- [p3maker/ff7fs-pc](https://github.com/p3maker/ff7fs-pc)：FF7 The First Soldier 离线保存，Android 游戏跑在模拟器里，本地服务端替代官方服务，一键启动器。
- [Cynthia-wlan9509/offline-game-revival](https://github.com/Cynthia-wlan9509/offline-game-revival)：停服手游离线化工具集 / 流程与资料提取。
- [MobileGamesPreservationProject/Unofficial-JPB-Offline-Server-Emulator](https://github.com/MobileGamesPreservationProject/Unofficial-JPB-Offline-Server-Emulator)：手游本地服务端保存项目。

## 当前状态（2026-12-25 · v1.2.0）

- **v1.2.0 下载**：Windows 桌面完整包 [cardboard-clash-1.2.0-desktop.zip](https://github.com/Dreamboat-Q/cardboard-clash-revival/releases/download/v1.2.0/cardboard-clash-1.2.0-desktop.zip)，Android 离线客户端 [cardboard-clash-offline-1.2.0.apk](https://github.com/Dreamboat-Q/cardboard-clash-revival/releases/download/v1.2.0/cardboard-clash-offline-1.2.0.apk)。
- **训练场（v1.2.0）**：右下模式卡三选之一，单人进入。用满并排两块篮球场：主球场 4 个分级木桩 + 12 武器 + 12 防具，右球场 3×4 摊开 12 种道具；木桩头顶实时扣血、面板统计总伤害 / 秒伤；升级 / 重置 / 无限体力按钮齐全；消耗道具捡后原地刷新，走开一步回来可反复拾取。
- **武器拾取规则（v1.2.0）**：空手自动装备主栏；一把时新武器自动进副栏不切枪；两把都满不再自动换，点原生拾取卡确认只替换副武器；同系列同 / 低等级不弹替换提示。
- **体验修复（v1.2.0）**：毒圈边界与倒计时横幅恢复、时长恢复原版；画质锁最高、禁省电 20 帧；设置里退出战斗可直接回大厅；AI 交战改压上 → 后撤 → 横移并吸收玩家开火节奏；飞行起止持续重放 WASD 输入；物资避开传送点 6 米；统一伤害倍率 1 并开启死亡武器防具掉落；修复越打越卡。
- **完整主流程**：主界面 → 人物/武器图鉴 → 单人排位或休闲匹配 → 准备 → 飞机 → 跳伞 → 搜物/战斗 → 缩圈 → 三选一 → 结算 → 大厅。
- **1 人 + 23 名电脑对手**：4 档难度，会登机、跳伞、搜物资、换枪、用道具、互战、逃圈、补给、观战。
- **3000 人社区**：固定中文昵称，全部从青铜 V 起步（832～1103 分，玩家 1000）；不出现“AI”字样。
- **双模式**：右下模式卡切换「单人排位 / 休闲匹配」；休闲局不写战绩、不改段位、不弹段位结算。
- **段位平衡**：排位 K=20，同场对手按难度向玩家附近回拉，避免差距越拉越大。
- **全新武器图鉴（v1.1）**：与人物图鉴同风格的双栏页面。左侧按「武器 / 防具 / 道具」分 3 类、三列网格共 20 项（武器 4、防具 4、道具 12）；点卡片右侧显示大图标、类别、简介、Lv1～Lv3 完整等级数据与实战提示，长数据自动缩字适配。
- **主界面重做（v1.1）**：人物图鉴、武器图鉴换成同尺寸原版木牌并排下移到人物脚边同一水平线；右下模式卡做成带插画的原版风格，选中休闲匹配后状态卡保留显示。
- **加速道具特效（v1.1）**：原包缺失的 `buff_jiasu` 用同画风补上——动力鞋生效时角色周围出现风轨速度线，技能栏上方显示黄色闪电“加速 X 秒”徽章，到期自动消失。
- **音效修复（v1.1）**：核对 41 条音效事件与 FMOD 包，修正 `durian_bomb_fx` 与 `bubble_loop` 两条事件名；电脑对手使用道具时也播放原版使用音效。
- **全员同时跳伞**：23 名对手等玩家跳出后一起跳出、就近分散落点；实测 23 人全开伞落地。
- **桌面鼠标操作**：启动器走本地 TCP 输入桥，不走模拟器按键映射，无需“准星按键”；WASD 移动、鼠标瞄准、左键开火/跳伞。
- **本地离线**：不联网、不含联机/社交；缩圈保持原设置。

## 下载

- 最新版：<https://github.com/Dreamboat-Q/cardboard-clash-revival/releases/latest>
- v1.2.0 Windows 桌面完整包（启动器 + 离线客户端 + 说明，约 238 MB）：<https://github.com/Dreamboat-Q/cardboard-clash-revival/releases/download/v1.2.0/cardboard-clash-1.2.0-desktop.zip>
- v1.2.0 Android 离线客户端 APK（276 MB，供桌面启动器或雷电模拟器安装）：<https://github.com/Dreamboat-Q/cardboard-clash-revival/releases/download/v1.2.0/cardboard-clash-offline-1.2.0.apk>
- 每次发布新版本都会同步更新本仓库的 Release 与下载链接。

## 操作

| 动作 | 默认操作 |
| --- | --- |
| 移动 | `W` `A` `S` `D` |
| 瞄准 | 移动鼠标（窗口锁定光标） |
| 攻击 / 跳伞 | 鼠标左键（空格备用） |
| 拾取 / 换枪 | `E` / `Q` |
| 道具 1～6 / 三选一 | `1`～`6` |

## 本版核查（v1.1）

- 最终安装包自解压启动，日志确认 20 项图鉴加载、3 列网格与右侧详情正常，点选平底锅等卡片即时切换。
- 人物图鉴入口实机打开 9 角色页面并正常返回；武器图鉴返回大厅后人物与 HUD 正常恢复。
- 休闲匹配：点模式卡展开 → 点休闲匹配 → 底部显示休闲卡 → 开始匹配日志 `LOCAL MATCH REQUEST 2 1 40 CASUAL`；此前整局结束不写战绩/不改段位回归通过。
- 加速道具：临时探针触发后截图可见风轨与“加速 5 秒”徽章，结束自动清除。
- 音效：41 条事件中 39 条直接存在，2 条名称错误已修正为 bank 内实际事件；启动日志确认补丁生效。
- 音频引擎初始化成功；APK 含 7 个 FSB 音效包；未逐项用耳朵听辨所有武器/道具音效。

## 本地工程结构

```
handover-20261117/stable/   离线本地逻辑（大厅、武器图鉴、社区、AI、枪械、物资、缩圈、桌面输入桥等）
handover-20261117/tools/    UI 图集/背景/徽章/风轨生成与图集注入脚本
handover-20261117/rebuild.py 替换合并脚本并重签名的构建脚本
desktop/1.2/                Windows 交付包 v1.2.0（启动器 exe、APK、热键、README）
launcher-src/               C# 桌面启动器源码
scripts/rebuild.py          构建脚本副本（不含基线 APK / 私钥 / 原版资源）
```

## 已知事项

- 目前仍由雷电模拟器 14 承载 Android 客户端，尚未重写为独立 PC 引擎。
- 音效资源齐全、事件名已修正，但未逐项人工听辨全部武器/道具/设施音效。
- 原始服务端、官方账号、云存档和联网功能未恢复。

## 版权

仅用于学习、研究与游戏保存；原游戏素材、商标与角色版权归原权利人所有。
