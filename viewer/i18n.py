"""
Lightweight internationalization (i18n) support for mmx Mechanicals.

Usage:
    from viewer.i18n import tr, set_language, get_language, on_language_changed

    label = QLabel(tr("Start"))          # returns "Start" (en) or "Iniciar" (pt)
    on_language_changed(my_refresh_fn)   # called whenever the language changes
    set_language("pt")                   # switches language + notifies subscribers

This module intentionally covers the app's primary chrome (window title, header
bar, playback controls, main panel headings) rather than every parameter label
in the app - it is a small, easily extensible dictionary. Add more entries to
TRANSLATIONS["pt"] as needed; any string without a translation simply falls
back to the original (English) text, so it is always safe to call tr() on a
new string before a translation exists for it.
"""

from typing import Callable, List

DEFAULT_LANGUAGE = "en"

# English source string -> Portuguese (pt-BR) translation.
TRANSLATIONS = {
    "pt": {
        # Brand / header
        "mmx Mechanicals": "mmx Mechanicals",
        "Navier-Stokes Flow Simulator": "Simulador de Escoamento Navier-Stokes",
        "Real-Time CFD Platform": "Plataforma de CFD em Tempo Real",
        "Idle": "Ocioso",
        "Running": "Em execução",
        "Paused": "Pausado",

        # Playback / simulation controls
        "Start": "Iniciar",
        "Pause": "Pausar",
        "Reset": "Reiniciar",
        "Simulation Controls": "Controles de Simulação",
        "Tools": "Ferramentas",
        "Inverse Design": "Design Inverso",
        "Thermal": "Térmico",
        "Toggle Light/Dark Mode": "Alternar Modo Claro/Escuro",
        "Switch to Dark Mode": "Mudar para Modo Escuro",
        "Switch to Light Mode": "Mudar para Modo Claro",
        "Switch language / Mudar idioma": "Switch language / Mudar idioma",

        # Quick controls (floating bar)
        "Quick Controls": "Controles Rápidos",
        "Playback": "Reprodução",
        "Layers": "Camadas",
        "Diagnostics": "Diagnósticos",
        "Colormaps": "Mapas de Cor",
        "Dye Injection": "Injeção de Corante",
        "Velocity": "Velocidade",
        "Divergence": "Divergência",
        "Vorticity": "Vorticidade",
        "Pressure": "Pressão",
        "Dye": "Corante",
        "Error Metrics": "Métricas de Erro",
        "Airfoil Metrics": "Métricas do Perfil",
        "Profiling": "Perfilamento",

        # Main control-panel group headings
        "Grid Size": "Tamanho da Malha",
        "Grid Type": "Tipo de Malha",
        "Solver Type": "Tipo de Solver",
        "Reynolds Number": "Número de Reynolds",
        "Flow Type": "Tipo de Escoamento",
        "Precision": "Precisão",
        "Solver Parameters": "Parâmetros do Solver",
        "Boundary Conditions": "Condições de Contorno",
        "Simulation Info": "Informações da Simulação",
        "Neural Operator Training": "Treinamento de Operador Neural",
    }
}

_current_language = DEFAULT_LANGUAGE
_listeners: List[Callable[[str], None]] = []


def tr(text: str) -> str:
    """Translate `text` into the current language, falling back to the
    original string when no translation is registered."""
    if _current_language == "en":
        return text
    return TRANSLATIONS.get(_current_language, {}).get(text, text)


def get_language() -> str:
    return _current_language


def set_language(language: str) -> None:
    """Switch the active language and notify subscribers so they can
    refresh any text they've already rendered."""
    global _current_language
    if language == _current_language:
        return
    _current_language = language if language in ("en", "pt") else "en"
    for callback in list(_listeners):
        try:
            callback(_current_language)
        except Exception:
            pass  # A misbehaving subscriber shouldn't break language switching


def toggle_language() -> str:
    """Flip between English and Portuguese, returning the new language code."""
    set_language("pt" if _current_language == "en" else "en")
    return _current_language


def on_language_changed(callback: Callable[[str], None]) -> None:
    """Register a callback invoked with the new language code on every change."""
    _listeners.append(callback)
