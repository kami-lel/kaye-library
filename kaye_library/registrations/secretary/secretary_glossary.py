"""
kaye_library.registrations.secretary.secretary_glossary.py

register Secretary related abbr glossaries
"""

from .._common import register_abbr_glossary

__all__ = ("register_secretary_abbr_glossaries",)


def register_secretary_abbr_glossaries():
    """
    register the ``secretary-*`` abbr glossaries; a glossary that carries
    a value only a consumer can know is left to it, so a skill splicing
    one renders its placeholder literally until a consumer registers it
    """
    register_abbr_glossary(
        "secretary-calendar-name",
        False,
        is_term_definition_forced=True,
        is_dyn_substitution=True,
    )
    register_abbr_glossary(
        "secretary-email-category",
        False,
        is_dyn_substitution=True,
        is_sorted=True,
        is_numbered_list=True,
    )
    register_abbr_glossary(
        "secretary-gtd-project",
        False,
        is_dyn_substitution=True,
        is_sorted=True,
        is_numbered_list=True,
        is_term_definition_forced=True,
    )
    register_abbr_glossary(
        "secretary-common-shorthand", False, is_dyn_substitution=True
    )
    register_abbr_glossary(
        "secretary-eisenhower-matrix-quadrant",
        True,
        is_sorted=True,
        description=(
            "Names the four Eisenhower matrix quadrants by Important and"
            " Urgent, with their emoji shorthand."
        ),
        when_to_use=(
            "Trigger when a task is sorted by importance and urgency, or"
            " EMQ, EMQ I to IV, or the symbols 💎 and 🚨 appear."
        ),
    )
    register_abbr_glossary(
        "secretary-eisenhower-matrix-quadrant-base",
        False,
        is_sorted=True,
        is_dyn_substitution=True,
    )
    register_abbr_glossary(
        "tally-category-abbr", False, is_dyn_substitution=True
    )
