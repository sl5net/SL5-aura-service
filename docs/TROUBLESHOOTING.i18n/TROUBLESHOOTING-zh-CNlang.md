> ℹ️ *This is a machine-translated document. In case of discrepancies, refer to the [original document](../TROUBLESHOOTING.md).*

□问题:Aura停止回应/心跳Goes Stale

** 符号:** 奥拉在工作,然后默默地停止了. 没有崩溃对话框, 没有明显的错误 。

** 检查心跳年龄:**
```bash
echo $(( $(date +%s) - $(cat /tmp/sl5_aura/aura_engine.heartbeat) ))
```
值超过30表示心跳停滞(奥拉可能挂起或死亡).

** 检查进程是否还在运行:**
```bash
pgrep -af aura_engine.py
```

** 自动事件快照:**

每分钟都有人检查心跳 当它停止时,一个快照会被自动保存到`incidents/`(log 尾巴,进程状态,内存,磁盘,上行时间),保留后十起事件.
```bash
ls -la incidents/
```

** 不运行则重新开始:**
```bash
scripts/restart_venv_and_run-server.sh
```

** 观察犬来源:** `scripts/monitoring/heartbeat/watchdog_check.sh`


解决SL5 Aura的麻烦

□快诊.

从这里开始:

```bash
# Check the main log:
tail -50 log/aura_engine.log

# Is Aura running?
pgrep -a -f aura_engine.py

# Is the file watcher running?
pgrep -a type_watcher
```

---

□ 问题: 奥拉没有开始

** 符号:** 没有启动声音,在`pgrep`中看不到进程.

** 检查日志:**
```bash
tail -30 log/aura_engine.log
```

** 共同原因:**

QQ 日志错误
|---|---|
`ModuleNotFoundError` 再次运行设置脚本: `bash setup/manjaro_arch_setup.sh` QQ
`No module named 'objgraph'` X`.venv`被再造出——再上架:`pip install -r scripts/infra/requirements/requirements.txt` XXXX
`Address already in use` 杀旧过程:`pkill -9 -f aura_engine` |.
`Model not found` 重新运行设置以下载缺失的模型 QQ
`pygame.mixer not available` 请见下方"启动时无声".

---

□问题:启动时没有声音(pygame.mixer)

** 符号:** 关于 `pygame.mixer` 的警告或错误不可用 。 奥拉开始
但演奏没有声音。

** 因为:** 您系统的 pygame 构建不包括音频支持, 或 SDL2
缺少音频库 。

** 关于拱门/马扎罗的Fix:**
```bash
sudo pacman -S sdl2_mixer
pip install pygame-ce --upgrade
```

** 关于Ubuntu/Debian的Fix:**
```bash
sudo apt install libsdl2-mixer-2.0-0
pip install pygame-ce --upgrade
```

奥拉将继续没有声音地工作——这不是致命的错误.

---

□问题:第一次独裁之后的Aura Crashes

** 符号:** 工作一次,然后无声地死去。

** 检查标准:**
```bash
cat /tmp/aura_stderr.log | tail -30
```

** 如果看到`Segmentation Fault`或`double free`:**

这是已知的Glibc 2.43+系统的问题 (CachyOS,更新的Arch).

```bash
sudo pacman -S mimalloc
```

imalloc如果安装,则会被起始脚本自动使用. 请确认它是否有效, 您应该在启动时看到 :
```
Info: Using mimalloc for improved memory management (/usr/lib/libmimalloc.so).
```

---

□ 有问题:触发键无所事事

** 符号:** 你按热键,但什么都没有发生——没有声音,没有文字.

** 检查文件监视器是否运行:**
```bash
pgrep -a type_watcher
```

如果没有出现, 请重新启动 Aura :
```bash
./scripts/restart_venv_and_run-server.sh
```

** 检查是否正在创建触发文件 : **
```bash
ls -la /tmp/sl5_record.trigger
```

如果文件从未创建, 您的热键无法工作 —— 见下文 。

---

□ 问题:热键不在Wayland上工作

** symptom:** CopyQ 已安装并配置,但按下热键确实
韦兰会议上什么都没有

** 因为:** CopyQ 全球热门在Wayland上不可靠
额外配置。 这影响了 KDE Plasma, GNOME 和其他
韦兰堆肥.

& #% 选项1: KDE 系统设置( 为 KDE Plasma 推荐)

1. 打开 ** 系统设置 * 快捷键 * 自定义快捷键 **
2. 创建新快捷键 **Command/URL**
3. 将命令设定为 :
   ```bash
   touch /tmp/sl5_record.trigger
   ```
4. 指定您首选的密钥组合( 如 `F9` 或 `Ctrl+Alt+Space`)

备选2:工具(在任何Wayland堆肥上的工作)

```bash
# Install dotool:
sudo pacman -S dotool        # Arch/Manjaro
# or
sudo apt install dotool      # Ubuntu (if available)
```

然后使用您的桌面快捷方式管理器来运行 :
```bash
touch /tmp/sl5_record.trigger
```

备选案文3:ydotool

```bash
sudo pacman -S ydotool
sudo systemctl enable --now ydotool
```

然后配置要运行的快捷键 :
```bash
touch /tmp/sl5_record.trigger
```

QQ 选项 4: GNOME( 使用 dconf / GNOME 设置)

1. 打开 ** 设置 → 键盘 → 自定义快捷键 **
2. 添加命令的新快捷键 :
   ```bash
   touch /tmp/sl5_record.trigger
   ```
3. 指定密钥组合

备选5:用Wayland修复复制Q

一些Wayland堆肥器允许CopyQ工作,如果开始使用:
```bash
QT_QPA_PLATFORM=xcb copyq
```

这迫使 CopyQ 使用支持全球热键的 XWayland 。

---

□ 问题:文本外观,但没有更正

** 符号:** 拼写是可行的,但一切都是小写,没有语法修正。

** 检查语言工具是否运行 : **
```bash
curl -s http://127.0.0.1:8082/v2/languages | head -5
```

如果返回出错, LanguageTools 未运行 。 Aura应该开始
自动 – 检查日志中与语言工具相关的错误 :

```bash
grep -i "languagetool\|LT\|8082" log/aura_engine.log | tail -10
```

** 检查语言工具日志 : **
```bash
cat log/languagetool_server.log | tail -20
```

---

□问题:Aura挂在DEV MODE中

** 符号:** 使用`DEV_MODE = 1`,Aura在第一个触发后挂起并停止
反应

** 因为:** 由多线程产生的高日志量使伐木系统超负荷.

** 文件编号:** 在 `config/filters/settings_local_log_filter.py` 中添加日志过滤器 :

```python
LOG_ONLY = [
    r"Successfully",
    r"CRITICAL",
    r"📢📢📢 #",
    r"window_title",
    r":st:",
]
LOG_EXCLUDE = []
```

保存文件——Aura自动重新装入过滤器. 不需要重启 。

---

□问题:插件.zip 无限地增长/ 高CPU

**同声道:**100%的CPU,全速的粉丝,`plugins.zip`生长而未停止.

** 因为:** 安全包装器正在以无限回路重新包装文件.

** 文件编号:** 确保`.blob`和`.zip`文件被排除在时间戳扫描之外.
请检查access-date=中的日期值 (帮助) `scripts/py/func/secure_packer_lib.py`绕行86号线:

```python
if file.startswith('.') or file.endswith('.pyc') or file.endswith('.blob') or file.endswith('.zip'):
    continue
```

如果缺少此行,请添加.

---

□ 问题:规则不开火

** 符号:** 你指使一个触发语 但规则一无所为

** 核对清单:**

1. 规则在正确的文件中? (`FUZZY_MAP_pre.py` = 语言工具之前,
   `FUZZY_MAP.py` = 后).
2. 地图文件已保存吗 ? Aura 重新装入保存时—— 检查日志
   `Successfully reloaded`.
3. 这个图案是否与沃斯克实际的译名相符? 检查日志为
   原始记录:
   ```bash
   grep "Yielding chunk" log/aura_engine.log | tail -5
   ```
4. `only_in_windows`是否设定,错误的窗口是否激活?
5. 一条比较通俗的规则是先匹配的吗? 规则从上到下处理。
   将具体规则置于一般规则之前。

---

□ 收集错误报告日志

在报告某一问题时,请包括:

```bash
# Last 100 lines of main log:
tail -100 log/aura_engine.log

# Crash output:
cat /tmp/aura_stderr.log

# System info:
uname -a
python3 --version
```

邮寄至:[GitHub Issues](https://github.com/sl5net/SL5-aura-service/issues)
