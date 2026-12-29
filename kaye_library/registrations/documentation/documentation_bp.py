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

from .._common import (
    register_exportable,
    register_internal,
    register_node,
    register_prompt,
)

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

    _register_repo_workflows(doc_node)


def _register_repo_workflows(doc_node):
    """
    register the invokable Repository workflow prompts under the
    Documentation root, each depending on its writer
    """
    # Create README
    register_node(
        register_prompt,
        "create-readme",
        doc_node,
        "Create README",
        recursively=True,
        dependencies=["repo-readme-writer", "style-good-writing"],
        llm_invokable=True,
    )

    # Maintain README
    register_node(
        register_prompt,
        "maintain-readme",
        doc_node,
        "Maintain README",
        dependencies=["repo-readme-writer", "style-good-writing"],
        llm_invokable=True,
    )

    # Create CHANGELOG
    register_node(
        register_prompt,
        "create-changelog",
        doc_node,
        "Create CHANGELOG",
        dependencies=["repo-changelog-writer"],
        llm_invokable=True,
    )

    # Maintain CHANGELOG
    register_node(
        register_prompt,
        "maintain-changelog",
        doc_node,
        "Maintain CHANGELOG",
        recursively=True,
        dependencies=["repo-changelog-writer"],
        llm_invokable=True,
    )

    # Create & Maintain CREDITS, Create & Maintain DEVLOG
    for doc in ("CREDITS", "DEVLOG"):
        for verb in ("Create", "Maintain"):
            register_node(
                register_prompt,
                "{}-{}".format(verb.lower(), doc.lower()),
                doc_node,
                "{} {}".format(verb, doc),
                dependencies=[
                    "repo-{}-writer".format(doc.lower()),
                    "style-good-writing",
                ],
                llm_invokable=True,
            )

    # Condense CHANGELOG
    register_node(
        register_prompt,
        "condense-changelog",
        doc_node,
        "Condense CHANGELOG",
        recursively=True,
        dependencies=["repo-changelog-writer"],
        llm_invokable=True,
    )

    # Create & Maintain Repository AGENTS
    for verb in ("Create", "Maintain"):
        register_node(
            register_prompt,
            "{}-repo-agents".format(verb.lower()),
            doc_node["agents writer"],
            "{} Repository AGENTS".format(verb),
            dependencies=["repo-agents-writer"],
            llm_invokable=True,
        )

    # Condense AGENTS and CONTEXT
    register_node(
        register_prompt,
        "condense-agents-and-context",
        doc_node,
        "Condense AGENTS and CONTEXT",
        dependencies=["repo-agents-writer", "repo-context-writer"],
        llm_invokable=True,
    )

    # Create & Maintain Repository Docs
    for verb in ("Create", "Maintain"):
        register_node(
            register_prompt,
            "{}-repo-docs".format(verb.lower()),
            doc_node["doc writer"],
            "{} Repository Docs".format(verb),
            dependencies=["repo-doc-writer"],
            llm_invokable=True,
        )

    # Maintenance Before Compact
    register_node(
        register_prompt,
        "maintenance-before-compact",
        doc_node,
        "Maintenance Before Compact",
        dependencies=["style-good-writing"],
    )
