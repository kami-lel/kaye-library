## Create README

1. inspect the repository for structure, then draw material from its docs, config, manifests, and source
2. take intent and anything the repository has not captured from the conversation
3. write a section only where project information supports it, titled per [README Title](#readme-title)
4. create `README.md` at the project root, for a repository that has none, per [Repository README Writer](#repository-readme-writer), [Style Guide Markdown Format](#style-guide-markdown-format), and [Style Guide Good Writing](#style-guide-good-writing)






#### README Title

```markdown
# <Repository Name> README
```

Replace `<Repository Name>` with the real repository name.





### {description}

Use this skill when the user wants to create a new `README.md` from scratch — covering project overview, setup, usage, configuration, and contributing guidelines. Trigger even for casual requests like "write a readme" or "document this project."

### {when_to_use}

Trigger on "write a README", "create a README", "this repo has no README", or a new project needing a landing page.


































## Maintain README

1. take what changed from the conversation, then diff it against the current README to find stale, missing, or inaccurate content
2. edit in place, preserving structure and scope that still hold
3. cut what is stale, misleading, duplicated, or obsolete
4. verify every link, path, command, config name, and example against the codebase
5. prioritize the root README, keeping secondary ones scoped to their own area
6. update the README in place, then return a brief summary of the changes, per [Repository README Writer](#repository-readme-writer), [Style Guide Markdown Format](#style-guide-markdown-format), and [Style Guide Good Writing](#style-guide-good-writing)





### {description}

Updates an existing README to match the current project state — correcting stale overviews, commands, links, configuration names, and examples, pruning obsolete or duplicated content, and editing in place against the latest repository changes.

### {when_to_use}

Trigger on "update the README", "the README is stale", "sync the README with the code", or a README showing old commands or names.


































## Create CHANGELOG

1. reconstruct project history from git tags, releases, and the commit log
2. take release dates and anything the repository has not captured from the conversation
3. write one versioned section per release, newest first, each carrying its date, titled per [CHANGELOG Title](#changelog-title)
4. open with an empty `[Unreleased]` section holding all six subsections
5. close with a links block referencing every version
6. create `CHANGELOG.md` at the project root, for a repository that has none, per [Repository CHANGELOG Writer](#repository-changelog-writer), numbering versions per [Project Semantic Version](#project-semantic-version). Format per [Style Guide Markdown Format](#style-guide-markdown-format), keep entries terse per [Style Guide Briefness Style](#style-guide-briefness-style), and write per [Style Guide Good Writing](#style-guide-good-writing)





#### CHANGELOG Title

```markdown
# <Repository Name> CHANGELOG
```

Replace `<Repository Name>` with the real repository name.





### {description}

Bootstraps a `CHANGELOG.md` for a repo that has none — reconstructing dated, versioned sections from git history newest-first, with an `[Unreleased]` block and version links.

### {when_to_use}

Trigger on "create a changelog", "start a CHANGELOG", "rebuild the changelog from git history", or a repository with no `CHANGELOG.md`.


































## Maintain CHANGELOG

1. take what to log from the conversation and recent repository changes
2. file each entry under the right subsection of `[Unreleased]`, the default target for new work
3. combine with existing entries rather than duplicating; leave their wording as it stands
4. keep the links block current so every version stays referenced
5. edit in place
6. update the CHANGELOG in place, then return a brief summary of the changes, per [Repository CHANGELOG Writer](#repository-changelog-writer), [Style Guide Markdown Format](#style-guide-markdown-format), and [Style Guide Good Writing](#style-guide-good-writing)





### {description}

Use this skill when the user wants to add, fix, or reorganize entries in an existing CHANGELOG — logging new features, bug fixes, or breaking changes without overwriting existing content. Trigger even for casual requests like "update the changelog" or "log what changed."

### {when_to_use}

Trigger on "update the changelog", "log what changed", "add a changelog entry", or "fix a changelog entry".



































## Create CREDITS

1. inventory the third-party material the repository ships: asset folders, fonts, audio, vendored code, bundled libraries
2. read the license, readme, and attribution files shipped beside each, and any credits already in the README, DEVLOG, or build notes
3. take sources, authors, and licenses the repository has not captured from the conversation, and, when the user wants them, the contributors with their roles and the acknowledgments
4. write one row per asset under its section, marking every field nobody can confirm `unknown`
5. create `CREDITS.md` at the project root, for a repository that has none, per [Repository CREDITS Writer](#repository-credits-writer), [Style Guide Markdown Format](#style-guide-markdown-format), and [Style Guide Good Writing](#style-guide-good-writing), then return a brief summary listing every `unknown` field





### {description}

Bootstraps a `CREDITS.md` for a repository that has none, inventorying every third-party asset, font, sound, and bundled library it ships, with each one's source, author, and license.

### {when_to_use}

Trigger on "create a credits file", "credit our assets", "list the third-party assets", or a repository shipping third-party material with no `CREDITS.md`.

































## Maintain CREDITS

1. take added, moved, replaced, and removed third-party material from the conversation and recent repository changes
2. add a row for each new asset under its section, opening the section when the kind is new; add or update a contributor or acknowledgment the conversation names
3. update a row whose path, role, or modification changed; remove a row whose asset has left the repository
4. leave rows that still hold as they stand
5. verify every path against the repository and every link
6. update the CREDITS in place, then return a brief summary of the changes, listing any `unknown` field, per [Repository CREDITS Writer](#repository-credits-writer), [Style Guide Markdown Format](#style-guide-markdown-format), and [Style Guide Good Writing](#style-guide-good-writing)





### {description}

Updates an existing `CREDITS.md` against what changed: adds rows for new third-party assets, updates moved or modified ones, removes those the repository no longer ships.

### {when_to_use}

Trigger on "update the credits", "credit this new asset", "add attribution for", or a third-party asset added, moved, or removed.

































## Create DEVLOG

1. reconstruct the project's history from the commit log, tags, `CHANGELOG.md`, and any playtest, survey, or meeting notes in the repository
2. take the reporting cadence, the setting, and the reasons behind decisions from the conversation; ask for the cadence when neither gives it
3. group the history into periods, and write one entry per period worth telling, newest first
4. write a reason only where the record or the conversation gives one, never a guessed motive
5. create `DEVLOG.md` at the project root, for a repository that has none, per [Repository DEVLOG Writer](#repository-devlog-writer), [Style Guide Markdown Format](#style-guide-markdown-format), and [Style Guide Good Writing](#style-guide-good-writing), then return a brief summary listing every entry written





### {description}

Bootstraps a `DEVLOG.md` for a repository that has none, reconstructing one entry per period, newest first, from the commit log, tags, CHANGELOG, and playtest notes.

### {when_to_use}

Trigger on "start a devlog", "create a DEVLOG", "write a dev diary from the history", or a repository with no `DEVLOG.md`.

































## Maintain DEVLOG

1. take the period's work from the conversation, the commits since the newest entry, `[Unreleased]` in the CHANGELOG, and any new playtest, survey, or review notes
2. add a new entry directly under the title, or extend the newest entry when it covers the current period
3. tie every fix to its finding and every change of approach to its reason; ask for a reason the record does not give, never invent one
4. save each screenshot the user supplies into `DEVLOG-assets/`, named and captioned per [Repository DEVLOG Writer](#repository-devlog-writer), leaving a Loud `TODO` wherever a needed screenshot is missing; chart the period's data in Mermaid where it fits
5. leave past entries as written, except to correct a factual error or point a leftover forward to the entry that takes it up
6. update the DEVLOG in place, then return a brief summary of the changes, per [Repository DEVLOG Writer](#repository-devlog-writer), [Style Guide Markdown Format](#style-guide-markdown-format), and [Style Guide Good Writing](#style-guide-good-writing)





### {description}

Adds the current period's entry to an existing `DEVLOG.md`: findings, fixes tied to them, other work, leftovers, and captioned screenshots, leaving past entries as written.

### {when_to_use}

Trigger on "write this week's devlog", "add a devlog entry", "log the playtest findings", or a period's work ready to record.

































