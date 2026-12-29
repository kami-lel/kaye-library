"""
kaye_library.registrations.project.project_bp.py

register Project related blueprints
"""

from kaye_engine.prompt.blueprint import get_corpus_node

from .._common import (
    register_exportable,
    register_internal,
    register_leaf,
    register_node,
    register_prompt,
)

__all__ = ("register_project_blueprints",)


def _register_semantic_version_extended():
    """
    register Semantic Version Extended with its parent
    """
    register_leaf(
        register_exportable,
        "proj-version-extended",
        ["Projects", "Project Semantic Version"],
        "Semantic Version Extended",
        dependencies=["proj-version"],
    )


def register_project_blueprints():
    """
    register Project Semantic Version, its Semantic Version Extended
    sibling, the Semantic Version Title depending on the internal
    ``proj-version-bump``, the internal ``proj-context-engineering``
    blueprint, and Equip Project for Agent
    """
    proj_node = get_corpus_node("Projects")

    register_node(
        register_exportable,
        "proj-version",
        proj_node,
        "Project Semantic Version",
        is_user_invokable=False,
        llm_invokable=False,
    )

    _register_semantic_version_extended()

    register_node(
        register_internal,
        "proj-version-bump",
        proj_node["Project Semantic Version"],
        "semantic version bump",
        dependencies=["proj-version"],
    )

    register_leaf(
        register_exportable,
        "proj-version-title",
        ["Projects", "Project Semantic Version"],
        "Semantic Version Title",
        dependencies=["proj-version-bump"],
    )

    register_node(
        register_internal,
        "proj-context-engineering",
        proj_node,
        "Project Context Engineering",
        recursively=True,
    )

    register_node(
        register_exportable,
        "equip-proj-for-agent",
        proj_node,
        "Equip Project for Agent",
        dependencies=["proj-context-engineering"],
    )

    register_node(
        register_prompt,
        "initialize-repo",
        proj_node,
        "Initialize Repository",
        dependencies=["style-good-writing"],
    )

    register_node(
        register_exportable,
        "repo-structure",
        proj_node,
        "Repository Structure",
    )
