> ℹ️ *This is a machine-translated document. In case of discrepancies, refer to the [original document](../Local_LLM_Integration.md).*

# SL5 Auraハイブリッドモード:ローカルLM&クリップボードの統合

**ステータス:** 安定した
**技術:** オラマ(Llama 3.2) + ファイルブリッジアーキテクチャ
**プライバシー:** 100%のオフライン

## コンセプト:「アーキテクト&インターン」

伝統的に、オーラは決定的なルール(RegEx)に依存しています。 これは**"Architect"です。
**Local LLM Plugin** は **"Intern"** として動作します。 不審な要求を扱い、テキストを要約し、一般的な質問に答えます。

## 建築: クリップボード橋

Linux(Wayland/X11)のセキュリティ制限のため、背景プロセス(Aura)はクリップボードに直接アクセスできません。 私たちは、**ブリッジアーキテクチャでこれを解決しました**:

1.  **プロバイダ(ユーザーセッション):** 小さなシェルスクリプト(`clipboard_bridge.sh`)は、ユーザーのセッションで実行されます。 クリップボードを見て、コンテンツを一時ファイル(`/tmp/aura_clipboard.txt`)にミラーリングします。
2.  **消費者(Aura):** Python プラグインはこのファイルを読み込みます。 ファイルアクセスが普遍的であるため、許可の問題は迂回されます。

---

## OST セットアップガイド

##1. Ollamaをインストールする
```bash
sudo pacman -S ollama xclip wl-clipboard
sudo systemctl enable --now ollama
ollama run llama3.2
```

##2. ブリッジスクリプトの設定
`~/clipboard_bridge.sh` を作成し、実行可能にします。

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

**重要:** このスクリプトをシステムオートスタートに追加しましょう!

##3. プラグインロジック(`ask_ollama.py`)

スクリプトは`config/maps/plugins/z_fallback_llm/de-DE/`にあります。
*   **トリガーとモード:** `"Computer"` のデフォルトは一般モード (`AURA_NORMAL_PROFILE`) です。 `"Aura"`/`"Auri"` (`config/settings.py`の`AURA_VARIANT_MODE`) および Aura-domain キーワードは `AURA_TECH_PROFILE` (`intent_router.py`) に切り替えます。 オプションの`"slow"`修飾子はキャッシュをバイパスします。`exclude_windows`はブラウザ/ファイルマネージャをスキップします。
*   **メモリー:** `conversation_history.json` は、自動15分非アクティブタイムアウトでコンテキストを保ちます。
*   **技術:** 既存のクリップボードデータを歴史上の会話コンテキストに優先して幻覚を防ぐことができます。

---

## 利用事例

1.  **テキストを要約:**
    *   *アクション:* 長いメールやウェブサイトのテキスト(Ctrl+C)をコピーします。
    *   *ボイスコマンド:* 「コンピュータ、クリップボードのテキストをまとめる」

2.  **翻訳/分析:**
    *   *アクション:* コードスニペットをコピーします。
    *   *ボイスコマンド:*「コンピュータ、クリップボードのコードは?」

3.  **一般的なチャット:**
    *   *ボイスコマンド:* 「コンピュータ、プログラマーの冗談を教えてください。」

4.  **記憶をリセットして下さい:**
    *   *ボイスコマンド:* "コンピュータ、すべてを忘れる" (JSONの歴史をクリア)
    
