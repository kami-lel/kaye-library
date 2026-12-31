# kaye-library CHANGELOG














## [Unreleased]

### Added

- `Documentation` root node: every document writer and its workflows

### Changed

- **Breaking:** node paths moved, so a consumer selecting one by path must repoint it; skill names unchanged
    - `Projects` → `Documentation`: `agents writer`, `doc writer`
    - `Git` → `Documentation`: the README, CHANGELOG, CONTEXT, CREDITS, and DEVLOG writers, every Create, Maintain, and Condense workflow, Maintenance Before Compact
    - `Git` → `Projects`: Repository Structure, Initialize Repository
    - `Coder` → `Agentic`: Plan for Suite, with its Execution, Play Suite, Solo Voice, and Rework sections
- corpus files over 600 lines split by functional group; each group package lists its own in `CORPUS_SOURCES`
- `general` and `letter_case` registration packages folded into `style`
- `push-event-to-calendar`, `push-task-to-gtd`: 2 separate Movements, build the table & stop, then push only on the user's instruction
- `tally-spending-and-earning`: Date column takes the effective date first, eg the day of a flight, else the transaction date

### Deprecated

### Removed

### Fixed

### Security













## 2026-12-24: Major Release [2.0.0]

### Added

- `tally-spending-and-earning`: transaction text or images to spreadsheet rows, into Google Sheets, an Excel file, or a Markdown table (`tally-category-abbr` glossary; a consumer lists known parties under it)
- chat commands `a` (all), `y` (yes), `n` (no) beside `c` & `v`
- `element-alphabetical-sequence-numbering`: encircled letter as numbering or command
- `secretary` report file: edited in place for a blockage & its resolution; blockage lines & dispatch stay in chat
- `good-morning`, `good-week`: blockage content written in chat after the report file
- `Date and Time` corpus root & `registrations/dt/` module
- `dt-stamp-all`, `dt-stamp-dt9`, `dt-stamp-dtd`, `dt-stamp-dt4`: date time stamps (`dt-stamp-abbr` glossary), sharing the internal `dt-stamp-core` (Gregorian calendar, 24-hour clock, separator & compact variants), `dt-days-of-week` & `dt-stamp-timezone-abbr` (`dt-timezone-abbr` glossary: timezone codes & `~` range)
- keybinding writers: controller face, create, touchpad, bumper, trigger, paddle & Fn button symbols; touchpad press & swipe modifiers
- xAI Grok support: `kaye-library grok`, alias `k`; Grok tool names in skill & prompt text; [usage doc](docs/grok-usage-doc.md)
- releases: Grok installers, prompt files & marketplace folders `.grok-plugin/`, `.cursor-plugin/`

> [!WARNING]
> Grok support is not yet thoroughly tested in the real Grok clients: some steps may not work as described

### Changed

- keybinding glossaries: left keys listed before right
- `style-letter-case-kebab-case`, `style-letter-case-pascal-case`: rules for spaces, numbers & other symbols (`_`)
- date and time skills & glossaries split from `Elements`, renamed `element-dt-year-month-day-format`, `element-dt-month-day-format`, `element-dt-time-format` → `dt-stamp-dt9`, `dt-stamp-dtd`, `dt-stamp-dt4`, other `element-dt-*` → `dt-*`, `glossary-element-dt-days-of-week` → `glossary-dt-days-of-week`
- `kaye-engine` pin → `v14.0.0`; affordance sidecars meaning "no tool" renamed `Fallback` → `Lack`
- `sweep-email-inbox` categories: strict priority order (Admin 4, Career 5, Entertainment 6, Newsletter 7, Receipt 8); marketing mail goes to Commercial, banking to Admin, Newsletter limited to informational digests
- `secretary` node headings: Title Case for skills, lowercase for the rest

> [!WARNING]
> Requires `kaye-engine` `v14.0.0`: upgrade it together with this release

### Removed

- chat directive `n` (next) & `Directive` section
- `agent-chat-directive-abbr` glossary, replaced by `agent-chat-encircled-letter-command-abbr`

> [!WARNING]
> Breaking: switch references to the new glossary name; node `Directive` gone, list now under `Alphabetical Sequence Numbering in Chat`

- node `Date and Time Format` under `Elements`

> [!WARNING]
> Breaking: switch `element-dt-*` references to `dt-*` (the 3 date & time formats to `dt-stamp-dt9`, `dt-stamp-dtd`, `dt-stamp-dt4`), and `#date-and-time-format` links to `#date-and-time`; no aliases

### Fixed

- `secretary` reports: 1 info field per line
- `recap-today`, `recap-yesterday`, `ready-land-feature`, `submit-pr`: stray tool sections of other clients no longer printed

### Security













## 2026-12-03: Patch Release [1.6.4]

### Added

- reports sent as 1 `.md` file where supported
- internal `persona-coder`

### Changed

- `coder`: rewritten for code agents, leaner
- `plan-for-suite`: confirms before running; self-contained Plan, more Voices
- Secretary prompts: clearer, contradictions gone
- `style-heading-separation`: 1 empty line b/t stacked headers
- `Diagrams` heading -> `Mermaid Diagrams`

> [!WARNING]
> Breaking: `coder` now builds on `chat-basic` & `persona-coder`: move `chat` / `persona` overrides there; update `Diagrams` links & paths

### Fixed

- `good-morning`, `good-week`: full format for every report part













## 2026-12-01: Patch Release [1.6.3]

### Added

- `appraise-stock`: scans companies or ticker symbols for new outside news, one report section per stock, link preview cards where `Claude:link-preview-display` is present; its stock app URLs live in `secretary/stock-sources.md`, spliced by the library-registered `secretary-stock-source` substitution
- `scan-event-radar-daily`, `scan-event-radar-weekly`: an itinerary card, one tab per day, ahead of the Markdown briefs where `Claude:itinerary-display` is present
- `hunt-job-opportunity`, `sweep-email-inbox`: link preview cards where `Claude:link-preview-display` is present, the jobs one card per job and the mail one call per category; the Markdown reports stay for every other target

### Changed

- `play-suite`: a subagent-mode Voice's `Agent` call now sets every field, its `description` `<emoji> Solo Voice`, and a minimal `model` and `effort` guessed from the Voice's Movements

### Fixed

- `good-morning`, `good-week`: reports no longer come out condensed; each Reporting node states the report order and sends each part to the exact format of its own skill
- `sweep-email-inbox`, `appraise-stock`, `hunt-job-opportunity`, `scan-event-radar-daily`, `scan-event-radar-weekly`, `good-morning`, `good-week`: report headings no longer vanish between display tool calls; each heading is written as message text right before the tool call it heads, never as the cards' JSON













## 2026-11-28: Patch Release [1.6.2]

### Added

- Suite and Git usage guide: how to plan and run a Suite and every Git skill, with a worked session, in English and Simplified Chinese
- chat directive `n` (next), beside `c` and `v`

### Changed

- `plan-for-suite`: Plan file fixes its `##` layout; branch, worktree, merge, and push work become Housekeeping Movements
- voice branch renamed instrumental branch
- README and docs name the assistant Kaye













## 2026-11-27: Patch Release [1.6.1]

### Added

- `agent-movement-and-suite`: Voice joins Suite & Movement; Main Voice run by main session, instrumental Voices agent-only & parallel, each on own voice branch & linked worktree, soloed by a subagent or run in its own session; hierarchy `Round < Movement < Voice < Suite`; 🎌 marks Voice merge back; Voices named by instrument via new `agent-movement-and-suite-voice-instrument` glossary
- `solo-voice` skill: runs 1 instrumental Voice whole, Movements in order, 1 commit each, never merging or asking; ends w/ 1 report

### Changed

- `play-suite`: starts each instrumental Voice after its dependencies, merges voice branch back on report, marks 🎌, uproots worktree
- `plan-for-suite`: new Bar 2 Decide picks feature branch, linked worktree & Voices; Plan holds 1 section per Voice, order from numbering or `## Order` Mermaid graph; Movement Order field dropped
- `halt-each-movement`, `cascade-all-movements`: govern Main Voice only; instrumental Voice runs whole, reviewed at merge back; only main session writes Dispatch Marks
- Movement Notation drops the total: `🧩a`, `🎻a` per Voice; only a Main Voice 🎏 line writes `🧩a\b`; dispatch marks move to own node
- `1 Movement = 1 commit`, was "often" one
- `tend-linked-wt`, `plant-linked-wt`, `uproot-linked-wt`: a linked worktree holds 1 branch of any kind, folder `REPO-WT-BRANCH`; each instrumental Voice gets its own
- Plan for Suite Execution split: shared rules in `Plan for Suite: Execution`, Main Voice rules in `Play Suite`, shared w/ `solo-voice`
- `proj-version-title`: rewritten as `BUMP TYPE VERSION`, TYPE never dropped; `repo-changelog-writer` headings `## DATE: TITLE` w/ version as link
- Project Context Engineering: Explore walks scoped AGENTS & CONTEXT files root to edited folder, closest wins; writers, maintainers, `condense-agents-and-context`, `review-gaps` & `ready-*` skills cover every layer; local layers gitignored
- `repo-devlog-writer`, `maintain-devlog`: period data charted in Mermaid where it fits

> [!WARNING]
> Breaking: skill `execute-plan-for-suite` renamed `play-suite`, no alias; a Plan file whose preface names the old skill needs the new name; content keyed on node `Plan for Suite: Bar 4: Execution` or `Plan for Suite: Solo Voice` no longer renders













## 2026-11-23: Minor Release [1.6.0]

### Added

- `element-secondary-language-marking` skill: key term in a secondary language goes in `[]`; the Project & Repository Doc Writers & README Writer depend on it
- Simplified Chinese docs: English key terms glossed in `[]`
- skill catalog docs: `g`, `gi`, `ig` commit shorthands explained under `commit-sense`, in English & Simplified Chinese
- `agent-task-blockage-workaround`: `Unblocked Report` states only what is new on resume; `[web] Usage` unblocks web access by asking permission for an alternative method or pasted content
- `good-week`: when Bar 1 & Bar 2 both meet a task blockage, the partial report comes first
- `style-markdown-heading`, `style-markdown-list`, `style-markdown-math`, `style-markdown-diagrams`, `style-markdown-reference-link` skills: each rule of the former Extended Markdown Format as its own skill
- `agent-files-and-folders` skill: the Files & Folders rules alone; `plan-for-suite`, `dispositor` & the Project & Repository Doc Writers depend on it

### Changed

- `kaye-engine` pin `v13.0.1` -> `v13.0.2`
- `{[ClaudeVSC]}` sidecars in Coder & Meta Prompt renamed `{[for Claude VSC]}`, following the engine; Meta Prompt's closing prompt file link now reaches Claude VSC
- Turn Progress Dispatch: Movement & Suite decoratives (🎏, 🏁) & Discourse Unit terms move under Movement and Suite, in new glossaries `agent-movement-and-suite-decorative` & `agent-movement-and-suite-discourse-unit`; chat keeps Turn, Round, Bar
- `agent-movement-and-suite` is a dependency of every Movement-structured workflow: feature landing, version release, `push-event-to-calendar`, `push-task-to-gtd`, `sweep-email-inbox`
- `Co-author Trailer` bans a generic model or provider name, even when a harness instructs one
- `agent-unreachable-task-workaround` blueprint renamed `agent-task-blockage-workaround`
- `commit-sense`, `commit-sense-branch-merging`: examples sit under `{for Kaye}` nodes with Kaye's trailer; a merge message always carries it
- Meta Prompt: `Explain Constraints` -> `Instruct Directly`, plain commands with minimal explanation
- Personality `{in chat}`: Rapport Content (formerly Personality Content) always opens with the signifier & must be creative; a rapport-only response drops the blockquote

> [!WARNING]
> Breaking: blueprint `agent-unreachable-task-workaround` renamed `agent-task-blockage-workaround`, & `{[ClaudeVSC]}` sidecars renamed `{[for Claude VSC]}`; consumers selecting or keying on the old names switch to the new

### Removed

- `style-markdown-extended` skill & its `Extended Markdown Format` heading: depend on the 5 `style-markdown-*` skills instead

> [!WARNING]
> Breaking: skill `style-markdown-extended` gone; consumers depending on it switch to the 5 `style-markdown-*` skills













## 2026-11-21: Patch Release [1.5.1]

### Added

- `{in chat}` sidecar: Personality/Task split & Kaye format example, on in `chat-kaye`, `chat-basic-kaye`, `coder` only
- `persona`: internal, persona-free persona layer; the entry's render profile picks the persona
- Claude usage doc: marketplace users paste the system prompt by hand, from the release's `claude-system-prompt-chat.md` / `-coder.md`

### Changed

- `kaye-engine` pin `v13.0.0` -> `v13.0.1`
- Personality Signature -> Signature
- bold **key words** generously: Markdown Format & list Emphasis rules reworded, every doc writer inherits them
- Kaye regrouped into kind nodes under `{for Kaye}`; `personality-kaye.md` folded into `personality.md`
- `coder` builds on `chat` & `persona`, no longer `chat-kaye`

### Removed

- `persona-kaye`, `persona-kaye-speech-habit`: replaced by `persona`

> [!WARNING]
> Breaking: blueprints `persona-kaye` & `persona-kaye-speech-habit` gone, & `coder` no longer depends on `chat-kaye`; consumers overriding or depending on them switch to `persona` / `chat`













## 2026-11-18: Minor Release [1.5.0]

### Added

- `repo-credits-writer`, `create-credits`, `maintain-credits`: `CREDITS.md` w/ per-kind asset tables: path, source, author, license
- `repo-devlog-writer`, `create-devlog`, `maintain-devlog`: `DEVLOG.md` journal, newest first: findings → fixes, leftovers, captioned screenshots
- Project Context Engineering folder example: optional `CREDITS.md` & `DEVLOG.md`
- `style-markdown-file-assets`: each `.md` file's assets in sibling `<name>-assets/` folder, linked by relative `./` path; DEVLOG writer follows it
- `scrub-landed-feature`, `scrub-released-version`: post-merge clean-up as own skills; report, then on approval push, delete/prune merged branches, uproot worktree or fast-forward `dev` & bump it to next patch alpha, eg `1.2.5` -> `1.2.6-alpha`
- `Personality` root w/ Personality Formatting rule; `person-signifier` glossary w/ the Kaye signifier, which a consumer extends w/ its own personas
- internal `persona-kaye` blueprint, over internal `persona-kaye-speech-habit`: Kaye persona under Personality Formatting rule & its address-free speech habits
- `Personality Signature` under `Personality`: each persona's name under its `{for <persona>}` section; `persona-kaye` carries the heading & Kaye's section alone, so a consumer's personas nested beside it stay out

### Changed

- `coder`: Kaye Peer Coder, Coder rules over `chat-kaye`, always applied; language profiles stay persona-free
- chat stack registers in every setup, not standalone only; a second registration raises
- `Co-author Trailer`: trailer only for changes you wrote, none for a message alone; never a generic AI trailer; each persona's full trailer behind its `{for <persona>}` sidecar, moved in from consumer; `commit-sense`, `commit-sense-branch-merging` sign as Kaye via `{for Kaye}`
- `kaye-engine` pin `v12.0.0` -> `v13.0.0`, which adds the registration helpers
- `kamilog` pin `v3.0.0` -> `v3.0.1`, which adds the native `tmp` badge
- `land-feature`, `release-version`: final approval & push Movements delegate to scrub skills
- `commit-sense-branch-merging`: links feature, hotfix, release branch definitions; hotfix & release named `hotfix/VERSION`, `release/VERSION`
- `plan-for-suite`: Plan may mark independent Movements for parallel run, each in own linked worktree & feature branch via `tend-linked-wt`; optional, never required
- Claude marketplace named `kaye-library`, not `kaye-engine`, since kaye-engine names a marketplace by repo name; usage docs & console test follow
- chat layered: internal `chat-basic` (persona-free rules), internal `chat` (`chat-basic` alone), internal `chat-basic-kaye` (+ `persona-kaye`, Hermes soul), exportable `chat-kaye` (`chat` + `persona-kaye`, always applied, `for Kaye`); `coder` depends on `chat-kaye`; a consumer replaces `chat` w/ `override_blueprint` & re-homes `chat-kaye`
- `persona-kaye` takes the whole Kaye node less its speech habit, so a consumer's nested Kaye sections ride along, gated by their sidecars
- `scan-event-radar-daily` drops the whole week gather Bar, so a node a consumer nests beneath it leaves the daily skill too
- registration helpers (`register_node`, `register_leaf`, `glossary_blueprint`, `register_md_file_dynamic_substitution`, consumer registrars) come from `kaye-engine`; `_common.py` keeps the consumer name, one `bind_registrars` line & `register_children`; 7 local `_register_internal` copies & every post-registration `entry.blueprint =` write gone, renders unchanged
- skill catalog doc reworked for newcomers: groups reordered most-used first (Agentic, Repository & Project, Git, Coder; supporting groups last) in README & catalog; tables, plain-language intros, bolded key terms; exact skill count dropped
- zh-CN README, skill catalog & Claude usage docs reworded into native Chinese developer phrasing

> [!WARNING]
> Breaking: marketplace `kaye-engine` gone; `enabledPlugins` key `kaye-library@kaye-engine` goes stale, re-run `kaye-library a v`, delete `~/.claude/kaye-engine/` & old keys. `chat-coder` gone: `coder` now carries `chat-kaye`; Claude & Codex setup names `chat-kaye` & `coder`

> [!WARNING]
> Breaking: exported skill `chat` is `chat-kaye`; re-run setup, update `chat` references in Continue rules & Codex

### Removed

- `register_kaye_library_dynamic_substitutions`, an empty setup step: the library now has 5 setup steps, not 6; `registrations/_dynamic_substitution.py` stays as a helper for consumers

> [!WARNING]
> Breaking: a consumer package calling `kaye_library.register_kaye_library_dynamic_substitutions()` raises `AttributeError`; drop the call, & renumber any step comments

### Fixed

- Claude usage docs: build-it-yourself routes run `kaye-library claude ...`, not bare `kaye-engine`, which exports nothing; zip named `kaye-library-claude-VERSION.zip`
- `registrations/personality/` gets its `__init__.py`, so setuptools packages it like every other group, not as deprecated data
- `AGENTS.local.md` & `CONTEXT.local.md` git-ignored at any depth













## 2026-11-16: Patch Release [1.4.1]

### Added

- Skill catalog docs: all 141 skills by group, starred picks, in [English](docs/skill-catalog-doc.md) & [Simplified Chinese](docs/skill-catalog-doc.zh-CN.md); both READMEs link them
- `rework-plan-for-suite`: own exportable skill; `execute-plan-for-suite` invokes it on a halt

### Changed

- README pitch: full library, lean tokens, repeatable work, parallel agents, privacy
- Simplified Chinese README & usage docs rewritten in native idiom
- `plan-for-suite-execution` renamed `execute-plan-for-suite`
- Plan for Suite rework promoted to own section, `Plan for Suite: Rework`

> [!WARNING]
> Skill `plan-for-suite-execution` renamed `execute-plan-for-suite`; update every reference to the old name before upgrading













## 2026-11-15: Minor Release [1.4.0]

### Added

- stable releases also push the marketplace to `kami-lel/kaye-library-marketplace`, added by URL in Claude and Codex; its README.md stays
- `kaye-library codex` (alias `o`): Codex plugin, marketplace, skills, `~/.codex/AGENTS.md` prompt
- `scripts/sync-marketplace-paths.sh SRC DEST`: marketplace sync used by the release workflow, runnable locally
- `docs/codex-usage-doc.md`: Codex app install by marketplace URL, with an unmaintained-support warning
- Simplified Chinese `docs/claude-usage-doc.zh-CN.md` and `docs/codex-usage-doc.zh-CN.md`, linked from `README.zh-CN.md`
- every release ships 3 assets: Claude Desktop plugin zip, Windows and Linux VS Code installers
- standalone setup registers repo name, version, and default consumer used to name release assets
- Plan for Suite pause and resume: Plan file doubles as saved state, each Movement with a `Status` keyword
- push notification usage at every Turn Stop, at Cascade All Movements hand-off to the user, and at Plan for Suite completion

### Changed

- release workflow attaches all of `dist/`; plugin zip renamed from `kaye-library-claude-VERSION.zip` to `kaye-library-VERSION-claude-desktop-plugin.zip`
- Claude setup moves from README to `docs/claude-usage-doc.md`, organized by client with screenshots; README links the Claude and Codex usage docs
- Plan for Suite Plan file named `*-suite-plan.md`, saved at workspace root, else repository root, else a temporary location, never committed unless asked
- Plan for Suite execution no longer holds the Plan file read-only
- Cascade All Movements stops once the user is the Party in charge
- requires `kaye-engine` v12.0.0

> [!WARNING]
> Release plugin zip renamed; update any script or link pointing at `kaye-library-claude-VERSION.zip`













## 2026-11-13: Patch Release [1.3.1]

### Added

- Simplified Chinese readme, `README.zh-CN.md`, reached by language switcher

### Changed

- README: kaye-engine named as companion repo up top, skill examples 5 → 14, each pitched by problem it fixes













## 2026-11-13: Minor Release [1.3.0]

### Added

- `Chat Agent`: persona-free conversation rules (language, discourse terms, decorative emojis, `🙋` question prefix, letter-labeled options), moved in from `kaye-vault`; every consumer receives it, and it is the body of the standalone `chat`
- `agent-chat-directive-abbr` glossary: `c` continue, `v` verify; `agent-chat-decorative`, `agent-chat-discourse-unit`, `natural-language-codes` moved in from `kaye-vault`, the last also exported as `glossary-natural-language-codes`
- `commit-sense-branch-merging`: exportable skill for merging a branch with a typed summary
- `land-feature`, `release-version`, `submit-pr`: working workflows; landing and release ready the branch, merge, then ask approval before pushing or deleting the merged branch
- `proj-version-title`: release title as bump word, release type, version
- `tend-linked-wt`, `plant-linked-wt`, `uproot-linked-wt`: a linked worktree per task, placed as `REPO-WT-FEATURE` in the repository's `WS-` folder and removed once merged
- `u3d-assets-management`: optional asset domain level (`Scripts/Mobs/Spider/`) with common domains and audio-only `BGMs/`, `SFXs/`
- exportable glossaries such as `coder-abbr` carry `description` and `when_to_use` in their skill frontmatter
- `docs/blueprint-doc.md`: blueprint dependency and invocation graphs

### Changed

- `kaye-engine` pin is `v11.1.0`
- `commit-sense`: message body rare, only for a large pattern the summary and ledger miss
- `land-feature`, `release-version`: approval lists end with `ⓐ all of above`; `release-version` also offers fast-forwarding `dev`
- `element-alphabetical-sequence-numbering`: answering `a` selects every item before it
- `u3d-assets-management`: rewritten around asset type, domain, and module; `Audio/BGM/`, `Audio/SFX/` → `Audio/BGMs/`, `Audio/SFXs/`
- `u3d-naming`: dev prefix `dev` → `DEV`, now also covering dev-only assets
- Perforce corpus moved to its own module; `working-with-p4v` unchanged
- README rewritten as a pitch with a Contributing path into the `kaye-engine` docs

> [!WARNING]
> `kaye-engine` `v11.1.0` is required; update the engine pin before updating the library. Chat and `Repositories` corpus roots are gone (see Removed): a consumer that selects those nodes by path, or registers `natural-language-codes` or the `agent-chat-*` glossaries itself, must repoint or drop them first, since a second registration raises `ValueError`

### Removed

- `Standalone Chat` corpus: replaced by `Chat Agent`
- `Repositories` corpus root: merged into the `Git` root; `repo-*` skill names unchanged
- most of `docs/`: moved into `CONTEXT.md` and the `kaye-engine` Consumer documentation

### Fixed

- the `description` and `when_to_use` the library passes to `register_abbr_glossary` were unsupported by engine `v11.0.1`; fixed by the new pin













## 2026-11-09: Patch Release [1.2.1]

### Added

- keybinding glossaries for controller, mouse & mouse movement (`amanuensis-config-keybinding-controller`, `-mouse`, `-keyboards`): buttons, bumpers & triggers, sticks, d-pad, clicks, wheel
- Keybinding Writer: stick press/push, stick axis (vertical ⇧Ⓛ⇩, horizontal ⇦Ⓛ⇨) & wheel direction modifiers, L/R prefix for modifier keys

##### Unity Engine

- standalone `u3d-*` skills, 1 per section: naming, type suffixes, coding, inspector fields, prefabs, owner-driven activation, game tuning
- naming: new role suffixes, asset naming rules
- coding rules: inspector fields, `ScriptableObject` shape, units, input via `InputAction`s
- game tuning: tunable values in data, curves for dependent values
- assets management: `Meshes/` & `Plugins/` folders

### Changed

- git-abbr: `icc` → `ig`, `cci` → `gi`, `cc` → `g`; "then continue" dropped
- "unknown" shorthand `??` → `⁇`, new alt `❓`
- keyboard-key glossary renamed `amanuensis-keybinding-writer-shorthand` → `amanuensis-config-keybinding-keyboards`
- arrow-key symbols ↑ → ← ↓ → black arrowheads ⮝ ⮞ ⮜ ⮟, no clash w/ increase/become/decrease shorthand

##### Unity Engine

- split out of Coder into own module; skills & glossaries `coder-u3d*` → `u3d*`
- corpus reorganized around naming, coding & game tuning
- assets management: type folders pluralized (`Inputs/`, `VFXs/`)

> [!WARNING]
> skills `coder-u3d`, `coder-u3d-mb`, `coder-u3d-so`, `coder-u3d-assets-management` and glossaries `coder-u3d-abbr`, `coder-u3d-identifier` are renamed; update every reference to the `u3d*` names before upgrading













## 2026-11-06: Minor Release [1.2.0]

### Added

- GitHub Release workflow: a `v*` tag builds the plugin zip and attaches it to a release, a pre-release for `-alpha` and `-beta` tags
- Hermes tool usage nodes beside the Claude ones, so a `hermes` render carries Hermes tool instructions
- `working-with-git` and `working-with-p4v` skills: Git working terms and approval rules, Perforce terms paired with Git equivalents

### Changed

- `kaye-engine` dependency is a git reference at tag `v11.0.0`, as it is not on PyPI
- Claude tool sidecars take the single `Claude:` prefix; Chat and Cowork twins of the Gmail, TickTick, and Google Calendar usage nodes merge
- `commit-sense`: line counts from `git diff --cached --numstat` settle sigil Lean and Size
- `plan-for-suite`: Movement Heading is an `h3` marking a non-own party in `{}`

> [!WARNING]
> requires `kaye-engine` v11.0.0; packages building on the library must upgrade their engine pin before updating













## 2026-10-30: Patch Release [1.1.1]

### Changed

- `agent-unreachable-task-workaround`: the several-items example links the release page













## 2026-10-30: Minor Release [1.1.0]

### Added

- Secretary skills: email drafting and sweeping, daily and weekly event radar, calendar and GTD push and pull, daily recaps, job hunt, morning and weekly check-ins, with their report-field blueprints and glossaries; personal placeholders render literally until a consumer registers them
- Amanuensis writers: Chicago citation, bibliographer, bibliography assembly, redactor, dispositor, scholiast, config, keybinding, minutes clerk, with their glossaries
- Meta Prompt writers: LLM prompt and skill `description` / `when_to_use` writers
- `agent-unreachable-task-workaround` blueprint: one 🚧 line per blockage, closing 🙋 line asking for what clears it
- `plan-for-suite`: a Party per Movement and a Movement Heading format; `plan-for-suite-execution` guides the user through a user Movement
- `coder-u3d`: owner-driven activation pattern
- `p4v:Perforce` joins the programming language codes glossary

### Changed

- `commit-sense` and `coder`: one registration each, no `-core` blueprint; a package takes either over by building on the library blueprint object
- `coder-u3d` abbreviations extended for effects, hierarchy, and editor terms
- `plan-for-suite`: Bar 1 and Bar 2 headings rise from h4 to h3

> [!WARNING]
> `commit-sense-core` and `coder-core` blueprints are gone; packages building on them must take the library `commit-sense` / `coder` blueprint object instead

### Fixed

- `commit-sense`: file ledger names the file with its extension, not the directory path













## 2026-10-19: Release [1.0.0]

### Added

- library package on kaye-engine: `kaye-library` command, standalone setup, no persona anywhere
- Style: Markdown format, heading separation, letter cases, briefness, good writing
- Elements: date-time formats, units, triage tags, ASCII only, phonetic alphabet, sequence numbering
- Git: `commit-sense` w/ per-file ledger & optional co-author trailer, `resolve-merge-conflict`, `prune-merged-branches`, `submit-pr` stub
- Repositories & Projects: README, CHANGELOG, AGENTS, CONTEXT, docs writers, `ready-land-feature`, `ready-release-version`, `land-feature` & `release-version` stubs
- Agentic: Movement & Suite, `halt-each-movement`, `cascade-all-movements`, Turn Progress Dispatch
- Coder: `# Coder` rules, `coder-core`, persona-free `coder` skill over it, plan, sync-test & `review-gaps` workflows, 12 language profiles
- `rapid` blueprint, `(today)` node, 10+ glossaries w/ own `abbrs.json`
- console command on engine main parser: shared `--help` text, own usage line & `--version`; `KAYE_LIBRARY_DISPLAY_NAME` names consumer record & comment line
- `claude plugin`, `claude marketplace`, `skill`, `blueprint` & other engine subcommands work standalone; chat-bound ones exit 1 w/ clear message
- tests: skill export as folders & zips, standalone setup, third-consumer registration, privacy scan, skill invocations resolve, doc links resolve
- docs: README, AGENTS, CONTEXT, blueprint, glossary, corpus registration & boundary documents

[unreleased]: https://github.com/kami-lel/kaye-library/compare/v2.0.0...dev
[2.0.0]: https://github.com/kami-lel/kaye-library/compare/v1.6.4...v2.0.0
[1.6.4]: https://github.com/kami-lel/kaye-library/compare/v1.6.3...v1.6.4
[1.6.3]: https://github.com/kami-lel/kaye-library/compare/v1.6.2...v1.6.3
[1.6.2]: https://github.com/kami-lel/kaye-library/compare/v1.6.1...v1.6.2
[1.6.1]: https://github.com/kami-lel/kaye-library/compare/v1.6.0...v1.6.1
[1.6.0]: https://github.com/kami-lel/kaye-library/compare/v1.5.1...v1.6.0
[1.5.1]: https://github.com/kami-lel/kaye-library/compare/v1.5.0...v1.5.1
[1.5.0]: https://github.com/kami-lel/kaye-library/compare/v1.4.1...v1.5.0
[1.4.1]: https://github.com/kami-lel/kaye-library/compare/v1.4.0...v1.4.1
[1.4.0]: https://github.com/kami-lel/kaye-library/compare/v1.3.1...v1.4.0
[1.3.1]: https://github.com/kami-lel/kaye-library/compare/v1.3.0...v1.3.1
[1.3.0]: https://github.com/kami-lel/kaye-library/compare/v1.2.1...v1.3.0
[1.2.1]: https://github.com/kami-lel/kaye-library/compare/v1.2.0...v1.2.1
[1.2.0]: https://github.com/kami-lel/kaye-library/compare/v1.1.1...v1.2.0
[1.1.1]: https://github.com/kami-lel/kaye-library/compare/v1.1.0...v1.1.1
[1.1.0]: https://github.com/kami-lel/kaye-library/compare/v1.0.0...v1.1.0
[1.0.0]: https://github.com/kami-lel/kaye-library/releases/tag/v1.0.0
