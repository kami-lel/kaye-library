"""
kaye_library.registrations.element.element_glossary.py

register Element related abbr glossaries
"""

from .._common import register_abbr_glossary

__all__ = ("register_element_abbr_glossaries",)


def register_element_abbr_glossaries():
    """
    register ``units-of-measure``
    """
    register_abbr_glossary(
        "units-of-measure",
        True,
        is_dyn_substitution=True,
        description=(
            "Decodes unit abbreviations such as ft, lb, and mi to the units"
            " they name."
        ),
        when_to_use=(
            "Trigger when a unit abbreviation such as ft, lb, or hr appears,"
            " or the user asks what a unit symbol means."
        ),
    )
