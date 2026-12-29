"""
kaye_library.registrations.git.repo_bp.py

register Repository related blueprints
"""

from kaye_engine.prompt.blueprint import get_corpus_node

from .._common import register_exportable, register_node, register_prompt

__all__ = ("register_repo_blueprints",)


def register_repo_blueprints():
    """
    register Repository Structure and the Prune Merged Branches and Submit
    Pull Request prompts, leaving the Repository Writers to
    ``documentation_bp.py``


    :raises KeyError: ``ready-land-feature`` or ``git-feature-summary`` is
            not yet registered
    """
    repo_node = get_corpus_node("Git")

    register_node(
        register_exportable,
        "repo-structure",
        repo_node,
        "Repository Structure",
    )

    # Prune Merged Branches
    register_node(
        register_prompt,
        "prune-merged-branches",
        repo_node,
        "Prune Merged Branches",
        recursively=True,
    )

    # Submit Pull Request: readies the branch, then words the pull request
    # from the feature branch summary
    register_node(
        register_prompt,
        "submit-pr",
        repo_node,
        "Submit Pull Request",
        recursively=True,
        dependencies=["ready-land-feature", "git-feature-summary"],
    )
