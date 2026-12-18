"""
glossary_test.py

Unit Tests (using pytest) for: the abbr glossaries the library registers
"""

import pytest
from kaye_engine.abbr_collection import abbr_glossary_registry

_LIBRARY_GLOSSARIES = (
    "agent-chat-decorative",
    "agent-chat-encircled-letter-command-abbr",
    "agent-chat-discourse-unit",
    "agent-chat-turn-progress-dispatch-decorative",
    "agent-movement-and-suite-decorative",
    "agent-movement-and-suite-discourse-unit",
    "agent-movement-and-suite-voice-instrument",
    "amanuensis-config-writer-shorthand",
    "amanuensis-config-keybinding-keyboards",
    "amanuensis-config-keybinding-controller",
    "amanuensis-config-keybinding-mouse",
    "briefness-shorthand",
    "coder-abbr",
    "coder-documentation-field-shorthand",
    "coder-identifier-shorthand",
    "u3d-abbr",
    "u3d-identifier",
    "u3d-units",
    "commit-sense-shorthand",
    "commit-sense-sigil",
    "dt-days-of-week",
    "dt-stamp-abbr",
    "dt-stamp-dt4-abbr",
    "dt-stamp-dt9-abbr",
    "dt-stamp-dtd-abbr",
    "dt-timezone-abbr",
    "dt-watch-day-abbr",
    "dt-watch-week-abbr",
    "git-abbr",
    "natural-language-codes",
    "person-signifier",
    "programming-language-codes",
    "secretary-calendar-name",
    "secretary-common-shorthand",
    "secretary-eisenhower-matrix-quadrant",
    "secretary-eisenhower-matrix-quadrant-base",
    "secretary-email-category",
    "secretary-gtd-project",
    "style-md-heading-abbr",
    "table-cell-values-shorthand",
    "tally-category-abbr",
    "units-of-measure",
)


class TestRegistered:

    @pytest.mark.parametrize("name", _LIBRARY_GLOSSARIES)
    def test_glossary_registered(_, name):
        assert name in abbr_glossary_registry

    def test_only_library_glossaries_registered(_):
        assert set(abbr_glossary_registry) == set(_LIBRARY_GLOSSARIES)

    @pytest.mark.parametrize("name", _LIBRARY_GLOSSARIES)
    def test_exportable_glossary_names_library_consumer(_, name):
        reg = abbr_glossary_registry[name]

        assert reg.consumer == "kaye-library"
