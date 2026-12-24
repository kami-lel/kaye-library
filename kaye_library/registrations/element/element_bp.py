"""
kaye_library.registrations.element.element_bp.py

register Element related blueprints
"""

from kaye_engine.prompt.blueprint import (
    create_blueprint_from_node,
    get_corpus_node,
    replace_meta,
)

from .._common import (
    register_exportable,
    register_internal,
    register_node,
)

__all__ = ("register_element_blueprints",)


# Public API  ##################################################################
def register_element_blueprints():
    """
    register the Elements-family blueprints
    """
    # Numerical Values with Units
    register_exportable(
        "element-numerical-values-with-units",
        replace_meta(
            create_blueprint_from_node("Numerical Values with Units"),
            display_name="Numerical Values with Units",
        ),
    )

    # Triage Tags
    register_node(
        register_exportable,
        "element-triage-tags",
        get_corpus_node("Elements"),
        "Triage Tags",
        recursively=True,
    )

    # Sort and Group Triage Tag
    register_node(
        register_exportable,
        "sort-and-group-triage-tag",
        get_corpus_node("Elements")["Triage Tags"],
        "Sort and Group Triage Tag",
        recursively=True,
    )

    # International Phonetic Alphabet
    register_node(
        register_exportable,
        "element-international-phonetic-alphabet",
        get_corpus_node("Elements"),
        "International Phonetic Alphabet",
    )

    # Secondary Language Marking
    register_node(
        register_exportable,
        "element-secondary-language-marking",
        get_corpus_node("Elements"),
        "Secondary Language Marking",
    )

    # Alphabetical Sequence Numbering
    register_node(
        register_exportable,
        "element-alphabetical-sequence-numbering",
        get_corpus_node("Elements"),
        "Alphabetical Sequence Numbering",
    )

    # Alphabetical Sequence Numbering in Chat
    register_node(
        register_internal,
        "element-alphabetical-sequence-numbering-in-chat",
        get_corpus_node("Elements")["Alphabetical Sequence Numbering"],
        "Alphabetical Sequence Numbering in Chat",
        dependencies=["element-alphabetical-sequence-numbering"],
    )
