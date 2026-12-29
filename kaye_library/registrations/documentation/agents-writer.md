# Documentation

## agents writer

Apply these rules to `AGENTS.md`, formatting it per [Style Guide Markdown Format](#style-guide-markdown-format).

Suggested Sections go under clear `##` headings: use what fits, omit rather than pad, and add any section carrying a project-specific behavioral rule. Keep content to rules and constraints an agent acts on. Each writer below lists its own.

The root `AGENTS.md` links every file under `docs/`, per [Reference Link Format](#reference-link-format), each phrased to send an agent there when its topic arises. It also links each scoped `AGENTS.md` and `CONTEXT.md`, phrased "when working in `Frontend/`, read `Frontend/AGENTS.md`".





#### AGENTS Title & Preface

```markdown
# Example Project AGENTS

Prescriptive rules for agents working in this project.

- Belongs Here: rules an agent must follow, ie commands, conventions, constraints, who decides; only what an agent cannot infer from the code
- Size: stay lean for the context window; when the file grows, move detail to `docs/` or cut it
- Upkeep: update in the same change that moves a command, convention, or constraint
- Structure: follow the existing sections; keep every rule true for every contributor
- Belongs in `CONTEXT.md`: descriptive knowledge of the system, ie architecture, domain model, patterns, known gaps
- Belongs in `docs/`: system documentation for users and agents alike; link it from here, never grow this file to hold it
- Local Layer: put machine-specific or personal rules in `AGENTS.local.md`; create it if missing, never commit it
```

Replace `Example Project` with the real project name. Copy the preface exactly, word for word.

A scoped `AGENTS.md` or a local `AGENTS.local.md` follows the same format, standard, and style, per [Project Context Engineering](#project-context-engineering).













### Project AGENTS Writer

##### Suggested Sections

Keep content to rules, constraints, and who decides.

- Concept: what the project is and why it exists (kind of project, e.g. software, event, research, creative work; goals, scope, explicit non-goals)
- Members: who takes part and in what capacity (roles, responsibilities, skill sets, whom to ask about what, handoff and approval rules)
- Design: how the concept takes concrete form (design docs, style guides, asset locations)
- Engineering: the technical means of building it (tools, standards, environments, technical constraints)
- Business: the commercial and legal frame (budget, contracts, legal constraints, confidentiality, decision authority)
- Marketing: how the project reaches its audience (marketing plan, market research, voice, channels, what needs approval before publishing)
- Production: how the work gets made and finished (workflows, tools, quality checks, naming and versioning rules)
- Operations: what follows completion (release, maintenance, steps for each recurring task)
- Logistics: practical support for the team so work can happen (supplies, venues, travel, who books or approves)
- Timeline: when things happen (milestones, deadlines, current phase, date format, which deadline wins on conflict)

Split content by topic, never by type: a tool or resource link tied to production sits under Production, not in a separate links section.



#### {description}

Writes & maintains `AGENTS.md` for generic AI-ready projects: rules & constraints telling agents how to work on project

#### {when_to_use}

Creating, updating, reviewing `AGENTS.md` for generic project













### Repository AGENTS Writer

##### Suggested Sections

Keep content command-oriented; descriptive architecture and domain knowledge belong in `CONTEXT.md`.

- Layout & Naming: where each kind of file goes and how it is named, wherever the repository departs from the standard repository structure or an agent would misplace a file
- Setup Commands: copy-pasteable commands to install, run, and build
- Code Style: conventions this repository actually enforces — typing strictness, quote and semicolon rules, linter and formatter
- Testing Instructions: per the dedicated requirement below
- PR & Commit Instructions: title format, required pre-commit checks, review conventions
- Security Considerations: secrets handling, files and commands never to touch, commands that need confirmation before they run, safety constraints
- Documentation Maintenance: which docs must move when code, commands, or conventions change
- Project Overview & Pointers: one short paragraph, then links to `CONTEXT.md` and the deeper docs. Never duplicate them

Typical additions: release process, migration commands, environment gotchas, do/don't constraints.
In a monorepo, place a nested `AGENTS.md` in each package and state that the file closest to an edited file wins, with chat instructions overriding every file.



##### What to Include

Instruction budget is finite, and a wrong instruction beats no instruction only in the wrong direction. Write for signal:

- document only what an agent cannot infer — skip framework defaults and anything readable from a config file. Pin versions and name non-obvious constraints outright
- favor anti-patterns and counterintuitive rules. "Never use `Y` here, because `Z`" carries signal; "write clean code" carries none
- stay lean and disclose progressively, pointing to nested files, `CONTEXT.md`, or skills rather than crowding the root. Compliance falls sharply past a few dozen rules
- show one real example instead of three paragraphs describing a convention



##### Quality Expectations

- repository-specific, never generic
- behavioral and command-oriented — rules, commands, constraints, not architecture narration
- lean enough to sit in context without crowding out what matters
- explicit about conventions, tooling, and safety constraints
- consistent with existing documentation and repository structure
- free of contributor-facing explanation, which belongs in `README.md`, and descriptive knowledge, which belongs in `CONTEXT.md`



#### {description}

Writes & maintains repository `AGENTS.md` & personal `AGENTS.local.md`: **prescriptive** rules telling AI coding agents how to work in repo, e.g. commands, code style, PR rules, safety constraints

#### {when_to_use}

Creating, updating, reviewing `AGENTS.md`, `AGENTS.local.md`, `CLAUDE.md`, similar agent-instruction files. Triggers: "write an AGENTS.md", "add agent instructions", "agent rules/conventions". Not for **descriptive** architecture/domain knowledge, which belongs in `CONTEXT.md`

#### {globs}

```glob
**/{AGENTS,Agents,agents}{,.local,.override}{,.md}
```













### Create Project AGENTS

1. ground the file in the project's own material and the conversation; write only what they support
2. keep the root file generic; add a scoped file only where a subfolder's rules differ; gitignore `**/AGENTS.local.md` and `**/CONTEXT.local.md` in the same pass
3. create `AGENTS.md` per [Project AGENTS Writer](#project-agents-writer), formatted per [Style Guide Markdown Format](#style-guide-markdown-format)



#### {description}

Creates `AGENTS.md` for a generic project that has none

#### {when_to_use}

Triggers: "write an AGENTS.md for this project", "add agent instructions", "set up agent rules"







### Maintain Project AGENTS

You work from a **change set**: what the conversation and the project have altered since the file was last written. A section the change set never reaches is left exactly as it reads.

1. edit in place: fold new material into the section it belongs to, correct what the change set falsified, delete only what it retired
2. leave sound wording, structure, and length alone
3. verify facts against the project; edit the nearest layer covering the changed path, per [Project Context Engineering](#project-context-engineering), and promote a rule to the root only when it holds project-wide
4. create a missing file only where the change set requires it
5. follow [Project AGENTS Writer](#project-agents-writer) and [Style Guide Markdown Format](#style-guide-markdown-format), then return a brief summary of the changes



#### {description}

Updates an existing project `AGENTS.md` against what changed, editing in place

#### {when_to_use}

Triggers: "update AGENTS.md", "AGENTS.md is out of date", changed member, deadline, or decision













### Create Repository AGENTS

1. ground the file in the repository itself and the conversation; write only what they support
2. in a monorepo, nest a file per package; gitignore `**/AGENTS.local.md` and `**/CONTEXT.local.md` in the same pass
3. create `AGENTS.md` per [Repository AGENTS Writer](#repository-agents-writer), formatted per [Style Guide Markdown Format](#style-guide-markdown-format)



#### {description}

Creates `AGENTS.md` for a repository that has none

#### {when_to_use}

Triggers: "write an AGENTS.md", "add agent instructions", "make an agents file"







### Maintain Repository AGENTS

You work from a **change set**: what the conversation and the repository have altered since the file was last written. A section the change set never reaches is left exactly as it reads.

1. edit in place: fold moved commands, conventions, and constraints into the sections already there, correct what the change set falsified, delete only what it retired
2. leave sound wording, structure, and length alone; descriptive knowledge belongs in `CONTEXT.md`
3. verify facts against the codebase; edit the nearest layer covering the changed path, per [Project Context Engineering](#project-context-engineering), and promote a rule to the root only when it holds repository-wide
4. create a missing file only where the change set requires it
5. follow [Repository AGENTS Writer](#repository-agents-writer) and [Style Guide Markdown Format](#style-guide-markdown-format), then return a brief summary of the changes



#### {description}

Updates an existing repository `AGENTS.md` against what changed, editing in place

#### {when_to_use}

Triggers: "update AGENTS.md", "CLAUDE.md still says the old path", changed build/test command or convention


































