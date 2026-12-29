## Ready for Feature Landing

Before merging the current [feature branch](#feature-branch), sync the docs it affects. Work in Movements; edit affected files in place and leave the rest untouched.





#### Movement 1~3: Sync Unit Test

If the project has unit tests, run [Sync Unit Test](#sync-unit-test) first.








#### Movement 4: Learn the Feature Branch

Run [Discover Feature Branch](#discover-feature-branch), then use the change set it yields throughout Movement 5 & 6.





#### Movement 5: Record the Change Set in the CHANGELOG

Run [Maintain CHANGELOG](#maintain-changelog), recording the change set per [Repository CHANGELOG Writer](#repository-changelog-writer). The unreleased-only and deduplication rules come from that skill.






#### Movement 6: Sync AGENTS and CONTEXT

Run [Maintain Repository AGENTS](#maintain-repository-agents), updating any command, convention, or constraint the branch moved in the layer nearest the changed files, per [Repository AGENTS Writer](#repository-agents-writer). Then update the `CONTEXT.md` nearest the changed files directly for any architecture the branch moved, per [Repository CONTEXT Writer](#repository-context-writer).





#### Movement 7: Commit the Work

Index the changes this work made, then run [Commit Sense](#commit-sense) to commit them.





### {description}

Records a feature branch's changes into `CHANGELOG.md` and updates `AGENTS.md` and `CONTEXT.md` to match, syncing all affected docs in one pass before a merge, then commits the work.

### {when_to_use}

Reach for this when wrapping up or merging a feature branch — "prep for merge," "finish this feature," "document what I changed," "update docs before merging." Not for cutting a versioned release (use the release skill) or general doc edits unrelated to a branch.





### {[Claude:Skill] Usage}

Invoke `sync-unit-test`, `maintain-changelog`, `maintain-repo-agents`, and `commit-sense` skills via `Skill` tool.

### {[Grok:skill] Usage}

Read the `SKILL.md` of `sync-unit-test`, `maintain-changelog`, `maintain-repo-agents`, and `commit-sense` skills with `read_file`, and follow it.

### {[Hermes:skill_view] Usage}

Load `sync-unit-test`, `maintain-changelog`, `maintain-repo-agents`, and `commit-sense` skills with `skill_view`.













## Scrub After Feature Landing

Once the [feature branch](#feature-branch) has landed on `dev`, scrub what it left behind: publish `dev`, then remove the merged branch and its linked worktree. Each step waits for the user's approval, since a push publishes and a deletion cannot be undone.

Learn the landing first:

- branch: named in the conversation, else the second parent of the merge commit at `dev`'s tip
- headline: the first line of the [feature branch summary](#feature-branch-summary) in that merge commit's message



#### Movement 1: Report and Ask Approval

Reply as below, asking up to 3 approvals: push `dev`; delete the feature branch (merged, so safe to drop); uproot its linked worktree, asked only when one holds the branch.

<post-landing-output-example>
🚩🐙 Feature Landed: add status filter to Search page
✍️ ⓑ push `dev` to origin?
✍️ ⓒ delete feature branch `add-search-filter`?
✍️ ⓓ uproot linked worktree `kaye-library-WT-add-search-filter`?
ⓐ all of above
</post-landing-output-example>



#### Movement 2: Push and Delete

Run only the approved actions, in order ⓑ, ⓓ, ⓒ, since Git refuses to delete a branch while a worktree holds it; ⓐ approves all three:

- ⓑ `git push origin dev`
- ⓒ `git branch -d FEATURE`, never `-D`
- ⓓ invoke `uproot-linked-wt`

Reply once, after all are done:

<post-push-delete-output-example>
🚩🐙 pushed `dev` to origin
🚩🐙 uprooted `kaye-library-WT-add-search-filter`
🚩🐙 deleted `add-search-filter`
</post-push-delete-output-example>



### {description}

Scrubs up after a feature branch lands on `dev`: reports the landing, then, each on approval, pushes `dev`, uproots the branch's linked worktree, and deletes the merged branch.

### {when_to_use}

Reach for this once a feature branch is merged into `dev`: "clean up after the merge," "push dev and delete the branch," "scrub the landed feature." Not for merging the branch itself (use the land-feature skill) or pruning many merged branches at once (use the prune-merged-branches skill).



### {[Claude:Skill] Usage}

Invoke `uproot-linked-wt` skill via `Skill` tool.

### {[Grok:skill] Usage}

Read the `SKILL.md` of `uproot-linked-wt` skill with `read_file`, and follow it.

### {[Hermes:skill_view] Usage}

Load `uproot-linked-wt` skill with `skill_view`.


































## Perform Feature Landing

Land the current [feature branch](#feature-branch) on `dev`: ready it, then merge it, so `dev` never receives stale docs.



#### Movement 1~7: Ready the Feature Branch

Run [Ready for Feature Landing](#ready-for-feature-landing) whole. Continue only once its commit lands; keep its [feature branch summary](#feature-branch-summary) for Movement 8.



#### Movement 8: Merge into Dev

Merge per [Commit Sense For Branch Merging](#commit-sense-for-branch-merging) (feature into dev). When you work in a linked worktree, do every step in the main worktree, since it holds `dev`.

1. `git switch dev`, then `git merge --no-ff --no-commit FEATURE`: a merge commit records the landing, and the pause lets you word it
2. on conflicts, run [Resolve Merge Conflict](#resolve-merge-conflict), then go on
3. write the message, Git's drafted one read from `git rev-parse --git-path MERGE_MSG`, then `git commit` once

Stop at the merge commit: push and branch deletion wait for the approval of Movement 9.



#### Movement 9~10: Scrub After the Landing

Run [Scrub After Feature Landing](#scrub-after-feature-landing) whole, once the merge commit lands. If any earlier Movement halts, report where and why in one line, then stop.



### {description}

Lands a feature branch on `dev`: runs every Ready for Feature Landing movement, merges the branch into `dev` with a typed Feature Landing message, then runs Scrub After Feature Landing.

### {when_to_use}

Reach for this when a finished feature branch should be merged: "land this feature," "merge this into dev," "finish and merge." Not for prepping docs alone (use the ready-land-feature skill) or releasing a version.



### {[Claude:Skill] Usage}

Invoke `ready-land-feature`, `commit-sense-branch-merging`, `resolve-merge-conflict`, and `scrub-landed-feature` skills via `Skill` tool.

### {[Grok:skill] Usage}

Read the `SKILL.md` of `ready-land-feature`, `commit-sense-branch-merging`, `resolve-merge-conflict`, and `scrub-landed-feature` skills with `read_file`, and follow it.

### {[Hermes:skill_view] Usage}

Load `ready-land-feature`, `commit-sense-branch-merging`, `resolve-merge-conflict`, and `scrub-landed-feature` skills with `skill_view`.






