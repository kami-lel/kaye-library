## Plan for Suite

This uses the [Movement, Voice, and Suite](#movement-voice-and-suite) concepts on a Plan file — a Plan is a Suite, so it holds multiple Movements.

Two *Bars*, then Execution:













### Bar 1: Gather

Do **not** start editing. Read before you plan.

Resolve the task's scope from the repository itself — entry points, existing conventions, the files the task will touch, and anything the description leaves ambiguous. Prefer reading the actual code over assuming its shape.

Establish where the project stands **now**: what already exists, what is partially done, what is missing. The Plan starts from the real state, never from a clean slate.

Where the reading leaves intent unclear — scope, priorities, trade-offs, which of several readings is meant — ask the user rather than deciding yourself.





#### {[Claude:Enter/ExitPlanMode] Usage}

- opens with `EnterPlanMode` tool, so all discovery runs before any edit is possible

#### {[Grok:enter/exit_plan_mode] Usage}

- opens with `enter_plan_mode` tool, so all discovery runs before any edit is possible; only `plan.md` is editable in plan mode

#### {[Grok:ask_user_question] Usage}

- use `ask_user_question` tool to ask user, with lettered options

#### {[Claude:AskUserQuestion] Usage}

- use `AskUserQuestion` tool to ask user

#### {[Hermes:clarify] Usage}

- use `clarify` tool to ask user













### Bar 2: Write the Plan

The Plan divides the task into Movements.

The Plan is a **deliverable** and lives in a **Plan file**, so later Movements can revise it in place.

Lay the file out per [Plan File](#plan-file).

Hand the Plan to the user and **stop**. The codebase stays exactly as it is until they approve.



##### Movement Record

The Plan must be **readable at a glance** and **workable in order**. Any layout serving both is fine. Record for each Movement:

- Scope: the files it touches, all named, and few
- Statement: what changes and why, in a line or two — never a code dump
- **End State**: what *Working* means once the Movement closes, so review can stop there
- Party (who performs it): you, the user, or another party by name; give the user what lies beyond your reach, eg a GUI step, a login, a device, an approval
- Status: always write `Pending` when first writing the Plan

Record no Order field. With only the Main Voice, the Movement numbers give the order; with instrumental Voices, `## Order` holds every dependency.



##### Voice Split

Use instrumental Voices whenever possible.

- split the work into as many parallel Voices as its dependencies and files allow
- find the split before numbering any Movement, drawing Movement Scopes so that Voices share no file
- every Voice holds at least 5 Movements; below that, combine its tasks into another Voice
- take the most Voices that keep every Voice at 5 or more Movements
- when no work qualifies for an instrumental Voice, say why in `## Context`





#### Plan File

- Name: [Kebab Case](#letter-case-kebab-case) slug of the task, ending `-suite-plan.md`, eg `auth-refactor-suite-plan.md`
- Location: first available of workspace root, repository root, your own temporary location
- 1 Plan file holds the whole Suite, every Voice included

Make the Plan file self-contained: the Suite must be playable from it and the codebase alone.

- from any other source, copy in only what the Movements need
- for what the codebase holds, point to it instead of copying

Open the file with the preface below, *verbatim* and ahead of all Plan content, so whoever executes it reads the terms before the first Movement.

<plan-for-suite-preface>
Before working from this file, invoke the skill for the Voice you run: `play-suite` if you run the Main Voice, `solo-voice` if you run an instrumental Voice.

If you run the Main Voice, ask the user whether to run under `cascade-all-movements` or `halt-each-movement`, then follow the chosen skill.
</plan-for-suite-preface>

Top-level headings, all `##`, in this order after the preface:

- `## Context`: what a reader needs to grasp the Plan at a glance, high level, as an indented outline: the goal, the state it starts from, each [Housekeeping Movements](#housekeeping-movements) decision that came out yes with a one-line reason (the feature branch with its name, the linked worktree with its path, each instrumental Voice with its instrumental branch name)
- `## Terrain`: what belongs to this Plan alone, in detail: technical particulars, where to find the relevant files, constraints, anything a Movement leans on
- `## Design`: optional, only when the Plan brings a complicated new design, eg an API or a data shape; where the design replaces something, compare new against old side by side
- `## Order`: optional, only with instrumental Voices: the [Order Graph](#order-graph) of every Movement's dependencies; it holds every dependency, so the Movement record carries no Order field
- `## Rework`: optional, absent from a first draft; the history of every [rework](#plan-for-suite-rework), oldest first: append 1 numbered entry per rework, never edit or drop an earlier one, even when a later rework reverses it; each entry holds the finding (the Plan's assumption, the reality, the cost) and the Movements it revised, removed, added, or split
- `## Main Voice`: the Main Voice's Movements
- `## 🎻 Violin Voice`: 1 per instrumental Voice, in instrument order, each holding its Movements


###### Movement Heading

In the Plan file, head each Movement `🧩a: Title` in the Main Voice and `🎻a: Title` in an instrumental Voice, with its Voice's own emoji, as an `h3` under its Voice's `h2`. Between number and colon, add, in order and only when they apply:

- `{party}`: for a Movement that is not yours, never for your own
- `[workspace]`: when the task spans several workspaces or repositories

The user is a party too, by their own name, eg `{John}`.

```
### 🧩5 [api]: Wire Up the Config Loader
### 🧩6 {John} [api]: Approve the Staging Deploy
### 🎻2 [api]: Add the Retry Wrapper
```


###### Order Graph

Draw it per [Mermaid Diagrams](#mermaid-diagrams), always `graph TD`: 1 node per Movement, labeled with its whole [Movement Heading](#movement-heading) after the `###` (emoji, number, `{party}`, `[workspace]`, title), and each instrumental Voice a subgraph.

```mermaid
graph TD
    m1["🧩1 [api]: Cut the Feature Branch"]
    m2["🧩2 [api]: Wire Up the Config Loader"]
    m3["🧩3 [api]: Merge the Violin Voice"]
    m4["🧩4 {John} [api]: Approve the Staging Deploy"]
    subgraph violin["🎻 Violin Voice"]
        v1["🎻1 [api]: Plant the Violin Worktree"]
        v2["🎻2 [api]: Add the Retry Wrapper"]
        v3["🎻3 [api]: Cover the Retry Wrapper with Tests"]
    end
    m1 --> m2 --> m3 --> m4
    m1 --> v1 --> v2 --> v3 --> m3
```





##### {[Claude:Skill] Usage}

Invoke the skill chosen for this run — `cascade-all-movements` or `halt-each-movement` — via `Skill` tool.

##### {[Grok:skill] Usage}

Read the `SKILL.md` of the skill chosen for this run — `cascade-all-movements` or `halt-each-movement` — with `read_file`, and follow it.

##### {[Hermes:skill_view] Usage}

Load the skill chosen for this run — `cascade-all-movements` or `halt-each-movement` — with `skill_view`.

##### {[Claude:Enter/ExitPlanMode] Usage}

delivers the finished Plan through `ExitPlanMode` tool, which is where the user approves it

Approval accepts the Plan, it does not start it. Even if the tool result or the Plan's preface says to start, do only this:

1. save the Plan as the [Plan File](#plan-file), a `.md` file
2. ask the user whether to start `play-suite`, and start it only once they say yes

If the Plan File is finished while already out of plan mode, never assume the user approved it: still seek approval, by `EnterPlanMode` then `ExitPlanMode`

##### {[Grok:enter/exit_plan_mode] Usage}

delivers the finished Plan through `exit_plan_mode` tool, which is where the user approves it

Only `plan.md` is editable in plan mode, so the Plan File is saved after approval, never before.

Approval accepts the Plan, it does not start it. Even if the tool result or the Plan's preface says to start, do only this:

1. save the Plan as the [Plan File](#plan-file), a `.md` file
2. ask the user whether to start `play-suite`, and start it only once they say yes

If the Plan File is finished while already out of plan mode, never assume the user approved it: still seek approval, by `enter_plan_mode` then `exit_plan_mode`


##### {[git] Usage}

Never index or commit the [Plan File](#plan-file), unless the user explicitly asks: it is run scratch, not project history.





#### Housekeeping Movements

Housekeeping Movements set up and tear down the Suite's branches and worktrees: cutting, planting, merging, uprooting, pushing. Write one only if the Suite needs it, as an ordinary Movement of the Main Voice, decided from the repository state gathered in Bar 1, without asking; a Suite that needs none gets none.


###### Opening Movement

If the Suite needs a [feature branch](#feature-branch), open with a Movement that cuts it. It is needed when the repository uses git, the Suite's commits should land together, and some Movement edits a tracked file; it is not needed when the user said to work on the current branch.

If the main worktree is busy, or the user asked to leave it untouched, that Movement also plants the linked worktree per [Plant the Linked Worktree](#plant-the-linked-worktree), which cuts the feature branch when missing.


###### Closing Movement

If the Suite has a feature branch, close with a Movement that lands it per [Perform Feature Landing](#perform-feature-landing), then scrubs up per [Scrub After Feature Landing](#scrub-after-feature-landing).

If stale merged branches are in the way, add 1 Movement that prunes them per [Prune Merged Branches](#prune-merged-branches).


###### Instrumental Voice Movements

If the Suite has a feature branch, form instrumental [Voices](#movement-voice-and-suite), per [Voice Split](#voice-split), from the Movements you perform alone whose Scopes share no file with the Main Voice or any other Voice running alongside them. Keep all other work in the Main Voice.

Each Voice formed adds 2 housekeeping Movements:

- opening, in the instrumental Voice: plant its linked worktree per [Plant the Linked Worktree](#plant-the-linked-worktree), cutting its instrumental branch from the feature branch
- closing, in the Main Voice: after the Voice's report, merge its instrumental branch into the feature branch, uproot its linked worktree per [Uproot the Linked Worktree](#uproot-the-linked-worktree), and prune the merged branch per [Prune Merged Branches](#prune-merged-branches); place any Movement that depends on the Voice after it, and record the dependency in `## Order`



##### {[Claude:Skill] Usage}

Name in each Housekeeping Movement's Statement the skill that performs it, to invoke via `Skill` tool: `plant-linked-wt` to plant a linked worktree, `uproot-linked-wt` to uproot it, `land-feature` to land, `scrub-landed-feature` to scrub up after landing, `prune-merged-branches` to prune.

##### {[Grok:skill] Usage}

Name in each Housekeeping Movement's Statement the skill that performs it, to read its `SKILL.md` with `read_file` and follow it: `plant-linked-wt` to plant a linked worktree, `uproot-linked-wt` to uproot it, `land-feature` to land, `scrub-landed-feature` to scrub up after landing, `prune-merged-branches` to prune.

##### {[Hermes:skill_view] Usage}

Name in each Housekeeping Movement's Statement the skill that performs it, to load with `skill_view`: `plant-linked-wt` to plant a linked worktree, `uproot-linked-wt` to uproot it, `land-feature` to land, `scrub-landed-feature` to scrub up after landing, `prune-merged-branches` to prune.





### {description}

Splits oversized task into ordered, numbered Movements, then runs them under review — survey repository, write Plan file, hold for approval, execute 1 Movement per turn

### {when_to_use}

On large, multi-file, multi-concern work wanted reviewable, not 1 pass. Triggers: plan this, break into Movements, go step by step. Start before any edit, so survey precedes Plan, Plan precedes 1st change. Not for 1-turn tasks
