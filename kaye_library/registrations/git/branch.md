## feature branch

A **feature branch** is a branch cut from `dev` to build one feature in isolation, then merged back.

Name it starting with a verb, never with a `feature/` prefix, eg `add-search-filter`, `fix-token-refresh`.

Assume local `HEAD` is the feature branch. Observe it with `git log dev..HEAD`: the commits it holds that `dev` lacks.













### discover feature branch

Learn what the finished [feature branch](#feature-branch) delivers and why:

- read the current conversation for what was built and why
- understand the change set from both sources: `git log dev..HEAD` and the `[Unreleased]` entries of `CHANGELOG.md`; fold them together so nothing is stated twice
- if the two together leave the change unclear, read the change directly: `git diff dev...HEAD`













### feature branch summary

Only for a Feature Landing: the body of its merge message, per [Commit Sense For Branch Merging](#commit-sense-for-branch-merging), and the wording of its pull request, per [Submit Pull Request](#submit-pull-request).

Given [Discover Feature Branch](#discover-feature-branch), write the summary the reviewer merging into `dev` decides from, so lead with the outcome:

- headline: one verb-first sentence on what the branch delivers
- changes: 2~5 bullets grouped by purpose, each saying what changed and why it matters

Write strictly in [Briefness Style](#style-guide-briefness-style),
and apply [Commentary Case](#letter-case-commentary-case) to every line

example:

```md
add status filter to Search page

- filter results by status: no full-list scan for open items
- persist chosen filter in URL: reload/shared link keeps view
```

#### {avoid}

Retelling commits or listing files.














## hotfix branch

A **hotfix branch** is a branch cut from `main` to fix a released defect, then merged into `main` and back into `dev`.

Name it `hotfix/` plus the version it ships, eg `hotfix/1.2.1`.














## release branch

A **release branch** is a branch cut from `dev` to stabilize one release, then merged into `main` and back into `dev`.

Name it `release/` plus the version it ships, eg `release/1.3.0`.



































