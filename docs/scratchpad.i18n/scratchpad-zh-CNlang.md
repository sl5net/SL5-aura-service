> ℹ️ *This is a machine-translated document. In case of discrepancies, refer to the [original document](../scratchpad.md).*

# AURA 评论片

审查检查和应用语言工具建议的缓冲器,然后将指定文本插入目标窗口。

□ 控制快捷键( S)

QQ快捷模式( `Tab` 周期)
按 `Tab`(当建议可见时)或单击 `[Tab: ...]` 按钮以循环模式:
- ** Direct**(`[Tab: 0-9]`):直接按下`0`-`9`.
- ** Alt** (`[Tab: Alt+0-9]`):按`Alt+0`-`Alt+9` (`Option` on macOS).
- **NumPad**(`[Tab: NumPad]`):按NumPad数字`0`-`9`.

所选的`shortcut_mode`和`enter_submits`偏好在`data/_scratchpad/state.json`中持续.

++ 建议键和动作键
- (原始内容存档于2018-03-31) (英语). INLINECODE0X-XINLINECODE1=: 应用相应的"语言工具"建议按钮(也可以被鼠标点击;按钮会自动横穿多行).
- (`All`)**: (中文(简体) ). 应用每个匹配的第一个替换 。 仅在存在多个可替换匹配时显示在提示按钮旁边的上头行.
- INLINECODE4X(`All & Inject`)**: (中文(简体) ). 应用每个匹配的第一个替换,插入文本并关闭。 当不存在匹配时,信头会以`alt`模式或`Inject & Close`在其他模式中显示`Alt+0: Inject`.
- QQINLINECODE9X / `Ctrl+Enter` (`Cmd+Enter` on macOS) **: 注射并关闭(单击左上方提示按钮来切换`Enter`是否提交或插入一行新内容).
- (原始内容存档于2018-10-12) (英语). INLINECODE13X / XININLINECODE14 X**: 关闭刮片 不注射。

□ 运行和规则行为
- **设置**:`SCRATCHPAD_REVIEW_MODE_ENABLED` (`True`/`False`,即使在`DEV_MODE = 1`时仍然活动;在`AURA_SELF_TEST_RUNNING`期间被绕出)和`SCRATCHPAD_INITIAL_LT_MODE` (`"sync"` XX XINLINLINECODE7X X XX XINLINLINECODE8X).

- QQINLINECODE9X 全相配**:副相相接相接相接相接相接相接相接相接相接相接相接相接相接相接相接相接相接相接相接相接相接相接相接相接相接相接相接相接相接相接相接相接相接相接相接相接相接相接相接相接相接相接相接相接相接相接相接相接相接相接相接相接相接相接相接相接相接相接相接相接相接相接相接相接相接相接相接相接相接相接相接相接相接相接相接相接相接相接相接相接相接相接相接相接相接相接相接相接相接相接相接相接相接相接相接相接相接相接相接相接相接相接相接相接相接相接相接相接相接相接相接相接相接相接相接相接相接相接相接
- 校对:Soup 启用 Review Mode 时打开或附加到 Scratchpad 。
- **CLI/API(`output_dir_override`)**: `/process_cli`请求绕行Scratchpad并直接写入输出文件.

□平面笔记
- ** 修改键** (`scripts/py/func/scratchpad/modifier_state.py`):纯 `is_ctrl_pressed` 和 `is_alt_pressed` 帮助器 映射 `Control`和 XINLINLINECODE4X 每个平台(Linux `Mod1` Alt,Windows `0x20000`) Alt同时忽略了 NumLock `0x0008`, macOS `0x0008` 命令作为 Ctrl, `0x0010` 选项作为 Alt.
- **按钮颜色** (`scripts/py/func/scratchpad/create_action_button.py`):在Linux/Windows上保持`tk.Button`不变,并在macOS上使用可点击/可逾越的`tk.Label`,因此自定义暗主题颜色在Aqua Tk下可被读取.
- **UI字体** (`scripts/py/func/scratchpad/ui_font.py`):纯正的`resolve_ui_font_family`和`get_ui_font`帮助者返回了Linux上的`"Sans"`,Windows上的`"Segoe UI"`,macOS上的`"Helvetica"`.
- macOS和Windows代码路径通过明确的`platform`参数分离,用于单位测试,尚未在这些操作系统中运行时间测试.

□ 已知的限制
- ** Linux/X11上的彩色emoji渲染**: X11上的TCl/Tk `8.6.16`在`tkinter.Text`内部的彩色emoji渲染有限,取决于字体配置回落. 非 BMP UTF-8 字符(如 `U+1F5E3`)仍然在内部保存并正确注入目标窗口.

