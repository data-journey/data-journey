# Créditos e Licenças — Data Journey

## Licenciamento Dual do Projeto

- **Código-fonte e Motores Educativos** (`game/engines/`, infraestrutura e scripts de sistema): licenciados sob **Apache License 2.0** (ver `LICENSE`).
- **Conteúdo Criativo Original** (roteiro, diálogos, personagens, universo *PixelNeko Studios* / *Starlight Chronicles*, arte final e áudio original): **Todos os Direitos Reservados** ao criador do projeto.
- **Ativos de Terceiros:** cada fonte, música, efeito sonoro, pacote visual ou voz sintética segue estritamente sua licença de origem listada na tabela abaixo.

---

## Registro de Ativos de Terceiros

| Categoria | Ativo / Arquivo | Origem / Autor | Licença | Uso / Observações |
| :--- | :--- | :--- | :--- | :--- |
| **Tipografia** | `game/fonts/MPLUS1p-Regular.ttf`, `game/fonts/MPLUS1p-Bold.ttf` | M+ FONTS / Google Fonts | SIL Open Font License 1.1 (OFL) | Fonte principal Latin (PT-BR/EN) + CJK (JA). Fallback automático para `DejaVuSans.ttf` embutida no Ren'Py enquanto não baixada. |
| **Tipografia Mono** | `DejaVuSansMono.ttf` | Embutida no Ren'Py SDK | Bitstream Vera / DejaVu License | Código, identificadores técnicos e tabelas em inglês simples. |
| **Placeholders** | `game/images/placeholders.rpy` | Gerados via Ren'Py (`Composite`/`Solid`) | Apache 2.0 | Temporários para Fases 2B–3; substituíveis por PNGs finais sem alterar roteiro. |

> **Regra obrigatória:** nenhum asset externo (sprite, cenário, BGM, SFX ou voz VOICEVOX) pode ser adicionado à pasta `game/` sem antes ter sua origem, autor e termos comerciais registrados nesta tabela.
