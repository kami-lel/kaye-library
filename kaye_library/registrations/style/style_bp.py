"""
kaye_library.registrations.style.style_bp.py

register Style related blueprints
"""

from kaye_engine.prompt.blueprint import (
    checkmark_nodes,
    create_blueprint,
    create_blueprint_from_node,
    get_corpus_node,
    replace_meta,
)

from .._common import (
    register_exportable,
    register_internal,
    register_leaf,
    register_node,
)

__all__ = ("register_style_blueprints",)


# Markdown Format children registered alone, each its own skill
_MARKDOWN_RULES = (
    ("style-markdown-heading", "Markdown Heading Format"),
    ("style-markdown-list", "List Format"),
    ("style-markdown-math", "Math Formatting"),
    ("style-markdown-diagrams", "Mermaid Diagrams"),
    ("style-markdown-reference-link", "Reference Link Format"),
)


def _register_heading_separation_leaf(slug, leaf_name):
    """
    register a Header Separation leaf with its shared content
    """
    register_leaf(
        register_exportable,
        slug,
        ["Style Guide", "Style Guide Markdown Format", "Header Separation"],
        leaf_name,
    )


def _register_letter_case_leaf(slug, leaf_name):
    """
    register a Letter Case sub-case with its ancestor nodes
    """
    register_leaf(
        register_exportable,
        slug,
        ["Style Guide", "Letter Case"],
        leaf_name,
    )


def register_style_blueprints():
    """
    register Style Guide and its sub-styles: Briefness Style, Good
    Writing, Markdown Format, its Heading, List, Math, Diagrams and
    Reference Link rules, Markdown Footnotes,
    Markdown Endnotes, Markdown File Assets, Header Separation (plus its
    Long File and Medium File leaves); Letter Case's sub-cases: Snake
    Case, Kebab Case, Pascal Case, Camel Case, All Caps, Title Case,
    Commentary Case; and Rapid
    """
    style_node = get_corpus_node("Style Guide")

    register_internal(
        "style",
        replace_meta(
            create_blueprint_from_node(style_node, is_recursive=True),
            display_name="Style Guide",
        ),
    )

    register_exportable(
        "style-briefness-style",
        replace_meta(
            create_blueprint_from_node(
                style_node["Style Guide Briefness Style"]
            ),
            display_name="Style Guide Briefness Style",
        ),
    )

    register_node(
        register_exportable,
        "style-good-writing",
        style_node,
        "Style Guide Good Writing",
    )

    register_node(
        register_exportable,
        "style-markdown",
        style_node,
        "Style Guide Markdown Format",
        is_user_invokable=False,
    )

    for slug, name in _MARKDOWN_RULES:
        register_node(
            register_exportable,
            slug,
            style_node["Style Guide Markdown Format"],
            name,
        )

    register_node(
        register_exportable,
        "style-markdown-footnotes",
        style_node["Style Guide Markdown Format"],
        "Markdown Footnotes",
    )

    register_node(
        register_exportable,
        "style-markdown-endnotes",
        style_node["Style Guide Markdown Format"],
        "Markdown Endnotes",
    )

    register_node(
        register_exportable,
        "style-markdown-file-assets",
        style_node["Style Guide Markdown Format"],
        "Markdown File Assets",
        recursively=True,
    )

    register_node(
        register_exportable,
        "style-heading-separation",
        style_node["Style Guide Markdown Format"],
        "Header Separation",
        recursively=True,
    )

    _register_heading_separation_leaf(
        "style-heading-separation-long", "Long File"
    )

    _register_heading_separation_leaf(
        "style-heading-separation-medium", "Medium File"
    )

    # Letter Case  -----------------------------------------------------------
    _register_letter_case_leaf(
        "style-letter-case-snake-case", "Letter Case Snake Case"
    )

    _register_letter_case_leaf(
        "style-letter-case-kebab-case", "Letter Case Kebab Case"
    )

    _register_letter_case_leaf(
        "style-letter-case-pascal-case", "Letter Case Pascal Case"
    )

    _register_letter_case_leaf(
        "style-letter-case-camel-case", "Letter Case Camel Case"
    )

    _register_letter_case_leaf(
        "style-letter-case-all-caps", "Letter Case All Caps"
    )

    _register_letter_case_leaf(
        "style-letter-case-title-case", "Letter Case Title Case"
    )

    _register_letter_case_leaf(
        "style-letter-case-commentary-case", "Letter Case Commentary Case"
    )

    # Rapid
    # depends on Style Guide Markdown Format, reusing its own
    # standalone registered blueprint instead of re-inlining it
    register_internal(
        "rapid",
        replace_meta(
            checkmark_nodes(
                create_blueprint(dependencies=["style-markdown"]),
                ("Style Guide",),
            ),
            display_name="Rapid",
            description=(
                "quick, mechanical text or data tasks with no persona or role"
            ),
        ),
    )
