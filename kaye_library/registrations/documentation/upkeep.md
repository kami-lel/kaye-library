## Condense CHANGELOG

1. reword every `[Unreleased]` entry into changelog style — concise, high-level, free of implementation detail
2. keep existing subsections and their grouping; drop nothing that still applies
3. for each entry, judge whether it warrants an [Admonition for Breaks or Hazards](#admonitions-for-breaks-and-hazards), and add it under the relevant `[Unreleased]` subsection when it does
4. update the CHANGELOG in place, then return a brief summary of the changes, per [Style Guide Markdown Format](#style-guide-markdown-format) and [Style Guide Good Writing](#style-guide-good-writing)




#### Admonitions for Breaks and Hazards

Two kinds, each placed under the relevant subsection. Both are exceptional — a changelog with nothing dangerous to say carries none.

- `> [!WARNING]`: a break in the **public** interface — removed or renamed api, changed signature or return, dropped runtime or platform. Name what broke and what the reader must do before upgrading
- `> [!CAUTION]`: a bug serious enough that staying on an affected version is a hazard. Name the symptom and, once known, the version that fixes it




### {description}

Condenses `CHANGELOG.md`'s `[Unreleased]` section for release: rewords its entries into concise, high-level changelog style and adds Admonitions for Breaks and Hazards where warranted.

### {when_to_use}

Trigger on "condense the changelog", "tidy the Unreleased section", "reword the changelog for release", or "add Breaks and Hazards".




































## Condense AGENTS and CONTEXT

You work from the **files alone**: no change set, no conversation to draw on, nothing new to add. Every line already there is read once and then kept, shortened, moved, or dropped.

1. find every AGENTS and CONTEXT pair in the tree, the root and each scoped layer; read each file whole, judging every section on whether it still earns the space it takes
2. drop what has gone stale: a workflow nobody follows now, a plan already landed or abandoned, a migration finished, an implementation detail the code has since moved past
3. drop what the code already answers on its own — restated file trees, signatures, config values, anything a reader would check in the source before believing the document
4. merge what repeats within a file, and move anything sitting on the wrong side of the pair to its counterpart rather than restating it; cut from a scoped file anything its parent already states
5. shorten what survives: same meaning, fewer words, AGENTS directive and imperative, CONTEXT descriptive and explanatory
6. hold AGENTS lean enough to stay in context: the commands an agent must run and the rules it must obey, nothing more
7. hold CONTEXT to what explains the system as it stands, never to how it came to stand that way
8. add nothing the files did not already carry; name a gap you find in your summary rather than filling it
9. update the files in place, then return a brief summary of the changes, per [Repository AGENTS Writer](#repository-agents-writer), [Repository CONTEXT Writer](#repository-context-writer), [Style Guide Markdown Format](#style-guide-markdown-format), and [Style Guide Good Writing](#style-guide-good-writing)




### {description}

Shrinks an existing AGENTS and CONTEXT pair, root and scoped layers alike: reads each whole, drops finished plans, dead workflows, superseded detail, anything the code already answers, tightens the rest, adds nothing

### {when_to_use}

Fires when the pair has outgrown its content: an `AGENTS.md` too long to keep in context, a "Planned" or "In Progress" or "Migration" section describing finished work, a directory tree the source now contradicts, one rule stated in both files. Also "AGENTS.md is 600 lines", "cut CLAUDE.md down", "why is CONTEXT.md so long". Apply unasked before a release or handoff. Not when new work needs recording








































## Maintenance Before Compact

Before context is compacted, capture this session's durable changes so nothing is lost — log them and update the agent-facing docs. Format per [Style Guide Markdown Format](#style-guide-markdown-format) and write per [Style Guide Good Writing](#style-guide-good-writing).





#### Instructions

- identify the session's changes once, from the conversation, working diffs, and existing `[Unreleased]` entries, then reuse that set below
- [Maintain CHANGELOG](#maintain-changelog) → record those changes; the unreleased-only and deduplication rules come from that skill
- [Maintain Repository AGENTS](#maintain-repository-agents) → update for any command, convention, or constraint the session moved, in the layer nearest the changed files
- update the `CONTEXT.md` nearest the changed files directly for any architecture the session moved, per [Repository CONTEXT Writer](#repository-context-writer)
- skip a step the session gives nothing relevant to





#### Output

Update the affected files in place, leaving unrelated files untouched.












### {description}

Logs a session's durable changes before context compaction — recording them in `CHANGELOG.md` and syncing `AGENTS.md` and `CONTEXT.md` — identifying the change set once from the conversation, working diffs, and existing `[Unreleased]` entries.

### {when_to_use}

Trigger on "before compact", "context is about to compact", "save this session's progress", or "log the session's changes before the context fills".

### {[Claude:Skill] Usage}

Invoke `maintain-changelog` and `maintain-repo-agents` skills via `Skill` tool.

### {[Grok:skill] Usage}

Read the `SKILL.md` of `maintain-changelog` and `maintain-repo-agents` skills with `read_file`, and follow it.

### {[Hermes:skill_view] Usage}

Load `maintain-changelog` and `maintain-repo-agents` skills with `skill_view`.
