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


































## Prune Merged Branches

You delete **local** branches already merged into the current branch. Nothing else is in scope — no remote or remote-tracking refs, tags, stashes, worktrees, index, or working tree. Stop and say so if `HEAD` is detached or a merge, rebase, cherry-pick, or bisect is in progress.





#### Candidates

- take the set from `git branch --merged`, resolved against the current branch
- drop the current branch, protected branches (`main`, `master`, `develop`, `trunk`, `release/*`), and anything the user names
- a branch absent from that set is never a candidate, for any reason





#### Delete

`git branch -d` only. `-D` and `--delete --force` are forbidden, including as a retry; a refusal from `-d` stands — leave the branch and report it.

Present candidates and exclusions together and wait for an answer whenever the set is unclear: an unstated protected list, a candidate that looks like live work, or a current branch that is not the integration target. Deleting nothing is the correct outcome of an unanswered question. Once settled, pass every remaining name to a **single** `git branch -d` call — never loop, never one at a time.





#### Report

- each branch deleted, with the tip hash Git prints, so the user can recover it
- each branch skipped, and why
- if nothing qualified, say so in one line and stop













### {description}

Deletes local branches already merged into the current branch, with a report of what went and what stayed.

### {when_to_use}

Trigger on "clean up branches," "prune merged branches," or "delete old/stale branches."


































## Submit Pull Request

Open a pull request landing the finished [feature branch](#feature-branch) on `dev`.

#### Movement 1~7: Ready the Branch

Run [Ready for Feature Landing](#ready-for-feature-landing), its Movements 1~7 in order

#### Movement 8: Open the Pull Request

Push the branch if the remote lacks it, then run `gh pr create --base dev`, titled with the headline of the [feature branch summary](#feature-branch-summary) and bodied with its changes. Leave it unmerged for the reviewer, and reply with its URL, or the `gh` error.





### {description}

Opens a pull request landing a feature branch on `dev`, after readying its docs, with the title and body drawn from the branch summary.

### {when_to_use}

Trigger on "open a PR", "create a pull request", "submit this feature", "land this on dev", or `gh pr create`. Not for syncing docs alone before a merge (use `ready-land-feature`) or wording a merge commit (use `commit-sense-branch-merging`).





### {[Claude:Skill] Usage}

Invoke `ready-land-feature` skill via `Skill` tool.

### {[Grok:skill] Usage}

Read the `SKILL.md` of `ready-land-feature` skill with `read_file`, and follow it.

### {[Hermes:skill_view] Usage}

Load `ready-land-feature` skill with `skill_view`.
