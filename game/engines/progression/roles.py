"""Player career roles (badge title shown in the HUD and the Notebook)."""

from engines.core.contracts import DEFAULT_LANGUAGE, LANG_EN, LANG_JA, LANG_PT_BR, resolve_localized

ROLE_ASPIRANTE_ZERO = "aspirante_zero"
ROLE_PRE_SELECIONADO = "pre_selecionado"
ROLE_CANDIDATO_PREPARADO = "candidato_preparado"
ROLE_ESTAGIARIO_SOBREVIVENTE = "estagiario_sobrevivente"
ROLE_ESTAGIARIO_DESTAQUE = "estagiario_destaque"
ROLE_EFETIVADO_JUNIOR = "efetivado_junior"

PLAYER_ROLES: dict[str, dict[str, str]] = {
    ROLE_ASPIRANTE_ZERO: {
        LANG_PT_BR: "Aspirante Zero",
        LANG_EN: "Zero-Exp Applicant",
        LANG_JA: "未経験チャレンジャー",
    },
    ROLE_PRE_SELECIONADO: {
        LANG_PT_BR: "Pré-Selecionado (Lógica Aprovada)",
        LANG_EN: "Shortlisted (Logic Passed)",
        LANG_JA: "一次選考突破（ロジック合格）",
    },
    ROLE_CANDIDATO_PREPARADO: {
        LANG_PT_BR: "Candidato Preparado",
        LANG_EN: "Ready Candidate",
        LANG_JA: "準備万端の候補生",
    },
    ROLE_ESTAGIARIO_SOBREVIVENTE: {
        LANG_PT_BR: "Estagiário Sobrevivente",
        LANG_EN: "Surviving Intern",
        LANG_JA: "生き残りインターン",
    },
    ROLE_ESTAGIARIO_DESTAQUE: {
        LANG_PT_BR: "Estagiário Destaque",
        LANG_EN: "Standout Intern",
        LANG_JA: "エースインターン",
    },
    ROLE_EFETIVADO_JUNIOR: {
        LANG_PT_BR: "Efetivado Júnior",
        LANG_EN: "Junior Data Engineer",
        LANG_JA: "ジュニアデータエンジニア（正社員）",
    },
}


def get_role_title(role_id: str, language: str | None = DEFAULT_LANGUAGE) -> str:
    """Return the localized display title for a player career role ID (unknown ids: the first role)."""
    localized_titles = PLAYER_ROLES.get(role_id, PLAYER_ROLES[ROLE_ASPIRANTE_ZERO])
    return resolve_localized(localized_titles, language)
