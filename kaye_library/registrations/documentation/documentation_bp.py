"""
kaye_library.registrations.documentation.documentation_bp.py

register Documentation related blueprints: the AGENTS and Doc Writers with
their Create and Maintain workflows, and the Repository README, CHANGELOG,
CONTEXT, CREDITS, and DEVLOG Writers
"""

from kaye_engine.prompt.blueprint import (
    create_blueprint_from_node,
    get_corpus_node,
    replace_meta,
)

from .._common import register_exportable, register_internal, register_node

__all__ = ("register_documentation_blueprints",)


def _register_agents_writer(slug, leaf_name):
    """
    register one AGENTS Writer version, ``leaf_name``
    """
    register_node(
        register_exportable,
        slug,
        get_corpus_node("Documentation")["agents writer"],
        leaf_name,
        recursively=True,
        dependencies=["proj-agents"],
    )


def _register_doc_writer(slug, leaf_name):
    """
    register one Doc Writer version, ``leaf_name``
    """
    register_node(
        register_exportable,
        slug,
        get_corpus_node("Documentation")["doc writer"],
        leaf_name,
        recursively=True,
        dependencies=[
            "proj-docs",
            "style-good-writing",
            "element-secondary-language-marking",
            "agent-files-and-folders",
        ],
    )


def _register_workflow(slug, container_name, name, writer_slug):
    """
    register the workflow ``name`` from ``container_name``, depending on
    its writer ``writer_slug``
    """
    register_node(
        register_exportable,
        slug,
        get_corpus_node("Documentation")[container_name],
        name,
        dependencies=[writer_slug],
    )


def _register_changelog_writer():
    """
    register Repository CHANGELOG Writer
    """
    changelog_node = get_corpus_node("Documentation")[
        "Repository CHANGELOG Writer"
    ]

    bp = create_blueprint_from_node(
        changelog_node,
        is_recursive=True,
        dependencies=[
            "style-briefness-style",
            "proj-version-extended",
            "proj-version-title",
            "style-good-writing",
        ],
    )

    register_exportable(
        "repo-changelog-writer",
        replace_meta(bp, display_name="Repository CHANGELOG Writer"),
    )


def register_documentation_blueprints():
    """
    register the internal ``proj-agents`` and ``proj-docs`` bases, the
    Project and Repository AGENTS and Doc Writers, their Create and
    Maintain workflows, and the Repository README/CHANGELOG/CONTEXT/
    CREDITS/DEVLOG Writers


    :raises KeyError: ``proj-version-extended``, ``proj-version-title``,
            ``style-briefness-style``, ``style-good-writing``,
            ``dt-stamp-dt9``, ``style-markdown-file-assets``,
            ``element-triage-tags``, or ``agent-files-and-folders`` is not
            yet registered
    """
    doc_node = get_corpus_node("Documentation")

    register_node(
        register_internal,
        "proj-agents",
        doc_node,
        "agents writer",
    )

    register_node(
        register_internal,
        "proj-docs",
        doc_node,
        "doc writer",
    )

    _register_agents_writer("proj-agents-writer", "Project AGENTS Writer")
    _register_agents_writer("repo-agents-writer", "Repository AGENTS Writer")

    _register_doc_writer("proj-doc-writer", "Project Doc Writer")
    _register_doc_writer("repo-doc-writer", "Repository Doc Writer")

    for verb in ("Create", "Maintain"):
        _register_workflow(
            "{}-project-agents".format(verb.lower()),
            "agents writer",
            "{} Project AGENTS".format(verb),
            "proj-agents-writer",
        )
        _register_workflow(
            "{}-project-docs".format(verb.lower()),
            "doc writer",
            "{} Project Docs".format(verb),
            "proj-doc-writer",
        )

    register_node(
        register_exportable,
        "repo-readme-writer",
        doc_node,
        "Repository README Writer",
        dependencies=[
            "style-briefness-style",
            "element-secondary-language-marking",
        ],
    )

    register_node(
        register_exportable,
        "repo-context-writer",
        doc_node,
        "Repository CONTEXT Writer",
    )

    _register_changelog_writer()

    register_node(
        register_exportable,
        "repo-credits-writer",
        doc_node,
        "Repository CREDITS Writer",
        dependencies=["style-briefness-style", "style-good-writing"],
    )

    register_node(
        register_exportable,
        "repo-devlog-writer",
        doc_node,
        "Repository DEVLOG Writer",
        dependencies=[
            "style-briefness-style",
            "style-good-writing",
            "dt-stamp-dt9",
            "proj-version-title",
            "style-markdown-file-assets",
            "element-triage-tags",
            "style-markdown-diagrams",
        ],
    )
