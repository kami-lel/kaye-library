"""
kaye_library.registrations.datetime.datetime_bp.py

register Date and Time related blueprints
"""

from kaye_engine.prompt.blueprint import (
    checkmark_nodes,
    create_blueprint,
    get_corpus_node,
    replace_meta,
)

from .._common import mark_as_leaf, register_exportable, register_node

__all__ = ("register_datetime_blueprints",)

_ROOT_NAME = "Date and Time"


# auxiliaries  #################################################################
def _register_date_format_leaf(slug, leaf_name):
    """
    register a date format leaf, carrying the day of week codes
    """
    bp = checkmark_nodes(create_blueprint(), (_ROOT_NAME,))
    bp = checkmark_nodes(bp, "(element-dt-days-of-week)")
    bp = mark_as_leaf(bp, (_ROOT_NAME, leaf_name))

    register_exportable(slug, replace_meta(bp, display_name=leaf_name))


# Public API  ##################################################################
def register_datetime_blueprints():
    """
    register the Date and Time family blueprints
    """
    date_time = get_corpus_node(_ROOT_NAME)

    # Year Month Day Format
    _register_date_format_leaf(
        "element-dt-year-month-day-format", "Year Month Day Format"
    )

    # Month Day Format
    _register_date_format_leaf("element-dt-month-day-format", "Month Day Format")

    # Time Format
    register_node(
        register_exportable,
        "element-dt-time-format",
        date_time,
        "Time Format",
    )

    # Watch Day
    register_node(
        register_exportable,
        "element-dt-watch-day",
        date_time,
        "Watch Day",
        dependencies=["element-dt-time-format"],
    )

    # Watch Week
    register_node(
        register_exportable,
        "element-dt-watch-week",
        date_time,
        "Watch Week",
    )
