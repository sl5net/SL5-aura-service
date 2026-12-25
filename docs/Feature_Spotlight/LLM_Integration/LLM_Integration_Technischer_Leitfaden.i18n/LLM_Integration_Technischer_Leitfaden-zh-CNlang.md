> ℹ️ *This is a machine-translated document. In case of discrepancies, refer to the [original document](../LLM_Integration_Technischer_Leitfaden.md).*

# 🧠 SL5 Aura：高级离线 LLM 集成

**状态：** 准备生产
**发动机：** Ollama (Llama 3.2 3B)
**延迟：** 即时（缓存命中时 <0.1 秒）/~20 秒（CPU 上生成）

## 1.“架构师+实习生”理念
Aura 使用混合模型来结合 **精确** 和 **灵活性**：
*   **架构师 (RegEx/Python)：** 确定性、立即执行系统命令（“打开浏览器”、“调高音量”）。
*   **实习生（本地法学硕士）：** 处理模糊查询、摘要和常识。仅在没有严格规则适用的情况下才会激活。

---

## 2. 性能架构

为了使本地 LLM 可在普通 CPU（无 GPU）上使用，我们依赖**三步策略**：

### 第一阶段：“即时模式”（关键词）
*   **触发：** 像“即时”、“快速”、“立即”这样的词。
*   **逻辑：**完全绕过法学硕士。直接将输入关键字与 SQLite 数据库进行比较。
*   **延迟：** **< 0.05s**

QQ 第 2 级 : 智能缓存( SQLite)
*   ** Logic:** 每一分速被散开(SHA256)。 在每次向Ollama提出请求之前,检查`llm_cache.db`.
*   ** 特性“变化”:** 即使有缓存命中,系统有时(20%的概率)也会主动生成一个*新*响应变体. 目标:每个问题有~5个变体,以更活泼.
*   ** 特征"语义上hashing":** 对于长问(>50个字符),LLM首先会取出关键词(如"安装指令")并用散去. 因此,"我如何安装它?"和"请安装帮助"被确认为完全相同.
*   ** 密度: 0.1s * *

QQ 第 3级: API 生成( 回落)
*   ** 语言学:** 如果没有缓存,我们叫奥拉玛API(`http://localhost:11434/api/generate`).
*   ** 优化化:**
    *   **受限:** num预测=150 (AURA TECH PROFILE)或512 (AURA NORMAL PROFILE / slow mode)限制响应长度.
    *   ** 输入管道:** 大文本(README)通过STDIN来绕过操作系统的参数限制.
*   ** 密度: ++++15-25s**(取决于CPU)

---

系统地平线(反排污)

通用 LLMS 经常发明 GUI. 意向路由器.py在一般查询(计算机)中使用AURA NORMAL PROFILE,并专门为aura上下文注入AURA TECH PROFILE:

1.  ** 无图形用户界面:** 奥拉是无头CLI服务.
2.  ** 无配置文件 : ** 逻辑是纯Python代码,而不是`.json`/`.xml`.
3.  ** Trigger:**外部控制是通过文件系统事件(`touch /tmp/sl5_record.trigger`),而不是API.
4.  ** 安装:** 由于4GB模型下载(防止虚假承诺),实际需要10-20分钟.

---

^ 4. 剪贴板桥 (Linux安全)

出于安全考虑,背景服务(systemd)往往无法访问剪贴板(X11/Wayland).
*   **Solution:**用户会话中的脚本(`clipboard_bridge.sh`)将内容反映为RAM磁盘文件(`/tmp/aura_clipboard.txt`).
*   ** 奥拉:** 读取此文件并避免所有权利问题 。

---

自我学习( 缓存温暖)

我们使用剧本`warm_up_cache.py`:
1.  它读取了该项目的`README.md`.
2.  它委托LLM提出可能的用户问题.
3.  它向Aura提出这些问题,以便自动填充数据库.
