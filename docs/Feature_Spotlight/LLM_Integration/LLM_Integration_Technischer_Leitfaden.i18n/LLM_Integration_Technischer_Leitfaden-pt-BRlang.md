> ℹ️ *This is a machine-translated document. In case of discrepancies, refer to the [original document](../LLM_Integration_Technischer_Leitfaden.md).*

# 🧠 SL5 Aura: Integração LLM offline avançada

**Status:** Pronto para produção
**Motor:** Ollama (Lhama 3.2 3B)
**Latência:** Instantâneo (<0,1s no acerto do cache) / ~20s (geração na CPU)

## 1. A filosofia “Arquiteto e Estagiário”
Aura usa um modelo híbrido para combinar **precisão** e **flexibilidade**:
*   **The Architect (RegEx/Python):** Execução determinística e imediata para comandos do sistema ("abrir navegador", "aumentar volume").
*   **O Estagiário (LLM Local):** Lida com consultas confusas, resumos e conhecimentos gerais. Só se torna ativo se nenhuma regra estrita se aplicar.

---

## 2. Arquitetura de desempenho

Para tornar um LLM local utilizável em CPUs normais (sem GPU), contamos com uma **estratégia de 3 etapas**:

### Etapa 1: O “Modo Instantâneo” (palavras-chave)
*   **Acionador:** Palavras como "Instantâneo", "Rápido", "Imediato".
*   **Lógica:** Ignora completamente o LLM. Compara palavras-chave de entrada diretamente com o banco de dados SQLite.
*   **Latência:** **< 0,05s**

### Nível 2: O cache inteligente (SQLite)
*   **Lógica:** Cada prompt tem hash (SHA256). O `llm_cache.db` é verificado antes de cada solicitação ao Ollama.
*   **Recurso "Variação Ativa":** Mesmo com uma ocorrência no cache, o sistema às vezes (20% de chance) gera proativamente uma *nova* variante de resposta. Meta: ~5 variações por pergunta para mais vivacidade.
*   **Recurso "Hashing Semântico":** Para perguntas longas (>50 caracteres), o LLM primeiro extrai palavras-chave (por exemplo, "instruções de instalação") e faz o hash delas. Então, "Como faço para instalá-lo?" e “Ajuda para instalação, por favor” foram reconhecidos como idênticos.
*   **Latência:** **~0,1s**

### Estágio 3: geração de API (substituição)
*   **Lógica:** Se não existir cache, chamamos a API Ollama (`http://localhost:11434/api/generate`).
*   **Otimização:**
    *   **Limites rígidos:** num_predict=150 (AURA_TECH_PROFILE) ou 512 (AURA_NORMAL_PROFILE/modo lento) limita o comprimento da resposta.
    *   **Ping de entrada:** Textos grandes (README) são passados via STDIN para ignorar os limites de argumentos do sistema operacional.
*   **Latência:** **~15-25s** (dependendo da CPU)

---

## 3. Aterramento do Sistema (Anti-Alucinação)

LLMs genéricos frequentemente inventam GUIs. intent_router.py usa AURA_NORMAL_PROFILE para solicitações gerais (computadores) e injeta AURA_TECH_PROFILE especificamente para contexto Aura:

1.  **Sem GUI:** Aura é um serviço CLI headless.
2.  **Sem arquivos de configuração:** Lógica é código Python puro, sem `.json`/`.xml`.
3.  **Acionador:** O controle externo ocorre por meio de eventos do sistema de arquivos (`touch /tmp/sl5_record.trigger`), não por meio de APIs.
4.  **Instalação:** Realmente leva de 10 a 20 minutos devido aos downloads do modelo de 4 GB (evita falsas promessas).

---

## 4. A ponte da área de transferência (segurança Linux)

Os serviços em segundo plano (systemd) geralmente não conseguem acessar a área de transferência (X11/Wayland) por motivos de segurança.
*   **Solução:** Um script na sessão do usuário (`clipboard_bridge.sh`) espelha o conteúdo em um arquivo de disco RAM (`/tmp/aura_clipboard.txt`).
*   **Aura:** Lê este arquivo e ignora quaisquer problemas de permissão.

---

## 5. Autoaprendizagem (aquecimento de cache)

Usamos o script `warm_up_cache.py`:
1.  Ele lê o `README.md` do projeto.
2.  Ele incumbe o LLM de apresentar prováveis perguntas do usuário.
3.  Ele faz essas perguntas ao Aura para preencher automaticamente o banco de dados.
