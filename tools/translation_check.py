"""Cobertura de tradução: todo texto traduzível do PT-BR precisa de entrada em EN e JA.

- Textos de UI (`_("...")` fora de `game/chapters/`) sem tradução = **erro**.
- Textos de roteiro (`game/chapters/`: escolhas de `menu` e `_()` do capítulo) = **aviso**
  até o *script freeze*, quando a tradução do roteiro passa a ser obrigatória.
- `_("...") %` ou `_("...").format` = **erro**: o texto formatado não bate mais com o `old` da tradução.
  Formatar em Python pede `__("...")`, que traduz na hora.
"""

import re
from pathlib import Path

from qa_common import GAME_DIR_NAME, TRANSLATION_DIR_NAME, CheckResult, game_scripts, read_text, relative

TARGET_LANGUAGES = ("english", "japanese")
SCRIPT_DIR = "game/chapters/"
STRING_LITERAL = r'"((?:[^"\\]|\\.)*)"'
TRANSLATABLE_CALL_PATTERN = re.compile(r"(?<![\w.])__?\(\s*" + STRING_LITERAL + r"\s*\)")
FORMATTED_AFTER_MARK_PATTERN = re.compile(r"(?<![\w.])_\(\s*" + STRING_LITERAL + r"\s*\)\s*(?:%|\.format\()")
MENU_CHOICE_PATTERN = re.compile(r"^\s+" + STRING_LITERAL + r"(\s+if\s+.+)?:\s*$")
TRANSLATION_OLD_PATTERN = re.compile(r"^\s*old\s+" + STRING_LITERAL, re.M)


def find_translatable_strings(text, is_script):
    """Textos traduzíveis de um `.rpy`: chamadas `_("...")` e, em roteiros, as escolhas de menu."""
    found = TRANSLATABLE_CALL_PATTERN.findall(text)
    if is_script:
        found += [match.group(1) for match in map(MENU_CHOICE_PATTERN.match, text.splitlines()) if match]
    return list(dict.fromkeys(found))


def find_formatted_after_mark(text):
    """Textos marcados com `_()` e formatados logo depois (`%` / `.format`): a tradução nunca casa."""
    return FORMATTED_AFTER_MARK_PATTERN.findall(text)


def find_translated_strings(text):
    """Os `old "..."` de um arquivo de `game/tl/<idioma>/`."""
    return set(TRANSLATION_OLD_PATTERN.findall(text))


def missing_translations(sources, translated):
    """Pares (arquivo, texto) cujo texto não está no conjunto `translated`."""
    return [(path, string) for path, string in sources if string not in translated]


def _collect_sources(repo_root):
    sources = []
    for script in game_scripts(repo_root):
        path = relative(script, repo_root)
        for string in find_translatable_strings(read_text(script), path.startswith(SCRIPT_DIR)):
            sources.append((path, string))
    return sources


def _translated_for(repo_root, language):
    translated = set()
    for path in sorted((Path(repo_root) / GAME_DIR_NAME / TRANSLATION_DIR_NAME / language).glob("**/*.rpy")):
        translated |= find_translated_strings(read_text(path))
    return translated


def check(repo_root):
    """Erros para UI sem tradução; avisos (um por idioma) para roteiro pendente de script freeze."""
    errors, warnings = [], []
    for script in game_scripts(repo_root):
        errors += [
            f'{relative(script, repo_root)}: use __() ao formatar texto traduzível: "{string}"'
            for string in find_formatted_after_mark(read_text(script))
        ]
    sources = _collect_sources(repo_root)
    for language in TARGET_LANGUAGES:
        missing = missing_translations(sources, _translated_for(repo_root, language))
        script_missing = [item for item in missing if item[0].startswith(SCRIPT_DIR)]
        errors += [
            f'{path}: sem tradução {language}: "{string}"'
            for path, string in missing
            if not path.startswith(SCRIPT_DIR)
        ]
        if script_missing:
            warnings.append(
                f"{len(script_missing)} textos de roteiro sem tradução {language} (liberado até o script freeze)"
            )
    return CheckResult(errors, warnings)
