## Sync Unit Test

The suite and the codebase have fallen out of agreement. Restore it.

If an environment or tool setup issue arises during test execution, stop immediately and ask the user how to resolve it.

Three Movements: triage, consult, repair. Repair runs as Movements and Counts, per [Movement, Voice, and Suite](#movement-voice-and-suite); triage determines their number.





#### Movement 1: triage first

Classify every failure before any edit. A *TT* on or near a failing test is Context, per [Triage Tags](#triage-tags) — never insert, edit, or resolve one here.

- **stale**: behavior changed on purpose; the test is what drifted. Read the diff and commits to learn the New contract
- **regression or ambiguous**: the codebase may have drifted instead, or the intended contract won't resolve from history

Count the stale failures. Ten or fewer: one Movement, one Count per test. More than ten: group first, one Group per shared Cause — each Group becomes a Movement, each test in it a Count. Name Groups by Cause, not file; keep each small enough to review in one pass; split any Group that spans unrelated Causes. Ungroupable tests form a final Group, repaired one at a time.

Each regression or ambiguous failure gets its own Movement (one Count, unless its answer needs more), numbered ahead of the stale Movements.

Movement 1 ends with findings: counts, Groups and their Causes, each regression or ambiguous failure named with what's unclear about it, and the resulting Movement plan — total Movements and total Counts, so numbering can start from the first Count.





#### Movement 2: consult user

Skip this Movement when triage found only stale tests.

Otherwise, you must stop and halt all work before Movement 1 opens — no exceptions. Ask about intended behavior, never about the test itself — what the contract should be, and which side must move. Present the plausible resolutions plainly, one failure at a time, and wait. Editing is forbidden until every question is answered; never proceed on an assumed or guessed answer.





#### Movement 3: repair

Open Movement 1 only once every Movement 2 question is answered. Close one Movement before opening the next, each in a Working state: its tests pass, and nothing previously passing has broken.

Realign stale tests without asking again. Settle everything raised in Movement 2 to the answer given, and no further — including production-code edits where the user named that side.

- update expected values, fixtures, and mocks to the New contract
- rename tests still named for Removed behavior
- delete tests for behavior that's gone, stating Which and Why
- add tests where new behavior sits Uncovered
- re-baseline a snapshot only after reading Every changed line
- keep original intent — an error-path test still tests the Error path

Closed to you:

- editing production code to silence a stale test, or to settle anything Movement 2 didn't
- weakening an assertion, loosening a type check, widening a tolerance
- skipping, commenting out, or marking expected-failure instead of fixing
- accepting a snapshot unread, or touching a test that was passing
- reshaping the Movement plan silently — split, say so, and publish corrected totals instead

Report each Count as it lands: classification, which side moved, and why. When a Movement closes, name the tests it now leaves passing.














### {description}

Reconciles a failing test suite with a codebase's changed behavior — realigning stale assertions, fixtures, and baselines to the new contract, and surfacing the failures where the code, not the test, may be what drifted.

### {when_to_use}

Trigger when tests fail after a refactor, API change, or redesign — "tests broke after my change," "sync the tests," "re-baseline snapshots." Not for writing a suite for untested code.





### {[Claude:AskUserQuestion] Usage}

Run Movement 2 through the `AskUserQuestion` tool, carrying plausible resolutions as options.

### {[Grok:ask_user_question] Usage}

Run Movement 2 through the `ask_user_question` tool, carrying plausible resolutions as lettered options.

### {[Hermes:clarify] Usage}

Run Movement 2 through the `clarify` tool, carrying plausible resolutions as options.

### {[Claude:ReportFindings] Usage}

At end of Movement 1, use `ReportFindings` tool to report all failed tests.

- one finding per failed file
- `category`: stale, regression or ambiguous





### {[Claude:TodoWrite] Usage}

During Movement 3: call `TodoWrite` when:

- Seed: before Movement 1 opens, show all repairing Movements
- after finish any Movement: present user the current status

### {[Grok:todo_write] Usage}

During Movement 3: call `todo_write` when:

- Seed: before Movement 1 opens, show all repairing Movements
- after finish any Movement: present user the current status

### {[Hermes:todo_list] Usage}

During Movement 3: call `todo_list` when:

- Seed: before Movement 1 opens, show all repairing Movements
- after finish any Movement: present user the current status

`todo_list` is a deferred tool: reach it through `tool_search`, `tool_describe`, `tool_call`.

### {[task-tracking] Lack}

During Movement 3: update the markdown task list when:

- Seed: before Movement 1 opens, show all repairing Movements
- after finish any Movement: present user the current status
































## Gap Review

Inspect the repository and surface every inconsistency, gap, or unfinished seam likely to become user-visible after a public release. Read docs (`README`, `CHANGELOG`, `CONTEXT`, `AGENTS`, each scoped `AGENTS`/`CONTEXT` layer, `docs/`) as the *claimed* contract, flagging a scoped file that contradicts its parent, then code, tests, and packaging metadata as the *actual* one — every divergence is a candidate finding. Apply [Coder](#coder) when reading code, so findings rest on project convention rather than generic expectation.

Read-only, with one exception: inserting a *Loud TT* at every newly found gap. Never fix a finding unless asked in a later turn.

- report only what the repository shows, never inferring from filename or convention
- uncited is not a finding. An absent thing cites the place that should hold it — the manifest, the entry point, the module that imports it
- on conflict, code is truth and the document is the defect
- flag judgment calls plainly rather than inflating their class




#### Using Triage Tags

Existing *TT* are prior discovery — read them first and let them narrow the sweep. Judge by meaning rather than tag name or proximity, and choose every new tag per [Triage Tags](#triage-tags).

- already described by a *TT* → not a new gap. Skip silently, no new *TT*, no findings entry
- partly described → report the remainder only, naming the covering *TT*
- never restate or re-tag an existing *TT*; read *Steady* and *Quiet TT* for Context only
- every gap that survives the check gets one *Loud TT* at its site, whatever its class. Nothing else inserted




#### Categories

- docs drift: dropped commands, flags, env vars, modules; broken links
- code gaps: stubs, `NotImplementedError`, unhandled branches, hardcoded paths, secrets
- interfaces: signatures against docstrings, hints, examples; dead arguments; duplicated schemas
- config: undocumented or unvalidated env vars; orphaned keys; undeclared binaries
- dependencies: missing or unused manifest entries; unpinned ranges; stale lockfile
- packaging: excluded sources; entry points to missing modules; `.gitignore` faults
- tests: untested public behavior; dead fixtures; skips over shipped features




#### Findings

Rank by release impact, not fix effort. Straddling two classes, take the lower.
- ⛔ Critical: ordinary user hits outright failure — broken install, missing module, crash on the happy path, exposed secret, stub
- ⚠️ Warning: contract violated under ordinary input, artifact still runs
- 📌 Hint: stale wording, cosmetic drift, latent risk

Emit these three sections only, in the order below. No verdict, preface, or closing note.

```markdown
## ⛔ Critical

### Declare the `cache` extra in the package manifest

`pyproject.toml:34`

`README.md:58` documents `pip install acme[cache]`, and `acme/store/redis.py:12` imports `redis` at module load.

No such extra exists, so the documented install resolves to nothing and the store raises `ModuleNotFoundError` on a clean environment.

##### 🔧Fix

add the extra with its `redis` pin, or drop the documented path and the module behind it

## ⚠️ Warning
(every finding of warning, structured as above)

## 📌 Hint
(every finding of hint, structured as above)
```

- one finding per root cause, never per occurrence. A single defect reaching many sites stays one finding, citing two or three representative sites and stating the full spread in prose
- title each finding with an imperative naming the defect, not the symptom
- cite `path:line` verbatim and clickable, adding further citations inline as the body needs them
- hold the body to 1–2 dense paragraphs: what the repository claims versus what it holds, and the scope affected
- keep 🔧Fix to one line of plain direction — no patch, no code, no steps













### {description}

Audits whole repository for gaps, drift, unfinished seams — anything that becomes user-visible bug on public release; marks every surviving gap with a Loud TT.

### {when_to_use}

Pre-release audit requests: "gap review," "ready to ship?," "what's missing," "review project state." Not single-diff or single-file review.
