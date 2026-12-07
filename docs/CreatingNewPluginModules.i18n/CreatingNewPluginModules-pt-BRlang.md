> ℹ️ *This is a machine-translated document. In case of discrepancies, refer to the [original document](../CreatingNewPluginModules.md).*

## Criando Novos Módulos de Plugin ( docs/CreatingNewPluginModules.md )

Nosso framework usa um poderoso sistema de descoberta automática para carregar módulos de regras. Isso torna a adição de novos conjuntos de comandos simples e limpa, sem a necessidade de registrar manualmente cada novo componente. Este guia explica como criar, estruturar e gerenciar seus próprios módulos personalizados.

### O Conceito Central: Módulos Baseados em Pastas

Um módulo é simplesmente uma pasta dentro do diretório `config/maps/`. O sistema escaneia automaticamente este diretório e trata cada subpasta como um módulo carregável.

Guia passo a passo para criar um módulo

> ** Dica Rápida (`Ctrl+N` em Pesquisa Interativa de Regras):** No Linux, você pode pressionar `Ctrl+N` em `run_rule.sh` / `search_rules.sh` para gerar automaticamente uma regra de projeto com escopo de janela de seu prompt atual em `config/maps/_privat/quick_rules/<app>/<lang>/FUZZY_MAP_pre.py` (incluindo arquivos `__init__.py`, `_common_meta` e `# EXAMPLE:`) e abri-la diretamente em seu editor. Ver [Interactive Rule Search & Run](.././Feature_Spotlight/Interactive_Rule_Search_and_Run.i18n/Interactive_Rule_Search_and_Run-pt-BRlang.md).

Siga estes passos para criar um novo módulo, por exemplo, para segurar macros para um jogo específico.

**1. Navegue para o diretório de mapas * *
   Todos os módulos de regra residem na pasta `config/maps/` do projeto.

Criar sua pasta do módulo * *
   Criar uma nova pasta. O nome deve ser descritivo e usar sublinhados em vez de espaços (por exemplo, `my_game_macros`, `custom_home_automation`).

Adicionar Subpastas de Idiomas (Passo Crítico)**
   Dentro de sua nova pasta de módulo, você deve criar subpastas para cada idioma que você pretende suportar.

   *   ** Convenção de Naming:** Os nomes destas subpastas ** devem ser códigos de idioma-locale válidos**. O sistema usa esses nomes para carregar as regras corretas para a linguagem ativa.
   *   ** Exemplos Correctos:** `de-DE`, `en-US`, `en-GB`, `pt-BR`
   *   ** Aviso: ** Se você usar um nome não padrão como `german` ou `english_rules`, o sistema irá ignorar a pasta ou tratá-la como um módulo separado, não específico da linguagem.

Adicione seus arquivos de regras * *
   Coloque seus arquivos de regras (por exemplo, `FUZZY_MAP_pre.py`) dentro da subpasta de idioma apropriada. A maneira mais fácil de começar é copiar o conteúdo de uma pasta de módulo de idioma existente para usar como modelo.

### Estrutura de Diretório de Exemplo

```
config/
└── maps/
    ├── standard_actions/      # An existing module
    │   ├── de-DE/
    │   └── en-US/
    │
    └── my_game_macros/        # <-- Your new custom module
        └── de-DE/             # <-- Language-specific rules
            └── FUZZY_MAP_pre.py

        ├── __init__.py        # <-- Important: This Empty File must be in every Folders!!
            
```

### Gerenciando Módulos na Configuração

O sistema foi projetado para exigir configuração mínima.

#### Ativando Módulos (O Padrão)

Os módulos estão **ativados por padrão**. Enquanto uma pasta de módulo existir em `config/maps/`, o sistema irá encontrá-la e carregar suas regras. **Você não precisa adicionar uma entrada ao seu arquivo de configurações para ativar um novo módulo.**

#### Desativando Módulos

Para desativar um módulo, você deve adicionar uma entrada para ele no dicionário `PLUGINS_ENABLED` dentro do seu arquivo de configurações e definir seu valor como `False`.

(Opcional) Para Verdadeiro/Falso, você também pode usar 1/0. No entanto, isso é incomum e pode reduzir a legibilidade.

**Exemplo (`config/settings.py`):**
```python
# A dictionary to explicitly control the state of modules.
# The key is the path to the module relative to 'config/maps/'.
PLUGINS_ENABLED = {
    "empty_all": False,

    # This module is explicitly enabled.
    "git": True,

    # This module is also enabled. Second Parameter is per default True. Not False means True.
    # "wannweil": False,

    # This module is explicitly disabled.
    "game": False,

    # This module is disabled by other rule
    "game/game-dealers_choice": True,

    # This module is disabled by other rule
    "game/0ad": True,
}


```
Notas de Desenho Importantes

*   ** Comportamento padrão: Nenhuma entrada é igual a `True`*
    Se um módulo não estiver listado no dicionário `PLUGINS_ENABLED`, ele é considerado **active** por padrão. Este design mantém o arquivo de configuração limpo, pois você só precisa listar as exceções.

*   Shorthand para habilitar *
    Seu sistema de configuração também entende que listar uma chave de módulo sem um valor implica que ela está habilitada. Por exemplo, adicionar `"wannweil"` ao dicionário é o mesmo que adicionar `"wannweil": True`. Isso fornece uma abreviação conveniente para permitir módulos.
    
    (Opcional) Para Verdadeiro / Falso, você também pode usar 1/0. No entanto, isso é incomum e pode reduzir a legibilidade.

*   **Desactivar os Módulos Pais:** O comportamento pretendido é que desactivar um módulo pai deve          
    Desactivar automaticamente todos os seus módulos filhos e subpastas linguísticas. Por exemplo, a configuração do `"standard_actions": False` deve impedir o carregamento do `de-DE` e do `en-US`. (27.10.'25 Mon)
    
*   * Gol * *
    O objectivo é melhorar ainda mais este sistema. Por exemplo, fornecendo uma maneira para que as configurações do módulo filho sejam respeitadas mesmo que o pai esteja desativado, ou introduzindo regras de herança mais complexas. (27.10.25 seg)


    
    
    
t1- É realmente muito mais fácil e conveniente destacar o controle através dos comandos de voz diretamente nesta seção de documentação [1].

t2- Extendemos o rascunho com uma descrição clara dos comandos chave ou controle de voz (como “Aura, ligue / desligue o modo de aprendizagem”) e explicamos brevemente como `toggle_learning.py` automatiza o animal desligado e de renda [2].


Habilitando o Modo de Aprendizagem (Formação Inigualável)

Para permitir que seu módulo personalizado aprenda automaticamente frases não reconhecidas quando o "Modo de aprendizagem" estiver ativo, você pode adicionar uma regra catch-all no **muito inferior** de sua lista `FUZZY_MAP_pre`.

Esta regra invoca o plugin de treino incomparável quando nenhuma outra regra específica no seu ficheiro corresponde:

```python
    # --- Training-Plugin (dynamically toggled by the learning mode) ---
    (f'{str(__file__)}', r'^(.*)$', 10, {
        'on_match_exec': [SL5NET_AURA_PROJECT_ROOT / 'config' / 'maps' / 'plugins' / '1_collect_unmatched_training' / 'collect_unmatched.py']
    }),
```

O plugin de treinamento usa `f'{str(__file__)}'` para localizar seu arquivo e automaticamente adicionar a frase não reconhecida ao primeiro grupo de regras disponível (como seu grupo de comando principal).

Alternando o modo de aprendizagem através de comandos de voz

Em vez de editar arquivos manualmente, a maneira mais confortável de gerenciar este recurso é através de comandos de voz embutidos:

*   **Ativar:**Diga *"Aura, modo de aprendizagem em"* ou *"Aura, iniciar o modo de aprendizagem"*.
*   ** Desactivar:** Dizer *"Aura, modo de aprendizagem desligado"* ou *"Aura, parar o modo de aprendizagem"*.

Esses comandos disparam `toggle_learning.py` nos bastidores, que automaticamente comenta ou descomenta as linhas catch-all através de seus arquivos de mapa ativos.
    
    
    
    
Dica: Depois de definir seus padrões de regex, execute `python3 tools/map_tagger.py` para gerar automaticamente exemplos pesquisáveis para as ferramentas CLI. Consulte [Map Maintenance Tools](../Developer_Guide/Map_Maintenance_Tools.i18n/Map_Maintenance_Tools-pt-BRlang.md) para detalhes. *

