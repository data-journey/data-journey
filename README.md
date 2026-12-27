# Data Journey

![Data Journey — Cover Art](art/promo/cover.png)

> **Visual Novel educativa de comédia e romance *slice-of-life* inspirada na série *Guia Mangá*** — aprenda Engenharia de Dados na prática dentro da **PixelNeko Studios**, usando datasets do RPG Gacha **Starlight Chronicles** (Algoritmos → Python → SQL → DuckDB → APIs → Workflows/DAGs → PySpark).

- **Engine:** Ren'Py 8.x (Python 3 embutido + Screen Language)
- **Plataforma:** PC-first (Windows / Linux / macOS), 100% offline, motores em Python puro (pronto para Web/Android futuro)
- **Idiomas:** Texto/UI em **PT-BR (base)**, **EN** e **JA** | Vozes em **Japonês (JA)** | Código, tabelas e tokens técnicos em **Inglês simples**
- **Classificação:** Livre / 12+

---

## O que baixar e instalar (Pré-requisitos)

### 1. Ren'Py SDK 8.x *(Obrigatório para rodar o jogo e fazer Lint)*
1. Baixe a versão mais recente do **Ren'Py 8.x SDK** em:  
   https://www.renpy.org/latest.html
2. Extraia o arquivo em uma pasta simples (ex.: `C:\renpy-8.x.x-sdk` no Windows).
   - *Não há instalador tradicional — basta executar `renpy.exe` (Windows) ou `./renpy.sh` (Linux/macOS).*
3. Abra o **Ren'Py Launcher**, clique em **Preferências** (*Preferences*) → **Diretório de Projetos** (*Projects Directory*) e selecione a **pasta pai** onde este repositório foi clonado (ex.: `C:\Users\<seu-usuario>\Documents\project`, e **não** a pasta `data-journey` diretamente).
4. Volte à tela inicial e selecione **`data-journey`** na lista de projetos.

### 2. Fonte Oficial `M PLUS 1p` *(Obrigatória para idioma Japonês/CJK; opcional para PT-BR/EN)*
1. Baixe gratuitamente a família **M PLUS 1p** (licença **SIL OFL 1.1**) em:  
   https://fonts.google.com/specimen/M+PLUS+1p
2. Extraia e copie para `game/fonts/`:
   - `game/fonts/MPLUS1p-Regular.ttf`
   - `game/fonts/MPLUS1p-Bold.ttf`

> **Fallback automático:** enquanto esses `.ttf` não estiverem em `game/fonts/`, o jogo usa automaticamente a fonte `DejaVuSans.ttf` embutida no Ren'Py para abrir sem erro (mas caracteres japoneses exigem `M PLUS 1p`).

### 3. Python 3.10+ *(Opcional para jogar; obrigatório para rodar testes unitários)*
Os motores educativos em `game/engines/` são 100% Python puro e testados fora do Ren'Py usando a biblioteca padrão (`unittest`), sem nenhuma dependência externa (`pip install` não é necessário).
- Baixe em https://www.python.org/downloads/ ou gerencie via `pyenv`.
- Se usar `pyenv`, lembre-se de ativar uma versão (ex.: `pyenv global 3.12.10`).

---

## Como rodar e validar (QA Gate)

### Rodar o jogo no Ren'Py Launcher
1. Selecione **`data-journey`** em **Projetos**.
2. Clique em **Checar Script (Lint)** para verificar sintaxe, telas e referências.
3. Clique em **Executar Projeto** para abrir o jogo.

### Rodar os testes unitários dos motores Python
Na raiz do repositório:

```bash
python -m unittest discover -s tests -v
```

---

## Documentação para quem desenvolve

Comece por **[`docs/`](docs/README.md)**: como o projeto funciona, como escrever e ajustar as falas dos desafios ([roteiro](docs/roteiro.md)), como a [micro-engine](docs/micro-engine.md) funciona e como [criar um capítulo](docs/capitulos.md), além de quais [agentes e skills](docs/agentes-e-skills.md) podem ajudar.

---

## Estrutura do Repositório

```text
data-journey/
├── game/                    # Projeto Ren'Py 8.x
│   ├── script.rpy           # Ponto de entrada (label start)
│   ├── options.rpy          # Configurações de build, áudio e i18n
│   ├── gui.rpy              # Paleta Mangá Moderno Colorido e tipografia
│   ├── screens.rpy          # Telas base (diálogo, menus, preferências/acessibilidade)
│   ├── state/               # Variáveis mutáveis Save-Safe (default) e personagens
│   ├── chapters/            # Roteiros isolados por capítulo (.rpy)
│   ├── screens/             # Telas customizadas (Guia Mangá, Caderno, Notebook)
│   ├── engines/             # Motores 100% Python puro (zero dependência de renpy.*)
│   │   └── screenplay/      # Roteiro: todas as falas dos desafios, 1 arquivo por capítulo
│   ├── images/              # Cenários, sprites, painéis e placeholders
│   ├── audio/               # BGM, SFX e clipes de voz em japonês
│   ├── fonts/               # Tipografia oficial M PLUS 1p
│   └── tl/                  # Traduções nativas (english/, japanese/)
├── tests/                   # Testes unitários Python (unittest)
├── docs/                    # Manual para humanos: como funciona e como fazer (roteiro, engine, capítulos)
├── openspec/                # Fonte única da verdade (GDD vivo, specs, changes e tasks)
├── .agents/skills/          # Skills reutilizáveis de Game Design, Storytelling e Ren'Py
├── AGENTS.md                # Regras de arquitetura, narrativa e QA do repositório
├── CREDITS.md               # Registro obrigatório de licenças e ativos de terceiros
└── LICENSE                  # Apache License 2.0 (código e motores)
```

---

## Licenciamento Dual

- **Código-fonte e motores educativos** (`game/engines/`, infraestrutura e scripts de sistema): **Apache License 2.0** (ver [LICENSE](LICENSE)). As falas e os textos didáticos em `game/engines/screenplay/` e `game/engines/data/glossary_ch00.py` ficam **fora** da Apache 2.0: são conteúdo criativo.
- **Conteúdo criativo original** (roteiro, personagens, universo *PixelNeko Studios* / *Starlight Chronicles*, arte definitiva e áudio original): **Todos os Direitos Reservados**.
- **Ativos de terceiros:** todos os créditos e termos de uso ficam registrados em [CREDITS.md](CREDITS.md).
