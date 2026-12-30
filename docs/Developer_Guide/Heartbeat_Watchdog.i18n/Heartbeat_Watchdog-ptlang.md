> ℹ️ *This is a machine-translated document. In case of discrepancies, refer to the [original document](../Heartbeat_Watchdog.md).*

# Batimentos cardíacos cão de guarda e incidentes instantâneos

# # Finalidade

Detecta quando o processo principal de Aura pára de responder e salva automaticamente informações de diagnóstico para análise posterior.

# # Como funciona o batimento cardíaco

- `aura_engine.py` escreve a data atual do Unix para `/tmp/sl5_aura/aura_engine.heartbeat` a cada 5 segundos (loop principal no `scripts/py/func/main.py`)
- O invólucro de inicialização `scripts/activate-venv_and_run-server.sh` também lê este arquivo para decidir se é necessário reiniciar

# # Roteiro de cão de guarda

- Localização: `scripts/monitoring/heartbeat/watchdog_check.sh`
- Funciona a cada minuto através do cron
- Compara a hora atual com a hora do batimento cardíaco
- Limiar estacionário: 30 segundos (6x o intervalo normal de gravação)
- O estado é monitorado em `scripts/monitoring/state/heartbeat_status` (`ok` ou `stale`) para desencadear um instantâneo apenas na transição de ok a stale, não em cada verificação defasada

Conteúdo do Instantâneo

Na transição para estagnado, o `scripts/monitoring/snapshot/collect_snapshot.sh` escreve um ficheiro com a hora marcada para o `incidents/`:

- Estado do processo (`pgrep -af`)
- Últimas 200 linhas de `log/aura_engine.log`
- Memória (`free -h`) e disco (`df -h`)
- `dmesg` tail (pode falhar com um erro de permissão dependendo da configuração do sistema)
- `uptime`

# # Rotação

`scripts/monitoring/snapshot/rotate_snapshots.sh` mantém os 10 instantâneos mais recentes, excluindo os mais antigos.

# # Ajustando o Limiar

Editar `STALE_THRESHOLD_SECONDS` em `scripts/monitoring/heartbeat/watchdog_check.sh`.

# # Limitação conhecida

`dmesg` pode exigir permissões elevadas em alguns sistemas. Se assim for, a seção dmesg do instantâneo mostra um erro de permissão em vez da saída do log do kernel.

# # Relacionado

`docs/TROUBLESHOOTING.md` tem os passos voltados para o usuário para um batimento cardíaco lento.
