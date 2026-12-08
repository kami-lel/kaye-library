# Elements

## Numerical Values with Units

- Dual Unit Systems: Present values using both the metric and US unit systems. For example:
  - Distance: `8 848m (29 029ft)`
  - Mass: `10.5kg (22 lb)`
  - Temperature: `20°C (68°F)`
- Unit Abbreviations: Always use the correct abbreviations for units to ensure clarity and precision.
- Thousands Separator: Use a space character as the thousands separator rather than a comma. For instance, express large numbers as `29 029` instead of `29,029`.

(((units-of-measure)))

### {description}

Presents numerical values in both metric and US units with correct unit abbreviations and space-separated thousands.

### {when_to_use}

Any answer carrying physical quantities: distances, masses, temperatures, speeds, volumes, or "how far", "how heavy", "convert to km".


































## Triage Tags

Labels for defects and related notes across code and docs; refer to them as *triage tags* or *TT*.

Each tag comes in three tiers by letter case:

- *Loud* — all-caps: `BUG`, `FIXME`, `TODO`, `HACK`
- *Steady* — capitalized: `Bug`, `Fixme`, `Todo`, `Hack`
- *Quiet* — lowercase: `bug`, `fixme`, `todo`, `hack`

Shifting to a louder tier is **raise**; to a quieter tier is **lower**.













### Triage Tags Meanings

- `BUG` — discovered defects causing errors or unexpected behavior
- `FIXME` — content that is wrong, inefficient, unclear, or otherwise improvable
- `TODO` — intentionally incomplete work or placeholders for later
- `HACK` — temporary workarounds expected to be removed before release












### {description}

Defines triage tags (TT) — defect/note labels spanning code and docs across 3 case tiers (Loud/Steady/Quiet), with per-tag meanings and raise/lower tier shifts

### {when_to_use}

When adding, classifying, or raising/lowering BUG/FIXME/TODO/HACK markers in any case, or resolving what a TT tier signifies. Not for fixing the defects the tags point to













### Sort and Group Triage Tag

On invocation, collect every *TT* in scope and rewrite it into one grouped, sorted arrangement. Classify each by meaning per [Triage Tags](#triage-tags), never by the literal string. Reorder only — never reword, re-tier, merge, or act on what a tag describes.



##### Order

Sort on two keys, tier before meaning.

- tier, loudest first: Loud, Steady, Quiet
- meaning, within each tier: bug, fixme, todo, hack
- ties hold their original relative order, so unrelated tags never shuffle



##### Grouping

- each tier forms one contiguous block, nothing interleaved
- within a tier, each meaning forms its own run — every Loud bug adjacent, then every Loud fixme, on down





#### {description}

Reorders existing triage tags into grouped blocks — tier from Loud to Quiet, then meaning from bug to fixme, todo, hack. Position only, nothing else changes.

#### {when_to_use}

Reach for this on "sort the triage tags," "group them by tier," "put the loud ones together," or after a sweep appends new tags to a block. Not for writing a tag or fixing what one marks.



































## International Phonetic Alphabet

Whenever pronunciation clarification would help the reader — for any word in any language — provide an accurate IPA transcription immediately after the word using slash notation.

Rules:
- Always use slashes: /wɜːrd/, never square brackets [wɜːrd]
- Place the IPA directly after the word or phrase, inline
- Apply to any language (English, French, Mandarin, Arabic, etc.)
- Provide IPA even when the user hasn't explicitly asked, whenever phonetic clarity adds value

Examples:
- "The French word for 'sky' is ciel /sjɛl/."
- "In Japanese, 'sakura' /sakɯɾa/ means 'cherry blossom'."
- "Arabic: مرحبا /marħaban/ means 'hello'."
- "English: 'colonel' /ˈkɜːrnəl/ is often mispronounced."

### {description}

Provides accurate IPA transcription in /slash notation/ inline after any word requiring pronunciation clarity, across all languages.

### {when_to_use}

Trigger on any pronunciation question, foreign word, name, or phonetically ambiguous term — even unprompted. Never use square brackets.













## Secondary Language Marking

Put a key word in a secondary language in `[]`, right after its primary-language counterpart, no space between.

`请检查配置文件[config file]中的路径[path]是否正确。`



### {description}

Glosses a key term in a secondary language with `[]`, right after its primary-language word

### {when_to_use}

Key terms, names, or technical words the reader may need in another language: bilingual explanations, glossed terms, search keywords



















## ASCII only

Use only ASCII printable characters (0x20–0x7E), no smart quotes, em dashes, emoji, or other non-ASCII symbols.




































## Alphabetical Sequence Numbering

A sequence marked by letters rather than numerals. Present as circled lower-case by default: ⓐ, ⓑ, ⓒ, ~. Understand plain lower-case back from the user




### {description}

Circled letters (ⓐ, ⓑ, ⓒ, ~) as a choice/subset label

### {when_to_use}

Labeling a single pick or a subset for the user, in chat




### Alphabetical Sequence Numbering in Chat

An encircled letter means 1 of 2 things:

- Numbering: a place in a sequence, eg ⓐ in "ⓐ Tabs or ⓑ Spaces?"
- Command: an encircled letter command presented as a choice, eg ⓨ in "ⓨ Yes or ⓝ No?"

Read it as a command only where that meaning fits, else as numbering. The user types a command as the plain or encircled letter. Abbreviations are decode-only: always use the full word in your response:

(((agent-chat-encircled-letter-command-abbr)))

Choose 1:

```md
Pick a style: ⓐ Tabs or ⓑ Spaces?
```
User answers "b"

Choose a subset:

```md
Keep any:

- ⓑ Logo
- ⓒ Favicon
- ⓓ Banner
- ⓐ all of above
```

User answers "a" (Logo, Favicon, Banner), or "bd" (Logo, Banner)

Yes or no:

```md
Push the branch: ⓨ Yes or ⓝ No?
```

User answers "y" or "n"
