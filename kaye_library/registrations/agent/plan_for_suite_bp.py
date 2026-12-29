"""
kaye_library.registrations.agent.plan_for_suite_bp.py

register the Plan for Suite blueprints: the planner, execution, Main and
instrumental Voices, and rework
"""

from kaye_engine.prompt.blueprint import (
    checkmark_nodes,
    create_blueprint_from_node,
    get_corpus_node,
    replace_meta,
    uncheckmark_nodes,
)

from .._common import register_exportable, register_internal, register_prompt

__all__ = ("register_plan_for_suite_blueprints",)


def register_plan_for_suite_blueprints():
    """
    register ``plan-for-suite``, ``plan-for-suite-execution``,
    ``play-suite``, ``rework-plan-for-suite``, and ``solo-voice``


    :raises KeyError: a depended-on blueprint is not yet registered
    """
    agentic_node = get_corpus_node("Agentic")

    # Plan for Suite
    plan_for_suite_node = agentic_node["Plan for Suite"]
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
