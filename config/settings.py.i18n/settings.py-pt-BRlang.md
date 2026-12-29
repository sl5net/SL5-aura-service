> ℹ️ *This is a machine-translated document. In case of discrepancies, refer to the [original document](../settings.py.md).*

# config/settings.py
# ===============================================================================
# CONFIGURAÇÃO DEFAULTA — NÃO EDITE DIRECTAMENTE!
# ===============================================================================
# As alterações neste arquivo serão sobrescritas no git pull/update.
# Além disso, se config/settings local.py existir, as edições aqui não terão EFEITO.
#
# COMO CONFIGURAR:
Copiar config/settings local.py Exemplo.txt para config/settings local.py
Edite seus valores dentro de config/settings local.py (ignorado por Git)
# ===============================================================================

Importar os

a partir de scripts.py.func.determinar a importação atual do usuário determinar o usuário atual


OPÇÃO DE INÍCIO DO SERVIÇO = 0
#Opção 1: Inicie o serviço somente quando houver uma conexão de internet.
Ajustado falso, para "silêncio"
#Opção 11: experimental: O sistema será reiniciado em 8 segundos quando estiver offline.


PALAVRA DE ACORDO ENÁVEL = Verdadeiro
Durante uma sessão de gravação activa,

# dizendo "Telescópio" alterna o sistema entre estado ativo e suspenso.
# Auto-iniciar wake-word ouvindo após a carga dos modelos (sem chave de gatilho necessária).
ACORDAR PALAVRA AUTO START = Verdadeiro
# Quando ACORDAR WORD AUTO START=True, comece em estado suspenso (icon de pausa âmbar).
PALAVRA DE ACORDO COMEÇA SUSPENDIDA = Verdadeiro

usuário atual, = determinar usuário atual()
print( f'hi, olá, bem- vindo: {usuário atual}')
usuário atual = nome de usuário = NAME DO UTILIZADOR = str(usuário atual) # fallbacks

# Definir para Verdadeiro para desativar certas verificações de produção para o desenvolvimento local
# por exemplo, a aplicação do script.
# MODELO DEV = 1 # .. Requer filtro LOG SOMENTE! Ver docs/dev setup.md
MODELO DEV = 0
MODELO DEV todo o processamento = 0
DEV MODE mostrar as coisas do título da janela = 0
MODELO DEV mostrar quando o mapa privado foi encontrado = 0
Memória do DEV MODE = 0
Processamento zip DEV MODE = 0

# --- Configurações de entrada ---
# O padrão para X11 é 'xdotool'. O padrão para Wayland é 'dotool'.
# Defina isso como "dotool" se você tiver problemas de layout no X11.
# Comente-o para usar o padrão do sistema.
x11 input method OVERRIDE = "dotool" #intall examples: 1: pamac build dotool , yay -S dotool 2: sudo gpasswd -a $USER input 3: echo 'KERNEL=="uinput", GROUP="input", MODE="0660", OPTIONS+="static node=uinput""' sudo tee /etc/udev/rules. d/80-dotool.rules 4: sudo udevadm control --reload-rules && sudo udevadm gatilho 5: reloggin

# x11 método de entrada OVERRIDE = ''# fallback é xdotool. Por exemplo, quando não definir o dotool

# teste:
# Dotoold #
# eco "type hello"

soundMute = 1 # 1 é realmente recomendado. Saber quando termina a gravação.
somUnMute = 1
soundProgramLoaded = 1

DETECÇÃO DE LÍNGUA AUTO ENÁVEL = Falso # Deprecado . Melhor colocá-lo em falso

# --- Configurações de notificação ---
# O padrão para novos usuários é o nível mais verboso.
NÍVEL DE NOTIFICAÇÃO = 1 # 0=Silêncio, 1=Essencial, 2=Verbose


Sobreposição de Gravação (OSD)
RECORDANDO OVERLAY ENABLED = Verdadeiro
REGISTANDO OVERLAY TOPMOST = Verdadeiro
REGISTO DA POSIÇÃO DE EMPRESAS = "tr" # "tr" ou "bl"
REGISTANDO MODELO DE IDLE POR CURSO = "escondido" # "escondido" ou "pentágono"

RECORDANDO DIMENSÃO DE EXCESSÃO = 36
# RECORDANDO OVERLAY wake WORD HINT = "active" # "active", "sempre" ou "off"
RECORDANDO OVERLAY WORD HINT = "sempre" # "ativo", "sempre" ou "desligado"
TEXTO DA PALAVRA DE ACORDO REGISTANTE = "Telescópio"


EXIBIR A PROCURA NO INÍCIO = Verdadeiro
ENCERRAMENTO FECHADO EM ABERTO = Falso

SINATURA COOLDOWN = 50 # 600

# (os símbolos e ícones são provavelmente cortados mais tarde por )
# Às vezes, por exemplo, tique: excluído: Nightbot: @seeh74 -> Desculpe, você não pode postar links sem permissão!
#Aura SL5.de/Aura
assinatura=' #FreedomLadder #FSF #SL5Aura SL5.de/Aura

# assinatura='.SL5net
#signatur='Γι[] SL5net Aura
#signatur='.SL5net Aura'
# Signatur='
Este l é invisível em gemini
#signatur='.SL5'de.Aura'
Eu gosto disto 11.11.25 09:58 Ter
#agora (original: 'agora', ).
Eu gosto disto 11.11.25 09:58
assinatura=''
assinatura='lsL5net
signatur1=f'{signatur}' # (Desenvolvido por

PREFIXAÇÕES LÍNGUAS = {
    "pt-br": "Tradução de Voz",
    "pt": "Tradução Voz",
    "ar": """"""
    "Sim": "Sim",
    "de": "tradução linguística",
    "DEFAULT": # Fallback
}




# Formato: { "Padrões Regix": ( "Texto da Assinatura", Cooldown in Seconds ) }
SINATURA = {
    r"0 a\.d\.": ("SL5net >> Aura", 14401), # 14401 = 4 h + 1 seg :D autocivp/moddata/autocivP IconNameS README.txt
    r"Matrix"Discórdia": (**SL5net  ́Aura", 3600), # 1 hora para o chat
    r"Outlook": ("-- Enviado via Aura --", 86400), # 1 dia para e-mails
    r"\'gmail": (", 86400), # 1 dia para e-mails
    *Google AI Studio
    r.*": ("* [SL5net Aura], 1800) # 30 Min Fallback

}

MOTOR DE TRADUÇÃO = "trans" # "trans" (online) ou "argos" (offline)
OBSERVAÇÃO DA TOOL DE TRADUÇÃO = Verdadeiro

# --- Configuração da atualização (se DEV MODE = 0) ---
Opções:
# "compromissos" - Verifique se cada novo commit em seu branch (noturno/desenvolvimento)
# "releases" - Verifique apenas as versões oficiais do GitHub (estável)
Falso - Desactivar as verificações de actualização (por omissão offline)
VERIFICAÇÃO PARA ATUALIZAÇÕES NO ESTADO = "compromissos"

# --- Modelo de linguagem Pré-carregando ---
# Uma lista de nomes de pastas do modelo Vosk para pré-carregar na inicialização se a memória permitir.

PRELOAD MODELOS = ["vosk-model-de-0.21", "vosk-model-en-us-0.22"] # por exemplo ["vosk-model-de-0.21", "vosk-model-en-us-0.22"]
# MODELOS PRILOA = ["vosk-model-de-0.21"]
# MODELOS PRILOA = ["vosk-model-de-tuda-0.6-900k"]

if current user == 'SL5.de':
    MODELOS DE PRELOAD = ["vosk-model-de-0.21"]


if os.environ.get('CI') == 'true':
    # Em IC alwais use o modelo inglês menor
    MODELOS DE PRELOAD = ["vosk-model-pequeno-en-us-0.15"]


LOWERCASE WINDOW TÍTULOS = Verdadeiro # Definir como Falso para permitir a correspondência de janelas sensíveis a maiúsculas


# config/settings.py

# ============================================================
Configuração do Texto- para- Fala (TTS)
# ============================================================
# Comutador mestre para o subsistema TTS (0 = desativado, 1 = habilitado)
TTS DE APOIO À PLUGINA ENABLED = 1

SELEÇÃO DE MOTORES PRIMÁRIOS:
USO COMO ESPAÇO PRIMÁRIO = «Piper»

# --- Piper Server Connection (facultativo: usado quando se usa como SPEAK PRIMÁRIO = 'Piper') ---
PATH = "~/projects/py/TTS"
HOST DE SERVIÇO DE PIPER = " 127.0.0.1"
PORTO DE SERVIÇO DE PIPER = 5002
URL do servidor PIPER = f"https://{PIPER SERVER HOST}:{PIPER SERVER PORT}/speak"
# URL do servidor PIPER = f"https://{PIPER SERVER HOST}:{PIPER SERVER PORT}/speak"
# Timeout Server-response (em Sec):
TEMPO DE SERVIÇO DE PIPER = 2.0

Retalho secundário do fornecedor Piper (Protocolo Wyoming)

HOST DE CARRINHO = " 127.0.0.1"
PORTO DE CARRINHO

--- General Fallback ---
# Fallback to espeak se Piper não puder ser alcançado (0 = desativado, 1 = habilitado)
USO ESPEAK FALLBACK = 1
APLITUDE DE CAIXA ESPEAK = 80


ORIENTAÇÃO DE AUDIO ENABLED=True

Método INPUT="dotool"

TRINO ENABLED = Falso

# Admin Gateway: serviço FastAPI leve em ADMIN GATEWAY PORT.
# Quando habilitado, permanece sempre ligado e gera a interface de administração do Streamlit sob demanda.
#Permite acesso de início frio via bookmark do navegador sem inicialização manual.
ADMIN GATEWAY ENABLED = Verdadeiro
ADMIN GATEWAY PORT = 8830

# resultados de texto que são armazenados em seu computador pode possivelmente ler por outros usuários em seu computador.
Onde você gostaria de armazenar cache não criptografada? Por exemplo, em Linux você pode usar o diretório temporário, que é automaticamente excluído se o computador foi reiniciado (original: 'em Linux, por exemplo, você pode usar o diretório temporário que é automaticamente excluído quando o computador reinicia').

# É possível manter os dados criptografados se você colocar uma pasta criptografada config/maps/ yourdata nela, que só é criptografada em um zip criptografado e não em uma cópia aberta lá.
# Esta pasta é automaticamente descompactada antes de usar (original: 'esta pasta é automaticamente descompactada'). Se você não os quer por um tempo, você tem que excluí-los você mesmo.
caminho dinheiro não criptografado = 'dados'




# --- Servidor Linguagem Tool ----
# Definir como Verdadeiro para usar um servidor LT existente. Por sua conta e risco!
# A aplicação não iniciará seu próprio servidor e não irá parar o externo.
USO LÍNGUA EXTERNA = Falso # Padrão: Falso

URL para o servidor externo se a opção acima for Verdadeiro.
URL LÍNGUATOOL EXTERNA = "http://127.0.0.1:8081"

# config/settings.py
# Configurações para o nosso servidor interno (se usado)


# --- Configurações de Correção de Texto ---
# Estes controles dicionário quais categorias de regras LinguagemTool são habilitados.
# A aplicação irá usar estas configurações para ativar/desativar categorias de regras
# ao verificar texto. Defina uma categoria para false para ignorar suas sugestões.

Se verdadeiro chamar iterativamente todas as regras
modo padrão é tudo = Verdadeiro

# LT SKIP RATIO THRESHOLD = 20
LT SKIP RATIO THRESHOLD = 4
"""
Explicação da lógica da razão
razão = comprimento de texto original / fez uma mudança: Calcula quantos caracteres (em média) correspondem a uma mudança.

if ratio < lt skip ratio liminar: Se a proporção é baixa (menos do que o limiar seguro), nós pulamos Linguagem.
"""

mostrar PLUGINAS ENABLED = Verdadeiro

mostrar PLUGINAS DISABLED = Verdadeiro



PLUGINAS APLICÁVEIS = {
    "ações padrão/contar alto": falso,
    "Ações padrão/wikipedia local": Falso,
    Verdade.
    "vazio de todos": falso,
    1 recolher treinamento incomparável: Verdadeiro,
}

# Exclusões globais opcionais de regra/plugin (wildcards, 're:...', '!' permite sobreposições, '@timeout:Ns', '@event:...')
REGRAS EXCLUSAS = []


# Conta alto #



# precisa de reiniciar. implementado na parte python:
ADD TO SENCTENCE = ". "
# definir ADD TO SENCTENCE = "" quando você não quer.

Utilização do REPLANEAMENTO FILE4 = Verdadeiro
FILE4REPLACEMENT AUTORIZADO TRAVERSAL DE PATH = Falso
FILE4REPLACEMENT AUTORIZADO PREFIXES = ('-', '.') # lista vazia/Nenhum = permitir qualquer tipo de líder não alfa. O padrão é ('-', '.')
PREFIXAÇÕES DE REPLANEAMENTO DO FILE4
    "/etc",
    "/proc",
    "/dev",
    "/var/lib",
    "/raiz",
    "C: Janelas"
    "C:\\ Ficheiros de Programa",
)

REMOVER ESPAÇOS ENTRE NÚMEROS = 0
# ou verifique as regras na parte inferior: # config/maps/plugins/números para dígitos/en-DE/FUZZY MAP pre.py

# Gravação e Transcrição
VINHO TEMPO SUSPICIAL = 90
THRESHOLD SUSPICIAL = 3


# O padrão é SYSTEM DEFAULT, pode ser definido como um inteiro (índice de dispositivo)
Ou uma corda

Selecione a fonte de entrada de áudio para o motor STT:
# ------------------------------------------------
Nenhum:
# Modo padrão. Usa o dispositivo de entrada padrão do sistema (por exemplo, seu fone de ouvido).
#
"AUDIO UNIFICADO INPUT:
# Modo avançado somente Linux. Captura tanto o microfone como a área de trabalho
# áudio (uso externo de aura, sistema, rádio, TV ... sons) simultaneamente.
# Cria um "Sink Unificado" virtual e gerencia o roteamento automaticamente
# via 'pactl' (PulseAudio/PipeWire).
No Linux, isto irá ligar temporariamente as suas fontes de áudio.

REGISTO DO TEMPO = 12
# TEMPO DE PAusa ESPÉCIA = 0,6


TEMPO DE ESPERANÇA INICIAL = tempo de silêncio inicial
# TEMPO DE PAusa ESPÉCIA = 2.0 # Padrão
TEMPO DE PAusa ESPÉCIA = 1
# TEMPO DE PAusa ESPÉCIA = 999999
# Valor padrão: 2


DISPOSITIVO DE AUDIO INPUT = DEFÁULTO DE SISTEMA
# AUDIO INPUT DEVICE = "MIC E DESKTOP"
Tempo de espera = 12
# TEMPO DE PAZ ESPÉCIA = 5

# pode definir se você quiser ter gravação permanente
# Limite de segurança (segundos) para o modo padrão (ignorado se ENAble WORD = True).
TEMPO DE REGISTO MAX = 60.0

# Limite rígido (segundos) para wake-word/modo persistente (6h); 0 ou Nenhum desabilita.
WORD WORD MAX RECORDING timeout = MAX RECORDING timeout * 60 * 6



"Fale o tempo de pausa"
# Lever a acelerar visivelmente Aura:
# tempo de resposta (alavanca de chave): Menos SPEECH PAUSE TEMPOUT em configurações local.py
# (por exemplo, 0,5 ou 0,8). Aura começa a processar mais cedo após uma sentença, sentindo
# Imediatamente “Snappy”.



TAXA DE AMOSTRAS = 16000

Sistema
THRESHOLD CRÍTICO MB = 1024 * 2

PORTO LÍNGUATOOL = 8082

# 8081 é para por exemplo usado para LG por Eloquent. antes era 8082

Configuração do Servidor LinguageTool
LINGUAGEMTOOL BASE URL = f"http://127.0.0.1:{LANGUAGEMTOOL PORT}"
LINGUAGEMTOOL VERIFICAR URL = f" {LAGUAGEMTOOL BASE URL}/v2/verificar
LINGUAGEMTOOL PATH RELATIVO = "LanguageTool-6.6/languagetool-server.jar"

Modo de Revisão do Scratchpad (buffer estilo Eloquente com correções interativas)
# experimental (s, 11.9.'26 21:34 Fri)


# Bypassed durante AURA SElf ENSAIO RUNNING ou CLI / saída dir sobreposição (funciona com DEV MODE = 1)
# Regras de jogo completo no FUZZY MAP pré-passear Scratchpad e injetar diretamente (por exemplo, comandos / formulários).
# Ditação normal, regras FUZZY MAP, e rota de texto não-fullmatch para Scratchpad.
# CLI/API requisições com saída dir sobreposição sempre ignorar Scratchpad.
MODELO DE REVISÃO DE SCRATCHPAD ENABLED = Verdadeiro
# MODELO DE REVISÃO DE ESCRATPAD ENABLED = Falso

# Modo inicial da ferramenta de linguagem para Scratchpad: "sync"
SCRATCHPAD INICIAL LT MODE = "assync"


NOTIFY SEND PATH = "/usr/bin/notify-send"
XDOTOOL PATH = "/usr/bin/xdotool"

TRIGGER FILE PATH = "/tmp/sl5 record.trigger"

Caminho Java Auto- detectado
# JAVA PATH EXECUTÁVEL = r"/usr/bin/java"

# não precisa de reiniciar. implementado na parte sh. Implementos TODO para janelas:
# use. para todas as janelas. Outros exemplos:
# AUTO ENTRAR APÓS DICTAÇÃO REGIX APPS = "."
AUTO ENTRAR APÓS DICTAÇÃO REGEX APPS = "(ExemploAplicaçãoQueNão Existe)"
Implemento TODO para janelas


Caminho Java Auto- detectado
JAVA PATH EXECUTÁVEL = r"/usr/bin/java"

LOG delete na inicialização = Verdadeiro
LOG in autoteste = Falso

# Modo variante do gatilho: "aura e auri"
AURA VARIANT MODE = "aura e auri"

