"""
kaye_library.registrations.personality.personality_bp.py

register Personality related blueprints
"""

from kaye_engine.prompt.blueprint import (
    checkmark_nodes,
    create_blueprint,
    replace_meta,
)

from .._common import register_internal

__all__ = ("register_personality_blueprints",)

# every persona kind node ``persona`` takes whole; each holds one
# ``{for NAME}`` section per persona, so the entry's profile picks one
_PERSONA_PATHS = (
    ("Personality", "Signature"),
    ("Personality", "Diathesis Public"),
    ("Personality", "Speech Habit Public"),
    ("Personality", "{in chat}"),
)

# the short persona a code agent loads: who signs, and how it behaves
_CODER_PERSONA_PATHS = (
    ("Personality", "Signature"),
    ("Personality", "Coder Manner"),
)


def _compose_persona(paths):
    """
    :return: the Personality root with each of ``paths`` taken whole
    :rtype: Blueprint
    """
    bp = checkmark_nodes(create_blueprint(), ("Personality",))
    for path in paths:
        bp = checkmark_nodes(bp, path, is_recursive=True)
    return bp


def register_personality_blueprints():
    """
    register the internal, not exportable ``persona`` and ``persona-coder``

    ``persona`` is the Personality root with its Signature, Diathesis Public, Speech Habit Public and
    ``{in chat}`` nodes, each whole

    persona-free: it names no persona of its own, so an entry renders the
    one its render profile turns on (``for Kaye``), and a package nesting
    another persona's ``{for NAME}`` sections beneath these nodes never
    leaks it into a Kaye entry; a package replaces it in place, by name,
    with ``override_blueprint``

    ``persona-coder``, the persona of ``coder``, is the root with Signature
    and Coder Manner alone, persona-free and replaceable the same way
    """
    register_internal(
        "persona",
        replace_meta(
            _compose_persona(_PERSONA_PATHS),
            display_name="Persona",
            description=(
                "the persona layer, its persona picked by the entry's "
                "render profile"
            ),
        ),
    )
    register_internal(
        "persona-coder",
        replace_meta(
            _compose_persona(_CODER_PERSONA_PATHS),
            display_name="Persona Coder",
            description=(
                "the slim persona of a code agent, its persona picked by the "
                "entry's render profile"
            ),
        ),
    )
