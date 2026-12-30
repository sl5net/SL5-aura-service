> ℹ️ *This is a machine-translated document. In case of discrepancies, refer to the [original document](../TROUBLESHOOTING.md).*

# # Problema: Aura pára de responder / batimentos cardíacos vai em vão

** Sintoma: ** Aura estava a trabalhar, depois parou em silêncio. Sem diálogo de falha, sem erro óbvio.

** Verificar a idade do batimento cardíaco: **
```bash
echo $(( $(date +%s) - $(cat /tmp/sl5_aura/aura_engine.heartbeat) ))
```
Um valor acima de 30 significa que o batimento cardíaco está velho (Aura provavelmente pendurado ou morto).

** Verifique se o processo ainda está em execução:**
```bash
pgrep -af aura_engine.py
```

** Imagens automáticas de incidentes:**

Um cão de guarda verifica o batimento cardíaco a cada minuto através do Cron. Quando ele fica velho, um instantâneo é salvo automaticamente para `incidents/` (tail log, status do processo, memória, disco, uptime), mantendo os últimos 10 incidentes.
```bash
ls -la incidents/
```

** Reiniciar se não estiver em execução:**
```bash
scripts/restart_venv_and_run-server.sh
```

** Fonte do cão de guarda:** `scripts/monitoring/heartbeat/watchdog_check.sh`


# Resolução de problemas SL5 Aura

# # Diagnóstico Rápido

Comece sempre aqui:

```bash
# Check the main log:
tail -50 log/aura_engine.log

# Is Aura running?
pgrep -a -f aura_engine.py

# Is the file watcher running?
pgrep -a type_watcher
```

---

# # Problema: Aura Não Começa

** Sintoma: ** Nenhum som inicial, nenhum processo visível no `pgrep`.

** Verifique o registo: **
```bash
tail -30 log/aura_engine.log
```

** Causas comuns:**

• Erro no log □ Corrigir
|---|---|
* `ModuleNotFoundError` * Executar script de configuração novamente: `bash setup/manjaro_arch_setup.sh` *
`No module named 'objgraph'` `.venv` foi recriado — reinstalação: `pip install -r scripts/infra/requirements/requirements.txt`
; `Address already in use` ; Matar processo antigo : `pkill -9 -f aura_engine`
□ `Model not found` □ Re-run setup to download missing models
`pygame.mixer not available` Veja abaixo "No Sound on Startup"

---

# # # Problema: Sem som na inicialização (pygame.mixer)

** Sintoma: ** Aviso ou erro sobre `pygame.mixer` não disponível. Aura começa
mas não toca sons.

**Causa:** A compilação de pigames do seu sistema não inclui suporte de áudio ou SDL2
Faltam bibliotecas de áudio.

**Fix on Arch/Manjaro:**
```bash
sudo pacman -S sdl2_mixer
pip install pygame-ce --upgrade
```

**Fix on Ubuntu/Debian:**
```bash
sudo apt install libsdl2-mixer-2.0-0
pip install pygame-ce --upgrade
```

Aura continuará a trabalhar sem som — este não é um erro fatal.

---

# # Problema: Aura bate após a primeira ditação

** Sintoma: ** Trabalha uma vez e depois morre em silêncio.

** Verificar stderr: **
```bash
cat /tmp/aura_stderr.log | tail -30
```

** Se vir `Segmentation Fault` ou `double free`:**

Este é um problema conhecido em sistemas com glibc 2.43+ (CachyOS, novo Arco).

```bash
sudo pacman -S mimalloc
```

mimalloc é usado automaticamente pelo script inicial se instalado. Confirme se está ativo — você deve ver isso na inicialização:
```
Info: Using mimalloc for improved memory management (/usr/lib/libmimalloc.so).
```

---

# # Problema: Chave do gatilho não faz nada

** Sintoma: ** Você aperta a tecla de atalho, mas nada acontece — nenhum som, nenhum texto.

** Verifique se o observador de arquivos está em execução:**
```bash
pgrep -a type_watcher
```

Se nada aparecer, reinicie Aura:
```bash
./scripts/restart_venv_and_run-server.sh
```

** Verifique se o arquivo gatilho está sendo criado:**
```bash
ls -la /tmp/sl5_record.trigger
```

Se o arquivo nunca for criado, sua tecla de atalho não está funcionando — veja abaixo.

---

# # Problema: tecla de atalho não trabalhando em Wayland

**Symptom:** CopyQ está instalado e configurado, mas pressionando a tecla de atalho faz
Nada numa sessão do Wayland.

**Causa:** As teclas de atalho globais do CopyQ não funcionam de forma confiável em Wayland sem
configuração adicional. Isto afecta o KDE Plasma, o GNOME e outros
Compositores Wayland.

## # Opção 1: Configurações do Sistema do KDE (Recomendado para o Plasma do KDE)

1. Abrir ** Configurações do sistema → Atalhos → Atalhos personalizados **
2. Criar um novo atalho do tipo **Command/URL**
3. Definir o comando como:
   ```bash
   touch /tmp/sl5_record.trigger
   ```
4. Atribuir a sua combinação de teclas preferida (por exemplo, `F9` ou `Ctrl+Alt+Space`)

Opção 2: dotool (Funciona em qualquer compositor Wayland)

```bash
# Install dotool:
sudo pacman -S dotool        # Arch/Manjaro
# or
sudo apt install dotool      # Ubuntu (if available)
```

Em seguida, use o gerenciador de atalhos do seu desktop para executar:
```bash
touch /tmp/sl5_record.trigger
```

Opção 3: ydotool

```bash
sudo pacman -S ydotool
sudo systemctl enable --now ydotool
```

Em seguida, configure seu atalho para executar:
```bash
touch /tmp/sl5_record.trigger
```

## # Opção 4: GNOME (usando configurações dconf / GNOME)

1. Abrir **Configurações → Teclado → Atalhos personalizados **
2. Adicionar um novo atalho com o comando:
   ```bash
   touch /tmp/sl5_record.trigger
   ```
3. Atribuir uma combinação de teclas

Opção 5: CopyQ com correção Wayland

Alguns compositores Wayland permitem que o CopyQ funcione se iniciado com:
```bash
QT_QPA_PLATFORM=xcb copyq
```

Isso força o CopyQ a usar o XWayland, que suporta teclas de atalho globais.

---

# # Problema: O texto aparece mas sem correções

** Sintoma: ** Ditação funciona, mas tudo permanece minúscula, sem correções gramaticais.

** Verifique se a ferramenta de linguagem está em execução:**
```bash
curl -s http://127.0.0.1:8082/v2/languages | head -5
```

Se isto retornar um erro, o Linguagem não está sendo executado. Aura deve começar.
automaticamente — verifique o registro de erros relacionados ao LanguageTool:

```bash
grep -i "languagetool\|LT\|8082" log/aura_engine.log | tail -10
```

** Verificar o log da ferramenta de idioma:**
```bash
cat log/languagetool_server.log | tail -20
```

---

# # Problema: Aura está em DEV MODE

** Sintoma: ** Com `DEV_MODE = 1`, Aura pendura após o primeiro gatilho e pára
A responder.

**Causa:** Alto volume de log de múltiplos threads sobrecarrega o sistema de registro.

**Fix:** Adicionar um filtro de log no `config/filters/settings_local_log_filter.py`:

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

Salve o arquivo — Aura recarrega o filtro automaticamente. Não é necessário reiniciar.

---

# # Problema: plugins.zip Cresce infinitamente / CPU alta

**Symptom:** 100% CPU, ventiladores em velocidade máxima, `plugins.zip` cresce sem parar.

**Causa:** O empacotador seguro está reembalando arquivos em um loop infinito.

**Fix:** Certifique-se de arquivos `.blob` e `.zip` estão excluídos da digitalização timestamp.
Verifique `scripts/py/func/secure_packer_lib.py` em torno da linha 86:

```python
if file.startswith('.') or file.endswith('.pyc') or file.endswith('.blob') or file.endswith('.zip'):
    continue
```

Se esta linha está faltando, adicione-a.

---

# # Problema: Regras Não Disparando

** Sintoma: ** Você dita uma frase de gatilho mas a regra não faz nada.

** Lista de verificação: **

1. A regra está no arquivo correto? (`FUZZY_MAP_pre.py` = antes da ferramenta de linguagem,
   `FUZZY_MAP.py` = após)
2. O ficheiro do mapa está gravado? Aura recarrega ao salvar — verifique o registro
   `Successfully reloaded`.
3. O padrão corresponde ao que o Vosk realmente transcreve? Verificar o registo
   A transcrição em bruto:
   ```bash
   grep "Yielding chunk" log/aura_engine.log | tail -5
   ```
4. O `only_in_windows` está definido e a janela errada está ativa?
5. Será que uma regra mais geral combina primeiro? As regras são processadas de cima a baixo —
   colocar regras específicas antes das regras gerais.

---

# # Coletando Registros para Relatórios de Erros

Ao comunicar um problema, incluir:

```bash
# Last 100 lines of main log:
tail -100 log/aura_engine.log

# Crash output:
cat /tmp/aura_stderr.log

# System info:
uname -a
python3 --version
```

Post para: [GitHub Issues](https://github.com/sl5net/SL5-aura-service/issues)
