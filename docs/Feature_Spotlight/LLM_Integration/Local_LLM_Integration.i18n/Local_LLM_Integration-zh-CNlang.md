> ℹ️ *This is a machine-translated document. In case of discrepancies, refer to the [original document](../Local_LLM_Integration.md).*

# # SL5 Aura 混合模式:本地 LLM 和剪贴板集成

** 现状:** 稳定
** 技术:** Ollama (Llama 3.2) + 文件桥建筑
** 隐私:** 100%离线

□ 概念:"Architect & Intern"

传统上,Aura依赖于定型规则(RegEx)–快而精确. 这是**"阿奇特克"**。
** 本地LLM插件** 充当 ** “实习生” ** : 它处理模糊的请求,总结案文并回答一般问题。

####建筑:剪接板桥

由于Linux(Wayland/X11)的安全限制,背景过程(如Aura)往往无法直接访问剪贴板. 我们用一个“Bridge Architect”解决了这个问题:

1.  ** 提供者(用户会议):** 一个小 shell 脚本(`clipboard_bridge.sh`)在用户会话中运行. 它监视剪贴板,并将其内容映射到临时文件(`/tmp/aura_clipboard.txt`)上.
2.  ** 消费者(奥拉):** Python 插件读取此文件 。 由于文件访问是通用的,所以权限问题被绕过.

---

# # # # 设置指南

1. 安装奥拉马
```bash
sudo pacman -S ollama xclip wl-clipboard
sudo systemctl enable --now ollama
ollama run llama3.2
```

2. 设置桥脚本
创建 `~/clipboard_bridge.sh` 并使其成为可执行文件 :

```bash
#!/bin/bash
# Mirrors clipboard to a file in RAM
FILE="/tmp/aura_clipboard.txt"
while true; do
    if command -v wl-paste &> /dev/null; then
        wl-paste --no-newline > "$FILE" 2>/dev/null
    else
        xclip -selection clipboard -o > "$FILE" 2>/dev/null
    fi
    sleep 1.5
done
```

** 重要性:** 将此脚本添加到您的系统自动启动中 !

3. 插件逻辑(`ask_ollama.py`)

剧本位于`config/maps/plugins/z_fallback_llm/de-DE/`.
*   ** Trigger & Modes:** `"Computer"`默认为一般模式(`AURA_NORMAL_PROFILE`). `"Aura"`/`"Auri"`(`AURA_VARIANT_MODE` in `config/settings.py`)和Aura-domain关键词切换到`AURA_TECH_PROFILE`(`intent_router.py`). 可选的`"slow"`修改器绕过缓存;`exclude_windows`跳过浏览器/文件管理器.
*   ** 记忆:** 为上下文保留`conversation_history.json`,自动为15分钟的不活动超时.
*   ** Prompt工程:** 将当前剪贴板数据置于历史对话背景之上,以防止产生幻觉。

---

□📝用例.

1.  ** 说明案文:**
    *   *行动:* 复制长邮件或网站文本(Ctrl+C).
    *   *声音命令: *"计算机,在剪贴板上总结文字".

2.  ** 翻译/分析:**
    *   *行动:* 复制代码片段 。
    *   * Voice Command: *"计算机,剪贴板中的代码是做什么的?"

3.  ** 一般聊天:**
    *   * Voice Command: * "计算机,告诉我关于程序员的笑话".

4.  ** 重置内存:**
    *   *声音指挥:*“计算机,忘了一切。” (清·J·宋史.
    
