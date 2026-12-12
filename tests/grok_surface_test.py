"""
grok_surface_test.py

Unit Tests (using pytest) for: the Grok surfaces, ``grok`` and
``grok-window``, carry no Claude tool text: every exportable is rendered
on both and scanned for the names of Claude's tools
"""

import pytest
from kaye_engine.exportable import exportable_registry
from kaye_engine.prompt.blueprint.render_profile_registry import (
    render_profile_registry,
)

_CLAUDE_TOOL_TEXT = (
    "AskUserQuestion",
    "TodoWrite",
    "via `Skill`",
    "`Skill` tool",
    "`Agent` call",
    "SendMessage",
    "ListAgents",
    "EnterPlanMode",
    "ExitPlanMode",
    "PushNotification",
    "SendUserFile",
    "ReportFindings",
    "present_files",
    "ask_user_input",
    "str_replace",
    "delegate_task",
    "todo_list",
    "`clarify`",
    "skill_view",
    "write_file",
)

# exportables still carrying Claude tool text: each lifts at its Movement
# - recap-today, recap-yesterday: secretary.md, Movement 🎸7
# - ready-land-feature, submit-pr: a Claude skill line under a level-5
#   heading (branch.md) that the engine does not filter on any surface
_PENDING = frozenset(
    {
        "recap-today",
        "recap-yesterday",
        "ready-land-feature",
        "submit-pr",
    }
)


@pytest.mark.parametrize("surface", ["grok", "grok-window"])
def test_no_claude_tool_text_on_grok_surfaces(surface):
    profile = render_profile_registry[surface].profile
    found = {}
    for name, exportable in exportable_registry.items():
        if name in _PENDING:
            continue
        content = exportable.content(profile=profile)
        hits = [text for text in _CLAUDE_TOOL_TEXT if text in content]
        if hits:
            found[name] = hits

    assert found == {}
