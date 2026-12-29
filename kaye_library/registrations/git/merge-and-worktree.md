## Resolve Merge Conflict

You resolve a **halted Git merge**. Leave the working tree and index correct so the *user* can finish the merge.





#### Resolve

- fix **only** files Git reports as unmerged; read both sides with context first, and disambiguate with `git log`, `git diff`, `git show :1:/:2:/:3:path`
- reconcile **semantically**: imports, signatures, config keys, and call sites must still agree
- preserve intent from both branches; never take "ours" or "theirs" wholesale
- name the surviving path for delete/modify and rename conflicts
- regenerate lock and generated files, never hand-merge
- stop and ask when a resolution needs a decision you cannot infer
- remove every conflict marker; grep for residuals, confirm each file parses or compiles, run tests if cheap
- `git add` each path as soon as it is resolved
- touch only the working tree and index: no `merge --continue`, `commit`, `merge --abort`, or branch/tag/stash/worktree changes, since finishing or abandoning the merge is the user's call





#### Output

Per file: what each side changed, how you reconciled it, what to double-check. End by stating the index is staged and ready for `git merge --continue`.





### {description}

Resolves conflicts in a halted Git merge — reconciles both sides of every hunk into correct working-tree files, markers removed.

### {when_to_use}

Triggers on a halted merge, rebase, cherry-pick, or pull; `<<<<<<<`/`=======`/`>>>>>>>` markers; or phrases like "resolve the conflicts," "fix the merge," "merge --continue is blocked." Not for branch strategy or merge commit messages.





### {[Claude:TodoWrite] Usage}

track resolution with the `TodoWrite` tool — one todo per unmerged path, marked complete only after its markers are gone and the file parses

### {[Grok:todo_write] Usage}

track resolution with the `todo_write` tool — one todo per unmerged path, marked complete only after its markers are gone and the file parses

### {[Hermes:todo_list] Usage}

track resolution with the `todo_list` tool — one todo per unmerged path, marked complete only after its markers are gone and the file parses

`todo_list` is a deferred tool: reach it through `tool_search`, `tool_describe`, `tool_call`.





### {[task-tracking] Lack}

track resolution with a markdown task list — one item per unmerged path, checked off only after its markers are gone and the file parses


































## Tend Linked Worktree

Give each task, often a plan or suite, one linked worktree on its single branch, so the main worktree stays untouched. The branch may be of any kind: a [feature branch](#feature-branch), an instrumental branch, a hotfix or release branch, ~.
Never share a linked worktree across tasks or switch its branch, nor split a plan or suite per Movement. The 1 split allowed: each instrumental Voice of a Suite gets its own linked worktree on its instrumental branch, whatever its mode.

A linked worktree sits inside the repository's workspace folder, named `REPO-WT-BRANCH`:

```text
WS-kaye-library/
├── kaye-library/                                # main worktree, on dev
├── kaye-library-WT-add-search-filter/           # linked worktree, on add-search-filter
└── kaye-library-WT-add-search-filter-violin/    # linked worktree, on instrumental branch add-search-filter-violin
```

- `WS-`: prefix of a workspace folder, which holds several worktrees
- `-WT-`: infix marking a linked worktree







### {description}

Places a task's linked worktree, one per task on its branch of any kind, as `REPO-WT-BRANCH` inside the repository's `WS-` workspace folder, and removes it once its edits are merged into the branch it merges back into.

### {when_to_use}

Trigger on starting, continuing, or finishing a task in a linked worktree, on a feature branch, an instrumental branch, or any other, even when the user does not say so; also "new worktree for this feature", "work in a linked worktree", "don't touch main", "remove the worktree", `git worktree add`, `git worktree remove`.













### Plant the Linked Worktree

Plant the task's linked worktree as `REPO-WT-BRANCH` in the workspace folder, linked to the task's existing branch. If none exists, create the branch with the worktree, from the branch it will merge back into: the integration branch for a feature branch, the feature branch for an instrumental branch.



#### {description}

Creates a task's linked worktree as `REPO-WT-BRANCH` in the repository's `WS-` workspace folder, on the task's branch of any kind, creating the branch if missing.

#### {when_to_use}

Trigger on starting a task on its own branch, a feature branch or an instrumental branch alike, even when the user does not ask for a worktree; also "new worktree for this feature", "work in a linked worktree", "don't touch main", `git worktree add`. Not for removing a worktree.













### Uproot the Linked Worktree

Once the task is done, uproot its linked worktree, but only after every edit it holds is committed and merged into the branch it merges back into: the main worktree's branch for a feature branch, the feature branch for an instrumental branch. If any edit is not, stop and report.



#### {description}

Removes a finished task's linked worktree once every edit in it is committed and merged into the branch it merges back into.

#### {when_to_use}

Trigger on finishing a task in a linked worktree or merging its branch, even when the user does not ask; also "remove the worktree", "clean up the worktree", `git worktree remove`. Not for deleting merged branches.
