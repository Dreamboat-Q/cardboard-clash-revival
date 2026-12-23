# 架构说明

## 运行链路

```
CardboardClashDesktop.exe (C# WinForms)
        │ 启动 / 安装 / 热键与鼠标钩子 / 托盘
        ▼
雷电模拟器 14 (Android)
        │ com.netease.zhoff / MessiahNativeActivity
        ▼
离线脚本 (assets/Package/p，由 stable/*.py 合并)
        │ 本地大厅、23 电脑对手、缩圈、物资、结算、社区
        ▼
TCP 127.0.0.1:19850 输入桥（local_desktop.py）
```

## 模块职责

| 模块 | 说明 |
| --- | --- |
| `stable/local_lobby.py` | 大厅、角色/武器图鉴、匹配、飞机与跳伞、结算、返回大厅 |
| `stable/local_community.py` | 3000 人固定社区、段位种子、对手选择与 Elo 回拉 |
| `stable/local_desktop.py` | 本地 TCP 输入桥：移动、瞄准、开火、拾取、换枪、道具 |
| `stable/local_ai.py` | 电脑对手难度档、感知、战斗、跑圈与搜物 |
| `stable/local_gun.py` / `local_movement.py` / `local_circle.py` | 枪械、移动、缩圈 |
| `stable/local_history.py` | 本地战绩与天梯 |

## 输入桥协议

单行 JSON，端口 `19850`：

- `{"t":"ping"}` 返回 `pong` 快照（含 `in_battle`、`alive`、`plane`、`weapon`、`level`、`hp`、`pos`、`yaw`）。
- `{"t":"move","x":-1..1,"y":-1..1}`，`{"t":"stop"}`。
- `{"t":"aim","x":0..1,"y":0..1}`，`{"t":"aim_off"}`。
- `{"t":"attack_down"}` / `{"t":"attack_up"}` / `{"t":"attack"}`。
- `{"t":"drop"}`、`{"t":"pickup"}`、`{"t":"swap"}`、`{"t":"item","slot":1..6}`。

## 桌面启动器

C# 源码单独保存在本地 `launcher-src/CardboardClashDesktop.cs`，负责：

- 启动雷电模拟器与离线 Activity；
- 校验并安装 APK（跳过 Android 14 权限确认）；
- 使用低级键盘/鼠标钩子与本地输入桥通信；
- 对局且模拟器在前台时用 `ClipCursor` 锁定鼠标到游戏画布；
- 托盘运行与快捷键配置。
