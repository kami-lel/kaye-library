"""
kaye_library.registrations.dt.dt_glossary.py

register Date and Time related abbr glossaries
"""

from .._common import register_abbr_glossary

__all__ = ("register_dt_abbr_glossaries",)


def register_dt_abbr_glossaries():
    """
    register ``dt-days-of-week``, ``dt-watch-day-abbr``,
    ``dt-watch-week-abbr``
    """
    register_abbr_glossary(
        "dt-days-of-week",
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
        "dt-watch-day-abbr", False, is_dyn_substitution=True
    )
    register_abbr_glossary(
        "dt-watch-week-abbr", False, is_dyn_substitution=True
    )
