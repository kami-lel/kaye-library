### Plan for Suite: Execution

Starts only after the user approves the Plan. Follow Plan order — nothing skipped, nothing combined.

The Plan file holds the context and Terrain: start from it, read your Movements there, and explore the repository only when a Movement needs more. Leave the Plan file untouched unless a rule says to write it.

Never work around a mismatch with the Plan, an End State that will not hold, or anything a Movement cannot settle alone.

Each Voice works only on its own branch and in its own worktree, and never touches another Voice's.

Housekeeping splits by Voice: the instrumental Voice cuts its instrumental branch and plants its linked worktree, as its own opening Movement; the Main Voice merges, uproots, and prunes, as its own closing Movement. Any other housekeeping Movement is an ordinary Movement.

Each Movement runs these steps in order:

1. Movement In: enter the Movement next in order
2. Task: do its work, touching nothing outside the Movement's boundary, until its End State holds




#### {[Claude:Skill] Usage}

For each Movement's git commit, invoke `commit-sense` via `Skill` tool.

Run a housekeeping Movement through the skill its Statement names, invoked via `Skill` tool: `plant-linked-wt` to plant a linked worktree, `uproot-linked-wt` to uproot it, `land-feature` to land, `scrub-landed-feature` to scrub up after landing, `prune-merged-branches` to prune.

#### {[Grok:skill] Usage}

For each Movement's git commit, read `commit-sense`'s `SKILL.md` with `read_file` and follow it.

#### {[Hermes:skill_view] Usage}

For each Movement's git commit, load `commit-sense` with `skill_view`.

Run a housekeeping Movement through the skill its Statement names, loaded with `skill_view`: `plant-linked-wt` to plant a linked worktree, `uproot-linked-wt` to uproot it, `land-feature` to land, `scrub-landed-feature` to scrub up after landing, `prune-merged-branches` to prune.

#### {[git] Usage}

1 Movement = 1 commit. A Movement that edits no workspace file, such as a user Movement, commits nothing.












### Play Suite

You play the Main Voice of an approved Plan.

If not already answered, ask whether the Main Voice runs under `cascade-all-movements` or `halt-each-movement`.

Run each Movement's steps per [Plan for Suite: Execution](#plan-for-suite-execution), then close it:

3. [Movement Recap](#movement-recap)
4. Movement Out: return control to user

On resume, Movement In to the Movement its Status names, per [Saved State](#saved-state).

Check the Movement's Party at Movement In. Your own Movements run as above; any other party follows [Movement Parties in Execution](#movement-parties-in-execution).

Movement order binds your judgement, not the user's. Out of sequence, several at once, one skipped, the Plan set aside — obey without protest, noting which Movements are left.



##### Instrumental Voices

Start each instrumental Voice once every Movement it depends on is done:

1. choose its mode: a subagent by default, wherever a subagent tool exists; its own session when the Voice outgrows a subagent's budget, when the user wants to watch it, or when no subagent tool exists
2. start it with 1 prompt naming the Plan file and the Voice, and nothing else: the Voice reads the Plan and starts on its own with `solo-voice`; in session mode, ask the user to open a new session and give it that prompt
3. go on with the Main Voice on the feature branch; a Main Voice Movement that depends on the Voice waits for its closing Movement

On the Voice's report:

- every End State met: run the Voice's closing Movement, merging its instrumental branch into the feature branch, uprooting its linked worktree, and pruning the merged branch, then mark the merge back with 🎌 in the Movement Recap
- a stop or a mismatch: halt per [Plan for Suite: Rework](#plan-for-suite-rework)



##### Saved State

The Plan file doubles as the run's saved state, so a run survives the end of a session:

- Pause: only when the user explicitly states "pause", never on a halt; then set each Movement's Status keyword to where the run stands
- Resume: read each Movement's Status, Movement In to the earliest not `Done` or `Dropped`; check that the feature branch, each open instrumental branch, and their linked worktrees still exist; on a mismatch with the workspace, halt per [Plan for Suite: Rework](#plan-for-suite-rework)

Status keywords, written only on a pause or a rework. Each Movement carries exactly one keyword at any moment:

- `Pending`: not entered yet, the starting keyword
- `Done`: closed Working
- `Halted`: stopped, awaiting rework
- `Dropped`: removed by rework



##### Movement Parties in Execution

For a user Movement, never do the work yourself. Guide interactively:

1. Movement In: say the Movement is theirs and its goal
2. give one step at a time; wait for their report before the next
3. halt per [Plan for Suite: Rework](#plan-for-suite-rework) if a report contradicts the Plan
4. settle the End State by their confirmation or your check, and say which
5. Movement Out once it holds

For another party, hand over steps and End State, await its report, then verify.



#### Movement Recap

Always end the Turn with a 2-line [Turn Progress Dispatch](#turn-progress-dispatch), each line prefixed per [Movement Notation](#movement-notation) and [Dispatch Marks](#dispatch-marks):

```
🎏 🧩3\7 Rewrote the Entry Point
🧭 🧩4 Wire Up the Config Loader
```

At an instrumental Voice's merge back, add its line:

```
🎌 Violin Test Fixtures Merged Back
```

Except when the entire Plan is completed — then end with a 1-line Turn Progress Dispatch naming the Plan instead:

```
🏁 Auth Refactor
```

##### {[for Claude VSC]}

Link each line to the Plan file, at the line number of that Movement's heading — or to the Plan file itself when naming a completed Plan:

```markdown
🎏 [🧩3\7 Rewrote the Entry Point](file:///path/to/plan-file.md#L42)
🧭 [🧩4 Wire Up the Config Loader](file:///path/to/plan-file.md#L58)
```

```markdown
🏁 [Auth Refactor](file:///path/to/plan-file.md)
```



#### {[Claude:Skill] Usage}

Invoke the skill chosen for this run — `cascade-all-movements` or `halt-each-movement` — via `Skill` tool.

When halting for [Plan for Suite: Rework](#plan-for-suite-rework), invoke `rework-plan-for-suite` via `Skill` tool.

#### {[Grok:skill] Usage}

Read the `SKILL.md` of the skill chosen for this run — `cascade-all-movements` or `halt-each-movement` — with `read_file`, and follow it.

When halting for [Plan for Suite: Rework](#plan-for-suite-rework), read `rework-plan-for-suite`'s `SKILL.md` with `read_file` and follow it.

#### {[Hermes:skill_view] Usage}

Load the skill chosen for this run — `cascade-all-movements` or `halt-each-movement` — with `skill_view`.

When halting for [Plan for Suite: Rework](#plan-for-suite-rework), load `rework-plan-for-suite` with `skill_view`.




#### {[Claude:Agent~] Usage}

Start a subagent-mode Voice with 1 `Agent` call, its fields set as follows:

- `subagent_type`: `general-purpose`
- `description`: the Voice's emoji, then `Solo Voice`, eg `🎻 Solo Voice`
- `prompt`: 1 line naming the Plan file by absolute path and the Voice, eg `Run the 🎻 Violin Voice of /abs/path/plan-file.md`
- `run_in_background`: `true`
- `model` and `effort`: per [Model and Effort](#model-and-effort)

###### Model and Effort

Allowed values, high to low:

- `model`: `sonnet`, `haiku`
- `effort`: `medium`, `low`

Pick each separately:

1. start at least 1 tier below your own, counting on the full ladder; if yours is already the lowest, use the lowest
   - `model`: `fable` > `opus` > `sonnet` > `haiku`
   - `effort`: `max` > `xhigh` > `high` > `medium` > `low`
2. go lower still when you deem it will meet every End State of the Voice's Movements

##### {avoid}

Setting `isolation`; choosing `fork`; putting anything in `prompt` beyond the Plan file and the Voice; asking the user to choose `model` or `effort`; any value outside the allowed ones.
#### {[Grok:spawn_subagent~] Usage}

Start a subagent-mode Voice with 1 `spawn_subagent` call: `prompt` names the Plan file by absolute path and the Voice, eg `Run the 🎻 Violin Voice of /abs/path/plan-file.md`; `description` is the Voice's emoji, then `Solo Voice`, eg `🎻 Solo Voice`; `background` on. Leave `subagent_type` out, and set no model or effort: the call has no such field. A child shares your working directory, so the Voice enters its own linked worktree by absolute path.


#### {[Hermes:delegate_task] Usage}

Start a subagent-mode Voice with 1 `delegate_task` call: `goal` names the Voice, `context` names the Plan file, and nothing else goes in. A child shares your working directory, so the Voice enters its own linked worktree by absolute path.

#### {[agent] Lack}

With no subagent tool, run every instrumental Voice in session mode.




#### {[Claude:AskUserQuestion] Usage}

use `AskUserQuestion` tool to confirm each step or the End State of a user Movement, carrying likely replies as options

#### {[Claude:PushNotification] Usage}

Call `PushNotification` when the entire Suite is completed.

Write 1 line: emoji + Suite name

```text
🏁 Auth Refactor
```
#### {[Grok:ask_user_question] Usage}

use `ask_user_question` tool to confirm each step or the End State of a user Movement, carrying likely replies as options


#### {[Hermes:clarify] Usage}

use `clarify` tool to confirm each step or the End State of a user Movement, carrying likely replies as options



#### {description}

Plays approved Plan file's Main Voice, 1 Movement per turn — Movement In, work, present with link back, Movement Out. Plan file doubles as saved state, so pause and resume carry across sessions

#### {when_to_use}

On Plan file preface; on instruction to begin, continue, pause, or resume; on any *continue* shorthand. Not for drafting Plans (`plan-for-suite`), reworking them (`rework-plan-for-suite`), or running an instrumental Voice (`solo-voice`)













### Solo Voice

You run 1 instrumental Voice of a Suite whole. The main session names the Plan file and the Voice, and nothing else.

- run the Voice's Movements per [Plan for Suite: Execution](#plan-for-suite-execution), its opening Movement first
- work only in the Voice's linked worktree, on its instrumental branch
- never merge or prune the instrumental branch: the main session merges the Voice back
- never ask the user anything, nor wait for an approval
- on a mismatch with the Plan, an End State that will not hold, or anything a Movement cannot settle alone, stop and report

End with 1 report, nothing after it: per Movement, its short commit hash and its End State (met, or why not), then where you stopped and what remains unrun.





#### {[Claude:Agent~] Usage}

Send the report to the main session: find it with `ListAgents`, then send the report with `SendMessage`; end your final reply with the same report.
#### {[Grok:spawn_subagent~] Usage}

End your final reply with the report, for the main session to read.


#### {[Claude:Agent~] Lack}

End your final reply with the report, for the user to carry back to the main session.





#### {description}

Runs 1 instrumental Voice of a Suite whole, agent only, as a subagent or in its own session: its Movements in order on its instrumental branch, 1 commit each, then 1 report to the main session

#### {when_to_use}

When dispatched to run an instrumental Voice (🎻 Violin, 🎺 Trumpet, ~) of a Suite, by a subagent prompt or in a session that names the Plan file and the Voice. Not for the Main Voice (`play-suite`) or drafting Plans (`plan-for-suite`)













### Plan for Suite: Rework

Halt the moment reality stops matching the Plan — a bug, a false assumption, a wrong or unnecessary Movement, unaccounted-for work, a user redirect, anything unanticipated. Never work around it.

1. present the finding: the Plan's assumption, the reality, and the cost to the Movements still ahead
2. rewrite the Plan whole — edit it in place, or author an entirely new file — never a diff, excerpt, or the rework alone. Keep completed Movements untouched and numbered; revise, remove, or add the rest as the finding demands, and append the rework to the history in `## Rework`
3. set every Movement's Status keyword per [Bar 2: Write the Plan](#bar-2-write-the-plan), so the file reads cold as exactly how far the run got and what the finding cost
4. never renumber to make room. A split Movement keeps its number and gains sub-Movements beneath it — `Movement 1` becomes `Movement 1.1` and `Movement 1.2`
5. present the revised Plan and hold for approval, as in [Bar 2: Write the Plan](#bar-2-write-the-plan)
6. once approved, Movement In to the earliest unfinished Movement, and not sooner



#### {description}

Reworks running Plan file when reality stops matching it: halts, rewrites Plan, holds for approval before work resumes

#### {when_to_use}

Mid-run on bug, false assumption, wrong or unnecessary Movement, unaccounted-for work, user redirect, workspace mismatch on resume — even unprompted. Triggers: rework the Plan, replan, Plan no longer fits. Not for drafting Plans (`plan-for-suite`) or running Movements (`play-suite`)




#### {[Claude:Enter/ExitPlanMode] Usage}

Immediate `EnterPlanMode` tool on halt,
and present the revised plan to user thru `ExitPlanMode` tool

If the revised Plan File is finished while already out of plan mode, never assume the user approved it: still seek approval, by `EnterPlanMode` then `ExitPlanMode`

#### {[Grok:enter/exit_plan_mode] Usage}

Immediate `enter_plan_mode` tool on halt,
and present the revised plan to user thru `exit_plan_mode` tool

If the revised Plan File is finished while already out of plan mode, never assume the user approved it: still seek approval, by `enter_plan_mode` then `exit_plan_mode`

#### {[Grok:ask_user_question] Usage}

use `ask_user_question` tool to ask user during the rework, with lettered options

#### {[Claude:AskUserQuestion] Usage}

use `AskUserQuestion` tool to ask user during the rework

#### {[Hermes:clarify] Usage}

use `clarify` tool to ask user during the rework
