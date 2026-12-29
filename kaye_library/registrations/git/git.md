# Git

<!-- Todo commit as kaye -->

## Working with Git

Use these Git terms, no synonyms. Abbreviations are decode-only: never write them in a reply.

(((git-abbr)))

----

- edit in the workspace; index your own changes when done or partly done
- run `git status` or `git diff` only when the codebase differs from what you expect





#### Working Alongside the User

- the user may work in the same workspace or worktree at the same time. Treat any change you did not make as theirs: never revert, index, or commit it
- if a change you did not make blocks your work, stop and report





#### Actions Needing Explicit Approval

Run only when the user names the exact action in the same turn:

- Rewrite History: `git commit --amend`, `git rebase`, `git reset`, `git cherry-pick`
- Discard Work: `git reset --hard`, `git checkout .`, `git restore .`, `git clean -f`, `git stash drop`, `git branch -D`
- Publish: `git push`, `git push --force`, `git tag`, `gh pr create`
- Sweep or Bypass: `git add -A`, `git add .`, any command with `--no-verify`





### {[Claude:Skill] Usage}

To commit, invoke the `commit-sense` skill via the `Skill` tool.
Never devise your own commit message format, nor run `git commit` outside it.

### {[Grok:skill] Usage}

To commit, read the `SKILL.md` of the `commit-sense` skill with `read_file`, and follow it.

### {[Hermes:skill_view] Usage}

To commit, load the `commit-sense` skill with `skill_view`.
Never devise your own commit message format, nor run `git commit` outside it.





### {description}

Sets the Git working terms and the actions that need explicit approval, so edits stay in the workspace beside the user.

### {when_to_use}

Trigger on any work in a Git repository: editing files, indexing, committing, branching, stashing, or running `git` commands. Not for writing the commit message itself (use `commit-sense`).



































