"""
kaye_library.registrations.secretary.secretary_bp.py

register Secretary related blueprints
"""

from pathlib import Path

from kaye_engine.prompt.sidecar_node import get_sidecar_name
from kaye_engine.prompt.blueprint import (
    checkmark_nodes,
    create_blueprint,
    create_blueprint_from_node,
    get_corpus_node,
    replace_meta,
    uncheckmark_nodes,
)

from .._common import (
    register_internal,
    mark_as_leaf,
    register_exportable,
    register_leaf,
    walk_and_checkmark,
)

__all__ = ("register_secretary_blueprints",)

# internal, not exportable: reused only as a dependency by other
# Secretary blueprints, never surfaced on its own


def _register_node_blueprint(
    slug, name, node_name, recursively=False, dependencies=()
):
    """
    register a blueprint from one corpus node
    """
    bp = create_blueprint_from_node(
        node_name,
        is_recursive=recursively,
        dependencies=list(dependencies),
    )

    register_exportable(
        slug,
        replace_meta(bp, display_name=name),
        llm_invokable=False,
    )


# the two Scan Event Radar variants differ in this node alone
_GATHER_OF_DAY = "bar 1: gather event for today"
_GATHER_OF_WEEK = "bar 1: gather event of week"


def _register_scan_event_radar(slug, name, description, dropped_gather_node):
    """
    register one Scan Event Radar variant
    """
    bp = create_blueprint_from_node(
        "Scan Event Radar",
        is_recursive=True,
        dependencies=[
            "secretary-event-brief-format",
            "agent-task-blockage-workaround",
        ],
    )
    try:
        bp = uncheckmark_nodes(bp, dropped_gather_node, is_recursive=True)
    except ValueError:
        # a gather Bar a consumer supplies is absent when the library
        # runs alone, so there is nothing to drop
        pass

    register_exportable(
        slug,
        replace_meta(bp, display_name=name, description=description),
        llm_invokable=False,
    )


def _register_manage_calendar_leaf(slug, name, leaf_name, dependencies=None):
    """
    register a Calendar Management leaf with its parent
    """
    register_leaf(
        register_exportable,
        slug,
        ["Secretary", "calendar management"],
        leaf_name,
        display_name=name,
        dependencies=dependencies,
        llm_invokable=False,
    )


def _register_manage_gtd_leaf(slug, name, leaf_name, dependencies=None):
    """
    register a GTD Management leaf with its parent
    """
    register_leaf(
        register_exportable,
        slug,
        ["Secretary", "getting-things-done management"],
        leaf_name,
        display_name=name,
        dependencies=dependencies,
        llm_invokable=False,
    )


# carries the file sending Usage shared by every report; a report holding a
# report info field gets it through that field's ancestors already
_COMMON_REPORT_FORMAT = "secretary-common-report-format"


def _register_common_report_format():
    """
    register the internal Common Report Format node
    """
    bp, _ = walk_and_checkmark(
        create_blueprint(), ["Secretary", "common report format"]
    )

    register_internal(
        _COMMON_REPORT_FORMAT,
        replace_meta(bp, display_name="Common Report Format"),
    )


_DATE_TIME_DEPENDENCIES = (
    "dt-stamp-dtd",
    "dt-stamp-dt4",
)

_REPORT_INFO_FIELD_NAMES = (
    (
        "secretary-report-info-field-date-time",
        "Date Time Field",
        _DATE_TIME_DEPENDENCIES,
    ),
    (
        "secretary-report-info-field-deadline",
        "Deadline Field",
        _DATE_TIME_DEPENDENCIES,
    ),
    ("secretary-report-info-field-location", "Location Field", ()),
    ("secretary-report-info-field-link", "Link Field", ()),
    ("secretary-report-info-field-ticket", "Ticket Field", ()),
    ("secretary-report-info-field-source", "Source Field", ()),
)

# the fields an Event Brief renders: date/time, location, link, ticket
# (no Deadline Field)
_EVENT_BRIEF_FIELD_SLUGS = (
    "secretary-report-info-field-date-time",
    "secretary-report-info-field-location",
    "secretary-report-info-field-link",
    "secretary-report-info-field-ticket",
)


def _register_report_info_field_leaf(slug, leaf_name, dependencies=()):
    """
    register an internal Common Report Info Field leaf
    """
    bp = create_blueprint(dependencies=list(dependencies))
    bp, common_field_path = walk_and_checkmark(
        bp, ["Secretary", "common report format", "common report info field"]
    )
    bp = mark_as_leaf(bp, (*common_field_path, leaf_name.lower()))

    register_internal(slug, replace_meta(bp, display_name=leaf_name))


_DAILY_RECAP_LEAF_NAMES = ("Recap Yesterday", "Recap Today")


def _register_daily_recap_leaf(slug, name, leaf_name):
    """
    register a Daily Recap leaf with its parent
    """
    bp = create_blueprint(
        dependencies=[
            "style-briefness-style",
            "dt-watch-day",
            _COMMON_REPORT_FORMAT,
        ],
    )
    bp, daily_recap_path = walk_and_checkmark(bp, ["Secretary", "daily recap"])
    daily_recap = get_corpus_node(*daily_recap_path)
    for child in daily_recap.children:
        # sidecars stay out: the variant splice selects them per surface
        if child.name in _DAILY_RECAP_LEAF_NAMES:
            continue
        if get_sidecar_name(child) is None:
            bp = checkmark_nodes(bp, child, is_recursive=True)

    bp = mark_as_leaf(bp, (*daily_recap_path, leaf_name))

    register_exportable(
        slug,
        replace_meta(bp, display_name=name),
        llm_invokable=False,
    )


_STOCK_SOURCES_FILE = Path(__file__).resolve().parent / "stock-sources.md"


def _register_stock_source_substitution():
    """
    register the ``secretary-stock-source`` substitution, the URL templates
    of ``stock-sources.md`` that ``appraise-stock`` splices

    The URLs are public and carry no personal data, so the library ships
    them in every setup; a substitution name registers once, so a consumer
    never registers this name again


    :raises SystemExit: ``stock-sources.md`` cannot be read
    """
    # function-local: the package root imports this module's tree lazily
    from .._dynamic_substitution import (  # pylint: disable=C0415
        register_md_file_dynamic_substitution,
    )

    register_md_file_dynamic_substitution(
        "secretary-stock-source", _STOCK_SOURCES_FILE
    )


def register_secretary_blueprints():
    """
    register every Secretary blueprint, and the ``secretary-stock-source``
    substitution its stock skill splices


    :raises KeyError: ``style-briefness-style`` is not yet registered
    :raises SystemExit: ``stock-sources.md`` cannot be read
    """
    _register_stock_source_substitution()
    _register_common_report_format()

    _register_node_blueprint("draft-email", "Draft Email", "Draft Email")

    for slug, leaf_name, dependencies in _REPORT_INFO_FIELD_NAMES:
        _register_report_info_field_leaf(slug, leaf_name, dependencies)

    _register_node_blueprint(
        "secretary-event-brief-format",
        "Event Brief Format",
        "Event Brief Format",
        recursively=True,
        dependencies=["style-briefness-style", *_EVENT_BRIEF_FIELD_SLUGS],
    )

    _register_node_blueprint(
        "sweep-email-inbox",
        "Sweep Email Inbox",
        "Sweep Email Inbox",
        dependencies=[
            "secretary-report-info-field-deadline",
            "secretary-report-info-field-link",
            "secretary-report-info-field-source",
            "agent-movement-and-suite",
        ],
    )

    _register_scan_event_radar(
        "scan-event-radar-daily",
        "Scan Event Radar Daily",
        "Scans the event radar for today and formats what it finds into"
        " one daily brief.",
        _GATHER_OF_WEEK,
    )

    _register_scan_event_radar(
        "scan-event-radar-weekly",
        "Scan Event Radar Weekly",
        "Scans the event radar across the coming week and formats what it"
        " finds into one weekly brief.",
        _GATHER_OF_DAY,
    )

    _register_manage_calendar_leaf(
        "push-event-to-calendar",
        "Push Event to Calendar",
        "Push Event to Calendar",
        dependencies=["agent-movement-and-suite"],
    )

    _register_manage_calendar_leaf(
        "pull-event-from-calendar",
        "Pull Event from Calendar",
        "Pull Event from Calendar",
    )

    _register_manage_gtd_leaf(
        "push-task-to-gtd",
        "Push Task to GTD",
        "Push Task to GTD",
        dependencies=["agent-movement-and-suite"],
    )

    _register_manage_gtd_leaf(
        "pull-task-from-gtd", "Pull Task from GTD", "Pull Task from GTD"
    )

    _register_daily_recap_leaf(
        "recap-yesterday",
        "Recap Yesterday",
        "Recap Yesterday",
    )

    _register_daily_recap_leaf(
        "recap-today",
        "Recap Today",
        "Recap Today",
    )

    _register_node_blueprint(
        "hunt-job-opportunity",
        "Hunt Job Opportunity",
        "Hunt Job Opportunity",
        recursively=True,
        dependencies=[
            "agent-task-blockage-workaround",
            "style-briefness-style",
            "secretary-report-info-field-date-time",
            "secretary-report-info-field-deadline",
            "secretary-report-info-field-location",
            "secretary-report-info-field-link",
            "secretary-report-info-field-source",
        ],
    )

    _register_node_blueprint(
        "appraise-stock",
        "Appraise Stock",
        "Appraise Stock",
        recursively=True,
        dependencies=[
            "agent-task-blockage-workaround",
            "style-briefness-style",
            "secretary-report-info-field-date-time",
            "secretary-report-info-field-link",
            "secretary-report-info-field-source",
        ],
    )

    _register_node_blueprint(
        "tally-spending-and-earning",
        "Tally Spending and Earning",
        "Tally Spending and Earning",
        recursively=True,
        dependencies=["dt-stamp-dtd", "agent-task-blockage-workaround"],
    )

    _register_node_blueprint(
        "good-morning",
        "Good Morning",
        "Good Morning",
        recursively=True,
        dependencies=[_COMMON_REPORT_FORMAT],
    )

    _register_node_blueprint(
        "good-week",
        "Good Week",
        "Good Week",
        dependencies=[_COMMON_REPORT_FORMAT],
    )
