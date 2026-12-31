# Delta Spec: Etapa Fase 4B — Polimento e Demo Pública M1 (`ch00-m1-demo-release` / Gate 3B)

## Propósito

Especificar todos os critérios objetivos de polimento audiovisual, playtest cego do *Fun Risk*, localização pós-*script freeze*, créditos legais e empacotamento limpo (Tasks `4.4` e `4.5`) necessários para transformar o Vertical Slice jogável (Gate 3A) na **Demo Pública M1 no itch.io** (Gate 3B).

---

## ADDED Requirements

### Requirement: Tipografia CJK+Latin Oficial e Áudio Temporário Licenciado (`4.4`)

Antes de abrir a Demo M1 para testadores externos:
- Os arquivos `MPLUS1p-Regular.ttf` e `MPLUS1p-Bold.ttf` (SIL OFL 1.1) DEVEM estar instalados em `game/fonts/`, eliminando 100% dos glifos quebrados (`□□`) no idioma Japonês (`言語`, menus e feedback).
- Efeitos sonoros (`game/audio/sfx/`) DEVEM estar integrados antes do playtest. As trilhas de escritório e desafio (`game/audio/bgm/`) entram antes da publicação, não travam o playtest, e as duas coisas DEVEM ficar com volume equilibrado e obrigatoriamente registrados em `CREDITS.md` (origem, autor, licença e termos comerciais).

#### Scenario: Validação visual da fonte M PLUS 1p no idioma Japonês
- **GIVEN** que `MPLUS1p-Regular.ttf` e `MPLUS1p-Bold.ttf` estão presentes em `game/fonts/`
- **WHEN** o jogador seleciona `JA` no Menu Principal ou em Preferências
- **THEN** todos os caracteres em Hiragana, Katakana e Kanji (incluindo `言語`) DEVEM renderizar limpos sem quadrados ausentes (`□□`)

---

### Requirement: Protocolo de Playtest Cego, Prontidão Visual e Validação do *Fun Risk* (`4.4`)

Seguindo `game-lifecycle.md` e `openspec/specs/game-concept/spec.md`, a validação do Capítulo 0 DEVE distinguir claramente o teste estrutural (placeholders) da validação pública do *Fun Risk*:
- **Playtest Alpha (Placeholders Geométricos):** pode ser feito com amigos/devs para validar fluxo, clareza da UI, dicas e ausência de bugs antes de investir em arte.
- **Playtest Cego de Demo Pública M1 (5 iniciantes com zero contexto):** roda no computador do facilitador, **antes** de qualquer publicação. Para medir de verdade humor, empatia por Yara/Lia e *Fun Risk*, a build testada DEVE incluir pelo menos **1 set visual mínimo reconhecível** (sprites MVP de Yara e Lia + 2 cenários + 4 diagramas visuais do Guia Mangá), **ou** ser apresentada como **Protótipo Técnico / Alpha Playtest**.
- **Trava de publicação (aprovada em 2026-12-25, `G3A-D2`):** enquanto o Gate 3B estiver aberto, toda build no itch.io DEVE sair rotulada como **Alpha Playtest / Protótipo Técnico**, e o job `itch` do CI NÃO DEVE enviar versão final, só as de teste com sufixo (revisto em 2026-12-31; requisito `G3A-P1` de `fix-ch00-gate-3a`).
- Observar sem intervir ou explicar comandos durante cada sessão e registrar as observações anonimizadas em `openspec/changes/bootstrap-chapter-0-prototype/playtest-log.md` (usando o template de `gdd-templates.md`).
- **Critérios de aprovação do *Fun Risk*:**
  - Os 7 cortes de `playtest-log.md` (fonte única: conclusão, duração, humor, gancho, compreensão, clareza e clima).
- Ajustar UI, dicas ou ritmo do texto com base nas observações antes de congelar o roteiro.

#### Scenario: Correção orientada por evidência no playtest cego
- **GIVEN** que 2 ou mais testadores hesitam por mais de 10 segundos na tela `laptop_challenge` sem entender como alterar uma regra
- **WHEN** o log de playtest é consolidado
- **THEN** a equipe DEVE ajustar a sinalização visual da UI (ex.: rótulo/dica de clique) e revalidar antes de declarar *script freeze*

---

### Requirement: *Script Freeze*, Localização EN/JA e Clipes Curtos de Voz JP (`4.5`)

Somente **após** o *script freeze* do Capítulo 0 em PT-BR, numa **atualização depois da demo M1** (decisão de 2026-12-26; não trava o Gate 3B):
- Gerar e revisar as traduções completas de `ch00_prologue.rpy` em `game/tl/english/` e `game/tl/japanese/`, preservando os identificadores técnicos sempre em Inglês simples (`rarity`, `"LOCK_SSR"`, `"KEEP"`, `"SELL"`).
- Adicionar a tabela MVP de clipes curtos de voz JP (`game/audio/voice/yara_<tag>.ogg` e `lia_<tag>.ogg` via VOICEVOX ou gravação licenciada), registrando **explicitamente** em `CREDITS.md` o nome de cada voz e seus termos de uso comercial.

#### Scenario: Troca de idioma durante o Capítulo 0 congelado
- **GIVEN** que o roteiro do Capítulo 0 passou por *script freeze* e as traduções EN/JA foram integradas
- **WHEN** o jogador alterna entre `PT-BR`, `EN` e `JA` durante o Prólogo
- **THEN** diálogos, painéis *Guia Mangá*, dicas e feedbacks DEVEM atualizar no idioma selecionado
- **AND** os códigos `"LOCK_SSR"`, `"KEEP"` e `"SELL"` DEVEM permanecer inalterados em inglês simples

---

### Requirement: Build Empacotado Limpo Fora do Ambiente Dev (`4.5`)

Antes da publicação da **Demo Pública M1 no itch.io**:
- Gerar a distribuição via Ren'Py Launcher (**Construir Distribuições**) e verificar que arquivos internos de desenvolvimento (`openspec/`, `.agents/`, `tests/`, `AGENTS.md`, `README.md`, `*.pyc`, `.gitkeep`) **NÃO** estão presentes no pacote final, enquanto `CREDITS.md` e `LICENSE` estão incluídos.
- Extrair e jogar a build final em uma **pasta limpa fora do diretório de desenvolvimento** (verificando abertura, som, Save/Load, troca de idioma e conclusão do Capítulo 0).

#### Scenario: Verificação de pacote limpo para publicação M1
- **GIVEN** que a distribuição Windows/Linux/macOS foi gerada pelo Ren'Py Launcher
- **WHEN** o pacote é extraído em um diretório isolado e executado do zero
- **THEN** o jogo DEVE abrir e rodar o Capítulo 0 de ponta a ponta sem erros de arquivo ausente
- **AND** nenhum arquivo de `openspec/`, `.agents/` ou `tests/` PODE existir dentro da build distribuída
