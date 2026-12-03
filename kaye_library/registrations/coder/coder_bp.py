"""
kaye_library.registrations.coder.coder_bp.py

register Coder related blueprints
"""

from kaye_engine.prompt.blueprint import (
    checkmark_nodes,
    create_blueprint,
    create_blueprint_from_node,
    get_corpus_node,
    merge_blueprints,
    replace_meta,
    uncheckmark_nodes,
)

from kaye_engine.prompt.blueprint.render_profile import RenderProfile

from .._common import (
    SIDECAR_FOR_KAYE,
    glossary_blueprint,
    register_exportable,
    register_internal,
    register_node,
    register_prompt,
)
from .coder_pl_bp import register_coder_pl_blueprints

__all__ = ("register_coder_blueprints",)

# the Triage Tags nodes ``coder`` renders
_TRIAGE_TAG_PATHS = (
    ("Elements", "Triage Tags"),
    ("Elements", "Triage Tags", "Triage Tags Meanings"),
)


def register_coder_blueprints():
    """
    register the Coder: the ``coder`` skill, Kaye Peer Coder, its
    workflows, and every per-language coder profile

    ``coder`` is ``chat-basic`` and ``persona-coder`` plus the Coder rules,
    both named as string dependencies, so a package replacing either in
    place reaches ``coder`` too; never ``chat``, ``persona`` or
    ``chat-kaye``, so what a package adds to those stays out of ``coder``;
    of the triage tags it takes the definition and meanings alone; the
    per-language profiles stay persona-free, invoking ``coder``


    :raises KeyError: a depended-on blueprint is not yet registered
    """
    coder_node = get_corpus_node("Coder")

    # Coder
    # Kaye Peer Coder: the basic conversation rules and the slim persona,
    # plus the Coder rules and glossaries
    coder_rules_bp = create_blueprint_from_node(
        coder_node,
        dependencies=[
            "chat-basic",
            "persona-coder",
            "working-with-git",
            "proj-context-engineering",
            "style-briefness-style",
            "style-letter-case-commentary-case",
            "style-letter-case-title-case",
            "style-letter-case-kebab-case",
            "style-letter-case-pascal-case",
            "style-letter-case-snake-case",
            "style-letter-case-all-caps",
        ],
    )
    # the definition and meanings alone, never the sorting workflow
    for path in _TRIAGE_TAG_PATHS:
        coder_rules_bp = checkmark_nodes(coder_rules_bp, path)
    register_exportable(
        "coder",
        replace_meta(
            merge_blueprints(
                coder_rules_bp,
                glossary_blueprint("coder-abbr", "coder-identifier-shorthand"),
            ),
            display_name="Kaye Peer Coder",
            description_node=("Coder", "{description}"),
            when_to_use_node=("Coder", "{when_to_use}"),
        ),
        render_profile=RenderProfile(conditional_sidecars=(SIDECAR_FOR_KAYE,)),
        always_apply=True,
    )

    # Plan for Suite
    plan_for_suite_node = coder_node["Plan for Suite"]
    plan_for_suite_execution_node = plan_for_suite_node[
        "Plan for Suite: Execution"
    ]
    play_suite_node = plan_for_suite_node["Play Suite"]
    plan_for_suite_rework_node = plan_for_suite_node["Plan for Suite: Rework"]
    solo_voice_node = plan_for_suite_node["Solo Voice"]

    plan_for_suite_bp = create_blueprint_from_node(
        plan_for_suite_node,
        is_recursive=True,
        dependencies=[
            "agent-movement-and-suite",
            "agent-files-and-folders",
            "style-markdown-diagrams",
            "git-feature-branch",
            "plant-linked-wt",
            "uproot-linked-wt",
            "land-feature",
            "scrub-landed-feature",
            "prune-merged-branches",
        ],
    )
    # the planner's main session never runs a Voice itself
    plan_for_suite_bp = uncheckmark_nodes(
        plan_for_suite_bp, solo_voice_node, is_recursive=True
    )
    register_prompt(
        "plan-for-suite",
        replace_meta(plan_for_suite_bp, display_name="Plan for Suite"),
    )

    # Plan for Suite Execution: rules every Voice shares, on the
    # dispatch-free Movement core, never Dispatch Marks
    movement_and_suite_node = get_corpus_node("Agentic")[
        "Movement, Voice, and Suite"
    ]
    register_internal(
        "plan-for-suite-execution",
        replace_meta(
            checkmark_nodes(
                checkmark_nodes(
                    create_blueprint_from_node(
                        plan_for_suite_execution_node, is_recursive=True
                    ),
                    movement_and_suite_node,
                ),
                movement_and_suite_node["Movement Notation"],
            ),
            display_name="Plan for Suite Execution",
        ),
    )

    # Play Suite
    register_exportable(
        "play-suite",
        replace_meta(
            create_blueprint_from_node(
                play_suite_node,
                is_recursive=True,
                dependencies=[
                    "plan-for-suite-execution",
                    "agent-movement-and-suite",
                ],
            ),
            display_name="Play Suite",
        ),
    )

    # Rework Plan for Suite
    register_exportable(
        "rework-plan-for-suite",
        replace_meta(
            create_blueprint_from_node(
                plan_for_suite_rework_node,
                is_recursive=True,
                dependencies=["agent-movement-and-suite"],
            ),
            display_name="Rework Plan for Suite",
        ),
    )

    # Solo Voice
    register_exportable(
        "solo-voice",
        replace_meta(
            create_blueprint_from_node(
                solo_voice_node,
                is_recursive=True,
                dependencies=["plan-for-suite-execution"],
            ),
            display_name="Solo Voice",
        ),
    )

    # Sync Unit Test
    # pylint: disable-next=redundant-keyword-arg
    register_prompt(
        "sync-unit-test",
        replace_meta(
            create_blueprint_from_node(
                coder_node["Sync Unit Test"],
                is_recursive=True,
                dependencies=[
                    "agent-movement-and-suite-with-count",
                    "element-triage-tags",
                ],
            ),
            display_name="Sync Unit Test",
        ),
        llm_invokable=True,
    )

    # Review Gaps
    register_node(
        register_prompt,
        "review-gaps",
        coder_node,
        "Gap Review",
        recursively=True,
        dependencies=["element-triage-tags"],
    )

    # Comment Banner  --------------------------------------------------------
    cb_node = coder_node["Comment Banner"]

    # Code Comment Banner in Code Comment
    register_exportable(
        "coder-comment-banner-in-code-comment",
        replace_meta(
            checkmark_nodes(
                create_blueprint_from_node(cb_node["CB in Code Comment"]),
                cb_node,
            ),
            display_name="Code Comment Banner in Code Comment",
        ),
    )

    # Code Comment Banner in Print Out
    register_exportable(
        "coder-comment-banner-in-print-out",
        replace_meta(
            checkmark_nodes(
                create_blueprint_from_node(cb_node["CB in Print Out"]),
                cb_node,
            ),
            display_name="Code Comment Banner in Print Out",
        ),
    )

    # Code Command Usage Message
    register_exportable(
        "coder-command-usage-message",
        replace_meta(
            create_blueprint_from_node(
                coder_node["Command Usage Message"],
                is_recursive=True,
                dependencies=["style-letter-case-all-caps"],
            ),
            display_name="Code Command Usage Message",
        ),
    )

    register_coder_pl_blueprints(coder_node)
