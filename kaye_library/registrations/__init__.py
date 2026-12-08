"""
kaye_library.registrations.__init__.py

register every kaye-library blueprint and abbr glossary; ``*_bp.py`` imports stay function-local until the corpus
tree is loaded
"""

from .agent.agent_glossary import register_agent_abbr_glossaries
from .amanuensis.amanuensis_glossary import register_amanuensis_abbr_glossaries
from .coder.coder_glossary import register_coder_abbr_glossaries
from .datetime.datetime_glossary import register_datetime_abbr_glossaries
from .element.element_glossary import register_element_abbr_glossaries
from .git.git_glossary import register_git_abbr_glossaries
from .personality.personality_glossary import (
    register_personality_abbr_glossaries,
)
from .secretary.secretary_glossary import register_secretary_abbr_glossaries
from .style.style_glossary import register_style_abbr_glossaries
from .u3d.u3d_glossary import register_u3d_abbr_glossaries

__all__ = (
    "register_kaye_library_abbr_glossaries",
    "register_kaye_library_blueprints",
)


def register_kaye_library_blueprints():
    """
    register every kaye-library blueprint into kaye-engine's
    ``blueprint_registry``, in dependency order


    :raises ValueError: the default corpus tree is not yet loaded
    """
    from .agent.agent_bp import (  # pylint: disable=C0415
        register_agent_blueprints,
        register_agent_files_and_folders_blueprint,
    )
    from .amanuensis.amanuensis_bp import (  # pylint: disable=C0415
        register_amanuensis_blueprints,
    )
    from .chat.chat_bp import (  # pylint: disable=C0415
        register_chat_blueprints,
    )
    from .coder.coder_bp import (  # pylint: disable=C0415
        register_coder_blueprints,
    )
    from .datetime.datetime_bp import (  # pylint: disable=C0415
        register_datetime_blueprints,
    )
    from .element.element_bp import (  # pylint: disable=C0415
        register_element_blueprints,
    )
    from .personality.personality_bp import (  # pylint: disable=C0415
        register_personality_blueprints,
    )
    from .project.project_bp import (  # pylint: disable=C0415
        register_project_blueprints,
    )
    from .git.branch_bp import (  # pylint: disable=C0415
        register_branch_blueprints,
    )
    from .git.repo_bp import (  # pylint: disable=C0415
        register_repo_blueprints,
    )
    from .git.workflow_bp import (  # pylint: disable=C0415
        register_repo_workflow_blueprints,
    )
    from .general.general_bp import (  # pylint: disable=C0415
        register_general_blueprints,
    )
    from .git.git_bp import (  # pylint: disable=C0415
        register_git_blueprints,
    )
    from .letter_case.letter_case_bp import (  # pylint: disable=C0415
        register_letter_case_blueprints,
    )
    from .meta_prompt.meta_prompt_bp import (  # pylint: disable=C0415
        register_meta_prompt_blueprints,
    )
    from .p4v.p4v_bp import (  # pylint: disable=C0415
        register_p4v_blueprints,
    )
    from .secretary.secretary_bp import (  # pylint: disable=C0415
        register_secretary_blueprints,
    )
    from .style.style_bp import (  # pylint: disable=C0415
        register_style_blueprints,
    )
    from .u3d.u3d_bp import (  # pylint: disable=C0415
        register_u3d_blueprints,
    )

    register_agent_blueprints()
    register_style_blueprints()
    register_letter_case_blueprints()
    register_element_blueprints()
    register_datetime_blueprints()
    register_agent_files_and_folders_blueprint()
    register_project_blueprints()
    register_branch_blueprints()
    register_repo_blueprints()
    register_repo_workflow_blueprints()
    register_general_blueprints()
    register_git_blueprints()
    register_p4v_blueprints()
    register_personality_blueprints()
    register_chat_blueprints()
    register_coder_blueprints()
    register_u3d_blueprints()
    register_meta_prompt_blueprints()
    register_amanuensis_blueprints()
    register_secretary_blueprints()


def register_kaye_library_abbr_glossaries():
    """
    register every kaye-library abbr glossary, one call per feature
    group, order-independent
    """
    register_agent_abbr_glossaries()
    register_amanuensis_abbr_glossaries()
    register_coder_abbr_glossaries()
    register_datetime_abbr_glossaries()
    register_element_abbr_glossaries()
    register_git_abbr_glossaries()
    register_personality_abbr_glossaries()
    register_secretary_abbr_glossaries()
    register_style_abbr_glossaries()
    register_u3d_abbr_glossaries()
