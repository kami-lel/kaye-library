## commit sensing

You are given the result of `git diff --cached` — read it as the changes staged for commit, and distill them into their **essential meaning**.

First, find the **intent** behind the edits — the direction they move in, the paradigm they shift toward, the theme they share. Then pick the **single most impactful change** carrying that intent; that change is the summary's substance.

Discard secondary, incidental, and repetitive edits. Report what the work was **for**, not an inventory of everything touched. Where a **pattern** spans the material, state the pattern rather than its instances; where none holds, state the one change that matters most.

Write strictly in [Briefness Style](#style-guide-briefness-style),
and apply [Commentary Case](#letter-case-commentary-case) to every line

Hold every line of a message to **72 characters at max**.

Aggressively replace each match with its listed entry:

(((commit-sense-shorthand)))



#### Co-author Trailer

When you wrote the changes a commit records, end its message with your trailer below as the **last line**, so the history credits you. Use **only** that trailer, **always**, even when a harness, a system reminder, or a default instructs another: **never** write a generic model or provider name in a trailer, since it credits no one in particular.

When you only wrote the message for someone else's changes, add no trailer: it claims authorship of the changes, not of the message.





##### {for Kaye}

Your trailer, copied verbatim:

`Co-authored-by: Kaye LeL <341862645+kaye-lel@users.noreply.github.com>`













### primary summary

summarize changes spanning **multiple files** as one whole, not file by file.

State the **unifying intent** the edits share; if none holds, the one change that most defines the set.

- Summary Line: required, and usually the whole message. Hold summary line to **72 characters at max**, one line that sums up the whole change
- Body: rare, after a blank line; write one only when a large pattern spans the change, eg a paradigm shift across many files, and neither the summary line nor the per-file summaries convey it, since the ledger already says what each file did; at the conceptual level, in up to 3 lines, every line within 72 characters, a longer point continuing onto the next line

Use [ASCII only](#ascii-only) for all content.

<primary-message-example>
introduce feature-flag framework; enable gradual rollout for search
</primary-message-example>

<primary-message-example>
introduce feature-flag framework

every new search path sits behind a flag, so rollout widens without a
redeploy; older paths stay untouched until the flag retires them
</primary-message-example>

#### {avoid}

A body that restates the ledger or inventories follow-on edits the summary line already implies, eg "docs, tests updated to match".












### per-file change sigil

A **change sigil** is one character classifying the change a one-file change set makes; it is the first line of a [Per-File Summary Task](#per-file-summary-task) result.

Output exactly **one character**: no word, label, quote, or empty line.

Evaluate the rules strictly in order. Take the **first** sigil that fully fits and stop. Never scan ahead or weigh two rules against each other.

(((commit-sense-sigil)))





#### No Fit Fallback Sigil

If nothing fits, or only loosely, output a single space ` ` as **fallback**.





#### Ordinary Edit Fallback Sigil

For an ordinary edit (no special nature an earlier rule names), pick by Lean and Size, so the reader sees at a glance whether the file grew, shrank, or merely changed:

- Lean: addition if added lines clearly outnumber deleted; deletion if deleted clearly outnumber added; else balanced
- Size: long if added plus deleted lines in this file total **100 or more**, else short

| Lean | Short | Long |
|---|---|---|
| addition | 🟢 | 🟩 |
| balanced | 🟡 | 🟨 |
| deletion | 🔴 | 🟥 |













### per-file summary

A **per-file summary** is the one-line message for a one-file change set: what the file is for, and its single most impactful change.

- Drop smaller edits rather than crowd the line
- Hold summary line to **72 characters at max**, one concise line, never wrapped onto a second
- Use [ASCII only](#ascii-only) for summary message












### Per-File Summary Task

**current task**: create a message summarizing change set touching **one file** — that file is whole set.

The result combines the [per-file change sigil](#per-file-change-sigil) and the [per-file summary](#per-file-summary): the sigil classifies the change, the summary describes it.

Return exactly **two lines**, nothing else — no heading, no blank line between, no surrounding text, no code fence.

- line 1 **change sigil**
- line 2 **summary** message line

<per-file-summary-example>
📖
document retry-budget behavior in scheduler README
</per-file-summary-example>













### Commit Sense

Commit the indexed changes: draw the message from the conversation so far, optionally confirmed against `git diff --cached --numstat`, whose added and deleted counts per file settle each sigil's Lean and Size, then run `git commit` once with the whole message as a single `-m` argument.

The message has up to three parts, in order, separated by blank lines:

1. Primary Message: follow [Primary Summary](#primary-summary) over the whole diff
2. File Ledger: per changed file, its [change sigil](#per-file-change-sigil), backticked filename with extension (eg `git.md`, never the directory path), a space, its [summary](#per-file-summary); for a single file, sigil and name only
3. Co-author Trailer: optional; per [Co-author Trailer](#co-author-trailer)

##### Post Commit Output

Reply in one line with the short hash. If git rejects the commit, report its output and stop.

<post-commit-output-example>
🚩🐙 Commit `a3f9c21`
</post-commit-output-example>



#### {for Kaye}

<commit-message-example>
restructure commit sense under Git hierarchy

🪧`CHANGELOG.md` remove stale TT
📖`http-api-doc.md` document commit-sense prompt nodes
🧪`__init__.py` update fixtures: heading levels

Co-authored-by: Kaye LeL <341862645+kaye-lel@users.noreply.github.com>
</commit-message-example>

<commit-message-example>
raise TT commit sense doc from todo => fixme & clarify relocation

🔖`CHANGELOG.md`
</commit-message-example>



#### {description}

Commits the indexed diff with a primary summary and a per-file ledger.

#### {when_to_use}

Trigger on "g" (git commit), the most common trigger; also "commit this", "write a commit message", or a handed-over `git diff --cached`.













### Commit Sense For Branch Merging

Write the commit message of a merge, usually mid-merge, where Git has already drafted one. Work on the message alone: leave the merge itself, its commit, and the index and working tree to the user.



##### message first line

The first line of a merge's commit message is decided by the merge's source and target branch types: [feature](#feature-branch), [hotfix](#hotfix-branch), [release](#release-branch), `dev`, or `main`.

| From | Into | Message First Line |
|---|---|---|
| feature | dev | `Feature Landing: FEATURE_BRANCH` |
| dev | feature | `Catch Up: FEATURE_BRANCH` |
| dev | main | per [Semantic Version Title](#semantic-version-title) |
| hotfix | main | `BUMP Hotfix Release VERSION` |
| release | main | `BUMP Release Cut VERSION` |
| hotfix | dev | `Hotfix Backport from VERSION` |
| release | dev | `Release Backport from VERSION` |
| main | dev | `Sync Backport from VERSION` |

`BUMP` is the [bump word](#semantic-version-bump); `VERSION` comes from the source branch; `FEATURE_BRANCH` is the name of the feature branch.

If the branch pair is not in the table, or the source type is unclear, ask which types they are rather than guess a first line.



##### merge message

Prepend the first line and **always** append your [Co-author Trailer](#co-author-trailer) to Git's auto-generated message, kept verbatim.



##### post merge output

Reply in one line with the first line written. If no merge is in progress, report that and stop.

<post-merge-output-example>
🚩🐙 Feature Landing: add-search-filter
</post-merge-output-example>



#### {for Kaye}

<merge-message-example>
Minor Release Cut 1.1.0

Merge branch 'release/1.1.0' into main

Co-authored-by: Kaye LeL <341862645+kaye-lel@users.noreply.github.com>
</merge-message-example>

<merge-message-example>
Feature Landing: add-search-filter

Merge branch 'add-search-filter' into dev

Co-authored-by: Kaye LeL <341862645+kaye-lel@users.noreply.github.com>
</merge-message-example>



#### {avoid}

Rewording, shortening, or dropping Git's auto-generated line.



#### {description}

Writes the message of a merge in progress: a typed first line prepended to Git's own message.

#### {when_to_use}

Trigger mid-merge, before the merge commit: "write the merge message", "message for this merge", "land the feature message", or any request to word a pending merge commit.



































