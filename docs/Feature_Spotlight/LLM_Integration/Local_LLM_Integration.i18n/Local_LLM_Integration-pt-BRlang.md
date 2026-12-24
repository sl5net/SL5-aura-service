> ℹ️ *This is a machine-translated document. In case of discrepancies, refer to the [original document](../Local_LLM_Integration.md).*

# SL5 Aura Hybrid Mode: Integração LLM & Clipboard Local

** Status: ** Estável
**Tecnologia:** Ollama (Llama 3.2) + Arquitetura de Ponte de Arquivo
** Privacidade: ** 100% Desligado

# # O Conceito: "Arquiteto & Estagiário"

Tradicionalmente, Aura depende de regras determinísticas (RegEx) – rápidas e precisas. Este é o ** "Arquiteto"**.
O Plugin LLM local** atua como o **"Intern"**: Trata de pedidos fuzzy, resume textos e responde a perguntas gerais.

## # Arquitetura: A Ponte da Área de Transferência

Devido às restrições de segurança no Linux (Wayland/X11), os processos de fundo (como o Aura) muitas vezes não podem acessar a área de transferência diretamente. Resolvemos isso com uma arquitetura **Bridge**:

1.  **O Provedor (Sessão do Usuário): ** Um script shell pequeno (`clipboard_bridge.sh`) é executado na sessão do usuário. Ele observa a área de transferência e reflete seu conteúdo em um arquivo temporário (`/tmp/aura_clipboard.txt`).
2.  **O Consumidor (Aura):** O plugin Python lê este arquivo. Como o acesso ao arquivo é universal, os problemas de permissão são ignorados.

---

Guia de Configuração

## # 1. Instale Ollama
```bash
sudo pacman -S ollama xclip wl-clipboard
sudo systemctl enable --now ollama
ollama run llama3.2
```

## # 2. Configure o script da ponte
Criar `~/clipboard_bridge.sh` e torná-lo executável:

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

**Importante:** Adicione este script ao seu System Autostart!

## 3. Plugin Logic (`ask_ollama.py`)

O script está localizado em `config/maps/plugins/z_fallback_llm/de-DE/`.
*   **Trigger & Modes:**`"Computer"` defaults to general mode (`AURA_NORMAL_PROFILE`). `"Aura"`/`"Auri"` (`AURA_VARIANT_MODE` em `config/settings.py`) e palavras-chave domínio Aura mudar para `AURA_TECH_PROFILE` (`intent_router.py`). Modificadores Opcionais `"slow"` ignoram o cache; `exclude_windows` ignora navegadores/gerenciadores de arquivos.
*   ** Memória:** Mantém `conversation_history.json` para contexto com um tempo de inatividade automático de 15 minutos.
*   ** Engenharia de ponta:** Prioriza os dados atuais da área de transferência sobre o contexto histórico da conversa para prevenir alucinações.

---

# # # Exemplos de uso

1.  **Summarize Text:**
    *   * Action:* Copie um e-mail longo ou texto do site (Ctrl+C).
    *   * Comando de Voz:* "Computador, resume o texto na área de transferência."

2.  **Tradução/Análise: **
    *   * Action:* Copiar um trecho de código.
    *   * Comando de Voz:* "Computador, o que faz o código na área de transferência?"

3.  ** Conversa Geral:**
    *   * Comando de Voz:* "Computador, me conte uma piada sobre programadores."

4.  **Reset Memory:**
    *   * Comando de Voz:* "Computador, esqueça tudo". (Limpa a história do JSON).
    
