"""
kaye_library.registrations.dt.dt_bp.py

register Date and Time related blueprints
"""

from kaye_engine.prompt.blueprint import (
    checkmark_nodes,
    create_blueprint,
    get_corpus_node,
    replace_meta,
)

from .._common import (
    mark_as_leaf,
    register_exportable,
    register_internal,
    register_node,
)

__all__ = ("register_dt_blueprints",)

_ROOT_NAME = "Date and Time"
_STAMP_NAME = "Date Time Stamp"
_STAMP_CORE = "dt-stamp-core"
_DAYS_OF_WEEK = "dt-days-of-week"
_TIMEZONE = "dt-stamp-timezone-abbr"


# auxiliaries  #################################################################
def _register_stamp_leaf(slug, leaf_name, extra_dependencies=()):
    """
    register a stamp leaf on the stamp core

    :param slug: canonical name to register under
    :type slug: str
    :param leaf_name: heading of the leaf under ``Date Time Stamp``
    :type leaf_name: str
    :param extra_dependencies: blueprints besides the core the leaf
            depends on
    :type extra_dependencies: Iterable[str], optional
    """
    bp = checkmark_nodes(
        create_blueprint(dependencies=[_STAMP_CORE, *extra_dependencies]),
        (_ROOT_NAME,)
    )
    bp = mark_as_leaf(bp, (_ROOT_NAME, _STAMP_NAME, leaf_name))

    register_exportable(slug, replace_meta(bp, display_name=leaf_name))


# Public API  ##################################################################
def register_dt_blueprints():
    """
    register the Date and Time family blueprints: the internal
    ``dt-days-of-week``, ``dt-stamp-core`` and ``dt-stamp-timezone-abbr``,
    the four stamp exportables depending on the core and on whichever
    of the other two they need, Watch Day, and Watch Week
    """
    date_time = get_corpus_node(_ROOT_NAME)

    # the day of week codes, as the section named after its glossary
    register_node(
        register_internal,
        _DAYS_OF_WEEK,
        date_time,
        "(dt-days-of-week)",
    )

    # core: only the shared rules under the heading, no stamp leaf
    register_node(
        register_internal,
        _STAMP_CORE,
        date_time,
        _STAMP_NAME,
        display_name="Date Time Stamp Core",
    )

    # the timezone suffix, a leaf of the stamp node kept internal
    register_node(
        register_internal,
        _TIMEZONE,
        date_time[_STAMP_NAME],
        "Date Time Stamp Timezone",
        dependencies=[_STAMP_CORE],
    )

    for slug, leaf_name, extra in (
        (
            "dt-stamp-dt9",
            "Year Month Day Stamp DT9",
            (_DAYS_OF_WEEK,),
        ),
        ("dt-stamp-dtd", "Month Day Stamp DTD", (_DAYS_OF_WEEK,)),
        ("dt-stamp-dt4", "Time Stamp DT4", (_TIMEZONE,)),
        ("dt-stamp-all", "All Date Time Stamp", (_DAYS_OF_WEEK, _TIMEZONE)),
    ):
        _register_stamp_leaf(slug, leaf_name, extra)

    # Watch Day
    register_node(
        register_exportable,
        "dt-watch-day",
        date_time,
        "Watch Day",
        dependencies=["dt-stamp-dt4"],
    )

    # Watch Week
    register_node(
        register_exportable,
        "dt-watch-week",
        date_time,
        "Watch Week",
    )
