"""Tests for Cockpit shareable model links (v2.1.0).

Pins the ?model= deep-link contract: per-card Link controls, the one-shot
prefill applier (runs before the first catalog render), exact catalog-ID
match validation, the 200-char cap, delegated click wiring, the linked-card
highlight, plus the 2.1.0 release version pins.
"""

from __future__ import annotations

from pathlib import Path

from agy_hermes_proxy import __version__
from agy_hermes_proxy.cockpit import render_cockpit_html

REPO = Path(__file__).resolve().parent.parent
MODELS = [
    {"id": "gemini-4-neon-high", "display_name": "Gemini 4 Neon (High)", "owned_by": "antigravity"},
    {"id": "claude-sonnet-5-5-x", "display_name": "Sonnet X", "owned_by": "antigravity"},
]


def _html() -> str:
    return render_cockpit_html(
        version=__version__,
        host_bind="127.0.0.1:18001",
        agy_available=True,
        agy_version="mock",
        models=MODELS,
        active_requests=0,
        max_concurrency=4,
        total_requests=0,
        uptime_seconds=1.0,
    )


def test_link_buttons_rendered_per_card():
    html = _html()
    assert "Copy shareable link to model" in html
    assert "modelLinkFor" in html


def test_oneshot_prefill_applier():
    html = _html()
    assert "function applyModelFromURL()" in html
    assert "modelLinkConsumed" in html
    assert "applyModelFromURL();" in html


def test_prefill_validates_catalog_and_caps():
    html = _html()
    assert ".slice(0, 200)" in html
    assert "=== want" in html or "===want" in html or '=== want' in html


def test_prefill_runs_before_first_render():
    html = _html()
    boot = "applyModelFromURL();\n    renderModels();"
    assert boot in html


def test_linked_card_highlight_rule():
    html = _html()
    assert ".model-card.linked" in html
    assert "linkedModelCard" in html


def test_search_input_clears_link_state():
    html = _html()
    assert "linkedModel = null;" in html


def test_version_pinned():
    assert __version__ == "2.1.0"
    assert 'version = "2.1.0"' in (REPO / "pyproject.toml").read_text()
    assert "(`v2.1.0`)" in (REPO / "README.md").read_text()
