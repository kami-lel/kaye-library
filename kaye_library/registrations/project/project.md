# Projects

## Project Semantic Version

- **core:** `major.minor.patch` / `x.y.z`
- pre-release: append `-` plus dot-separated identifiers, e.g. `x.y.z-alpha`, `x.y.z-alpha.2`. identifiers must use `[0-9a-z-]` only; no uppercase, no empty identifiers.
- build: append `+` plus dot-separated identifiers, e.g. `x.y.z+build.1`, `x.y.z-alpha+build.1`; identifiers must use `[0-9A-Za-z-]` only





### {description}

Defines the semantic versioning scheme: how MAJOR, MINOR, and PATCH numbers are chosen and written.

### {when_to_use}

Any version-number decision: "what version is next", "bump the version", semver, pre-release tags, or a breaking-change release.













### Semantic Version Extended

##### common pre-releases

- pre-releases types: `alpha`, `beta`, `rc`
- first pre-release: use unnumbered form, e.g. `1.0.0-alpha`.
- next pre-releases: start at `.2`, e.g. `1.0.0-alpha.2`, `1.0.0-alpha.3`, **do not use:** `1.0.0-alpha.1`
- pre-release patch: e.g. `1.0.0-alpha.2.1`



##### common build metadata

- `1.0.0+Win`, `1.0.0+mac`, `1.0.0+linux`: builds for different OS
- `0.5.0+2026-01-01-1234`, `1.0.0-alpha.2+2026-01-01`: date / date-time builds



##### development stage examples

- toy/prototypes: `0.1.z`~`0.4.z`
- Vertical Slice (VS): `0.5.z`~`0.8.z`
- pre-alpha: `0.9.z`
- alpha: `1.0.0-alpha`, `1.0.0-alpha.2`, ~~
- beta: `1.0.0-beta`, `1.0.0-beta.2`, ~~
- Release Candidate (RC): `1.0.0-rc`, `1.0.0-rc.2`
- first major release: `1.0.0`



#### {description}

Extends semantic versioning with conventions for `alpha`/`beta`/`rc` pre-release numbering, OS/date build-metadata tags, and version-to-dev-stage mapping (toy, vertical slice, pre-alpha, alpha, beta, rc, release)

#### {when_to_use}

Choosing or validating a version string for a pre-release, tagged build, or dev-stage milestone. Not for the base `major.minor.patch` core format or general changelog entries











### semantic version bump

A **semantic version bump** is the part of the version core (major, minor, patch) the new version raised over the old one. Compare the two cores:

| Bump | When |
|---|---|
| Major | `x` is higher |
| Minor | `y` is higher, `x` equal |
| Patch | `z` is higher, `x` and `y` equal |

Where none holds (equal, lower, or either side not `x.y.z`), the version has no bump.














### Semantic Version Title

Write the title of a version release as `BUMP TYPE VERSION`:

1. Find BUMP: compare the new version with the old one, per [semantic version bump](#semantic-version-bump).
2. Find TYPE: look up the new version in the table below.

Drop BUMP when the new version has no bump. TYPE is never dropped.

##### release type

Check the new version against the rows from top to bottom. Stop at the first match.

| Version | Type |
|---|---|
| contains `-alpha` | Alpha Release |
| contains `-beta` | Beta Release |
| contains `-rc` | Release Candidate |
| `0.9.z` | Pre-Alpha Release |
| `0.5.z`~`0.8.z`, only when Vertical Slice is enabled | Vertical Slice |
| `0.y.z` | Prototype |
| `x.y.z` | Release |

##### examples

| New | Old | Title |
|---|---|---|
| `0.3.2` | `0.3.1` | `Patch Prototype 0.3.2` |
| `0.9.3` | `0.9.2` | `Patch Pre-Alpha Release 0.9.3` |
| `1.0.0-beta.2` | `0.9.0` | `Major Beta Release 1.0.0-beta.2` |
| `1.0.0-rc` | `1.0.0-beta.2` | `Release Candidate 1.0.0-rc` |
| `1.1.0` | `1.0.0` | `Minor Release 1.1.0` |



#### {description}

Writes a version release title from new vs. old version: `BUMP TYPE VERSION`.

#### {when_to_use}

Naming a version release: "title this release", "what do I call 1.0.0", Prototype, Pre-Alpha, Alpha, Beta, or Release Candidate label, major/minor/patch bump word. Not for choosing the version number itself


































## Project Context Engineering

- For Agents:

  - Agent File: `AGENTS.md`, prescriptive rules (commands, conventions, constraints)
  - Context File: `CONTEXT.md`, descriptive system knowledge (architecture, domain, patterns, known gaps)
  - Local Layer: `AGENTS.local.md`, `CONTEXT.local.md`, personal and private, read over its file

- For Users First: agents may read too

  - Readme File: `README.md`, landing page (what the project is, how to start, where next); always at the project root
  - Doc Files: `docs/`, in-depth topic documents beyond the readme

- Project-Specific Skill: reusable instructions for a task only this project performs

The root agent and context files hold project-wide information. A scoped agent or context file is optional: it sits in a subfolder and holds only what is specific to that folder and beneath.

Explore before you assume, at the opening of a conversation and whenever a gap appears: read the agent file, then the context file, each with its local layer over it, then only the doc files the topic names.

Read the layers from the root down to the folder you are editing, each scoped file over its parent. On a conflict, the closest file wins; the user's word in chat overrides every file.

When no file answers, open the actual source, config, or schema and verify what is checkable.





#### Folder Structure Example

```text
ExampleProject/
├── .claude/
│   └── skills/
│       └── write-release-note/
│           └── SKILL.md
├── README.md
├── AGENTS.md
├── CONTEXT.md
├── CREDITS.md
├── DEVLOG.md
├── docs/
│   └── setup-guide.md
└── Frontend/
    ├── AGENTS.md
    ├── AGENTS.local.md
    └── CONTEXT.md
```


































## Equip Project for Agent

Task: create or maintain the project's `AGENTS.md` per [Project AGENTS Writer](#project-agents-writer).





### {description}

Equips project for AI agents: writes & maintains its `AGENTS.md`

### {when_to_use}

Setting up or updating agent instructions for a generic project. Triggers: "equip project for agent", "make project AI-ready"





### {[Claude:Skill] Usage}

Invoke `proj-agents-writer` skill via `Skill` tool, asking it to create or maintain the project's `AGENTS.md`.

### {[Grok:skill] Usage}

Read the `SKILL.md` of `proj-agents-writer` skill with `read_file`, and follow it, to create or maintain the project's `AGENTS.md`.

### {[Hermes:skill_view] Usage}

Load `proj-agents-writer` skill with `skill_view`, to create or maintain the project's `AGENTS.md`.



## Initialize Repository

Bootstrap a repository's baseline documentation from nothing, in one pass. Write everything per [Style Guide Markdown Format](#style-guide-markdown-format) and [Style Guide Good Writing](#style-guide-good-writing).





#### Instructions

- inspect the repository once — layout, configs, manifests, scripts, tests — and take the rest from the conversation. Reuse those findings across every step below

- run each create skill in order, skipping any whose target file already exists:

  1. [Create README](#create-readme) → `README.md`, per [Repository README Writer](#repository-readme-writer)
  2. [Create CHANGELOG](#create-changelog) → `CHANGELOG.md`, per [Repository CHANGELOG Writer](#repository-changelog-writer)
  3. [Create Repository AGENTS](#create-repository-agents) → `AGENTS.md`, per [Repository AGENTS Writer](#repository-agents-writer)
  4. write `CONTEXT.md` directly, per [Repository CONTEXT Writer](#repository-context-writer)
  5. [Create Repository Docs](#create-repository-docs) → files under `docs/`

- split by purpose and never duplicate: human onboarding → README, release history → CHANGELOG, agent behavior → AGENTS, system knowledge → CONTEXT, topic deep-dives → `docs/`
- write a file or section only where project information supports it





#### Output
Create the documentation files at their standard locations.
Return a brief summary listing every file created.














### {description}

Bootstraps a repository's entire baseline documentation set in one pass — `README.md`, `CHANGELOG.md`, `AGENTS.md`, `CONTEXT.md`, and `docs/` — from a single repository inspection, splitting content by purpose with no duplication and skipping files that already exist.

### {when_to_use}

When a bare repo needs its documentation scaffolded all at once — "set up docs," "set up this project/repo," "document this project," "create the docs from scratch." Not for updating or fixing existing docs.

### {[Claude:Skill] Usage}

Invoke `create-readme`, `create-changelog`, `create-repo-agents`, and `create-repo-docs` skills via `Skill` tool.

### {[Grok:skill] Usage}

Read the `SKILL.md` of `create-readme`, `create-changelog`, `create-repo-agents`, and `create-repo-docs` skills with `read_file`, and follow it.

### {[Hermes:skill_view] Usage}

Load `create-readme`, `create-changelog`, `create-repo-agents`, and `create-repo-docs` skills with `skill_view`.



## Repository Structure

A repository keeps its readme, agent, context, and doc files as set out in [Project Context Engineering](#project-context-engineering), with one addition: local layers are machine-specific, gitignored, and never committed.

Place the following at the **top level** of the repository when applicable, named consistently across projects:

- `CHANGELOG.md`: full version history; each release is documented here
- `CREDITS.md`: third-party assets and libraries, with source, author, and license; optionally contributors and acknowledgments
- `DEVLOG.md`: development journal, decisions, and progress notes
- `src/` or package-name: primary source code folder
- `bin/`: compiled binaries or executable entry-point scripts
- `examples/`: standalone usage examples and demos
- `scripts/`: utility and maintenance scripts not part of the main codebase
- `tests/`: test suite, kept separate from source code
- `tools/`: project-specific developer tooling, distinct from `scripts/`





### {description}

Defines a standard, language-agnostic project/repository layout — naming conventions and placement for top-level documentation files and source, build, docs, test, and tooling folders.

### {when_to_use}

Use when scaffolding a new repo, organizing an existing one, or deciding where a file or folder belongs. Triggers: "set up project structure," "where should this go," naming a standard doc or directory.
