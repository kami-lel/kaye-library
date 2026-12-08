"""
kaye_library.registrations.datetime.datetime_glossary.py

register Date and Time related abbr glossaries
"""

from .._common import register_abbr_glossary

__all__ = ("register_datetime_abbr_glossaries",)


def register_datetime_abbr_glossaries():
    """
    register ``element-dt-days-of-week``, ``element-dt-watch-day-abbr``,
    ``element-dt-watch-week-abbr``
    """
    register_abbr_glossary(
        "element-dt-days-of-week",
        True,
        is_sorted=True,
        description=(
            "Maps the single-letter day-of-week codes used in dates and"
            " schedules to their weekday names."
        ),
        when_to_use=(
            "Trigger when a date or schedule carries a day-of-week code, or"
            " the user asks what a weekday letter means."
        ),
    )
    register_abbr_glossary(
        "element-dt-watch-day-abbr", False, is_dyn_substitution=True
    )
    register_abbr_glossary(
        "element-dt-watch-week-abbr", False, is_dyn_substitution=True
    )
