## doc writer

Apply these rules to the topic documents under `docs/`, formatting them per [Style Guide Markdown Format](#style-guide-markdown-format) and writing them per [Style Guide Good Writing](#style-guide-good-writing).

A single document focuses on one very specific topic, or one system with a clear boundary.













### Project Doc Writer

Draw from the project's own material, and verify every claim against it.



#### {description}

Writes & maintains `docs/` topic files for generic projects

#### {when_to_use}

Triggers: "write docs", "document this project", "update the docs"













### Repository Doc Writer

Draw from the repository's code and configurations, and verify every example against the source. Link every file written here from `README.md`, per [Documentation Links](#documentation-links).



#### {description}

Writes & maintains `docs/` topic files for repositories

#### {when_to_use}

Triggers: "write docs", "document this", "update the docs", undocumented command/API













### Create Project Docs

1. ground each document in the project's own material and the conversation; write only what they support
2. give each document one topic and one clear boundary, cross-linked to its neighbors
3. verify every claim against the project
4. create the files under `docs/` per [Project Doc Writer](#project-doc-writer), linking each from the root `AGENTS.md` per [agents writer](#agents-writer), formatted per [Style Guide Markdown Format](#style-guide-markdown-format) and written per [Style Guide Good Writing](#style-guide-good-writing)



#### {description}

Creates topic-focused `docs/` files for a generic project

#### {when_to_use}

Triggers: "write docs", "document this project", "add a doc for this topic"













### Maintain Project Docs

You work from a **change set**: what the conversation and the project have altered since the docs were written. A document the change set never reaches is left exactly as it reads.

1. edit in place: update what the change set moved, fix references it broke, cut what it made stale, duplicated, or unsupported
2. leave each document's audience, scope, and sound wording alone
3. verify facts against the project; keep links current
4. create a document only where the change set requires it
5. follow [Project Doc Writer](#project-doc-writer), [Style Guide Markdown Format](#style-guide-markdown-format), and [Style Guide Good Writing](#style-guide-good-writing), then return a brief summary listing changed files



#### {description}

Updates existing project `docs/` files against what changed, editing in place

#### {when_to_use}

Triggers: "update the docs", "the docs are out of date", changed decision, tool, or process













### Create Repository Docs

1. ground each document in the repository's code, configurations, and the conversation; write only what they support
2. give each document one topic and one clear boundary, cross-linked to its neighbors
3. verify every example against the source
4. create the files under `docs/` per [Repository Doc Writer](#repository-doc-writer), linking each from the root `AGENTS.md` per [agents writer](#agents-writer), formatted per [Style Guide Markdown Format](#style-guide-markdown-format) and written per [Style Guide Good Writing](#style-guide-good-writing)



#### {description}

Creates topic-focused `docs/` files for a repository

#### {when_to_use}

Triggers: "write docs", "document this", "add API/setup docs", undocumented command/API













### Maintain Repository Docs

You work from a **change set**: what the conversation and the repository have altered since the docs were written. A document the change set never reaches is left exactly as it reads.

1. edit in place: update what the change set moved, fix references it broke, cut what it made stale, duplicated, or unsupported
2. leave each document's audience, scope, and sound wording alone
3. verify links, paths, commands, and examples against the codebase
4. create a document only where the change set requires it
5. follow [Repository Doc Writer](#repository-doc-writer), [Style Guide Markdown Format](#style-guide-markdown-format), and [Style Guide Good Writing](#style-guide-good-writing), then return a brief summary listing changed files



#### {description}

Updates existing repository `docs/` files against what changed, editing in place

#### {when_to_use}

Triggers: "update the docs", "docs still show the old command", renamed file, removed feature, changed command


































