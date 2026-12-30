> ℹ️ *This is a machine-translated document. In case of discrepancies, refer to the [original document](../Heartbeat_Watchdog.md).*

# 心动的观察狗和事件快照

□ 目标

当Aura的主要过程停止响应时检测出,并自动将诊断信息保存到后期分析.

∮ 心跳如何运作∮

- `aura_engine.py` 每5秒将当前Unix时间戳写给`/tmp/sl5_aura/aura_engine.heartbeat`(`scripts/py/func/main.py`中的主环)
- 启动收尾器 `scripts/activate-venv_and_run-server.sh` 还读取了此文件, 决定是否需要重启

□ 观察者脚本

- 地点: `scripts/monitoring/heartbeat/watchdog_check.sh`
- 每分钟通过克龙运行
- 比较当前时间和心跳时间戳
- Stale 阈值: 30秒( 6x 正常写入间隔)
- `scripts/monitoring/state/heartbeat_status`(`ok`或`stale`)中跟踪状态,以触发只显示可暂停过渡的快照,而不是每次暂停检查

□ 快照目录

在向 stale 过渡时, `scripts/monitoring/snapshot/collect_snapshot.sh` 写出一个时间戳的文件到 `incidents/` :

- 进程状态(`pgrep -af`)
- `log/aura_engine.log` 的倒数 200行
- 内存(`free -h`)和磁盘(`df -h`)
- `dmesg` 尾端( 可能因系统配置导致权限错误而失败)
- `uptime`

□旋转

`scripts/monitoring/snapshot/rotate_snapshots.sh`保留了最近的10个快照,删除了更旧的快照.

□ 调整阈值

在`scripts/monitoring/heartbeat/watchdog_check.sh`中编辑`STALE_THRESHOLD_SECONDS`.

□ 已知的限制

`dmesg`可能要求一些系统提高权限. 如果是的话,快照的dmesg部分会显示允许错误而不是内核日志输出.

□ 相关

`docs/TROUBLESHOOTING.md`拥有一个僵硬心跳的用户化步骤.
