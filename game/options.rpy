## Configurações principais do projeto Data Journey (Ren'Py 8.x)

define config.name = _("Data Journey")
define gui.show_name = True
define config.version = "0.3.0-alpha"
define config.window_icon = "gui/window_icon.png"

define gui.about = _p("""
Visual Novel educativa estilo Guia Mangá sobre Engenharia de Dados na PixelNeko Studios.

Aprenda Algoritmos, Python, SQL, DuckDB, APIs, Workflows e Spark na prática com dados de Starlight Chronicles.
""")

define build.name = "DataJourney"

## Áudio e canais (Vozes em Japonês via auto_voice + clipes curtos)
define config.has_sound = True
define config.has_music = True
define config.has_voice = True

## Acoplamento automático de dublagem futura por ID de linha (pós-script-freeze)
define config.auto_voice = "audio/voice/{id}.ogg"

## Transições padrão
define config.enter_transition = dissolve
define config.exit_transition = dissolve
define config.intra_transition = dissolve
define config.after_load_transition = None
define config.end_game_transition = None

## Comportamento da janela de diálogo
define config.window = "auto"
define config.window_show_transition = Dissolve(.2)
define config.window_hide_transition = Dissolve(.2)

## Preferências padrão (forma oficial Ren'Py 8.x sem conflitar com o objeto preferences)
define config.default_text_cps = 45
define config.default_afm_time = 15

## Habilita o registro do Histórico de Diálogos (_history_list)
define config.history_length = 250

## Diretório isolado de saves
define config.save_directory = "DataJourney-PixelNeko"

## Verificação estrita de propriedades conflitantes em Screen Language (recomendação Ren'Py 8.6+)
define config.check_conflicting_properties = True

## Idioma base = PT-BR (None). Idiomas traduzidos em game/tl/english e game/tl/japanese
define config.default_language = None

## Regras de empacotamento (excluir documentação, testes e metadados de dev)
init python:
    build.classify("**~", None)
    build.classify("**.bak", None)
    build.classify("**/.**", None)
    build.classify("**/#**", None)
    build.classify("**/thumbs.db", None)
    build.classify("**/.gitkeep", None)
    build.classify("**/__pycache__/**", None)
    build.classify("**.pyc", None)
    build.classify("**.pyo", None)
    build.classify("AGENTS.md", None)
    build.classify("HANDOFF.md", None)
    build.classify("CLAUDE.md", None)
    build.classify("dist/**", None)
    build.classify("old-game/**", None)
    build.classify("art/**", None)
    build.classify(".pre-commit-config.yaml", None)
    build.classify("pyproject.toml", None)
    build.classify("requirements-dev.txt", None)
    build.classify("README.md", None)
    build.classify("game/fonts/README.md", None)
    build.classify("openspec/**", None)
    build.classify("docs/**", None)
    ## Gerados na raiz ao rodar o jogo e as ferramentas de QA
    build.classify("ui-snapshots/**", None)
    build.classify("log.txt", None)
    build.classify("game/log.txt", None)
    build.classify("errors.txt", None)
    build.classify("traceback.txt", None)
    build.classify(".agents/**", None)
    build.classify("tests/**", None)
    build.classify("tools/**", None)
    ## Log de playtest: só para desenvolvimento (sem ele, vale o DJNoPlaytestLog)
    build.classify("game/playtest_log.*", None)
    build.classify("game/engines/playtest/**", None)
    build.classify("playtest-logs/**", None)
    ## Atalho do menu para o protótipo do editor digitado
    build.classify("game/prototype.*", None)
    build.classify("game/**.rpy", "archive")
    build.classify("game/**.rpyc", "archive")
    build.classify("game/**.py", "archive")
    build.classify("game/**.png", "archive")
    build.classify("game/**.ogg", "archive")
    build.classify("game/**.ttf", "archive")

    build.documentation("CREDITS.md")
    build.documentation("LICENSE")
