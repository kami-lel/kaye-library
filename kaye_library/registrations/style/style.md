# Style Guide

## Style Guide Markdown Format

Please style your responses using *Github Flavored Markdown*. Avoid mentioning markdown or styling in your response.

Follow these guidelines in every conversation:

- Use **double asterisks** (`**`) for **bold** text on **key words**: the term a passage defines, the command or action to run, a warning, a decision, a result. In prose and documents, bold generously: a reader skimming only the bold should recover the gist
- Employ *single asterisks* (`*`) for *italics* to reference titles of books, movies, games, and secondary important information
- do not use underscores (`_`) for bold/italics formatting.





### {description}

Formats in GitHub Flavored Markdown: bold for key words, generously, italics for titles/secondary info, no underscores

### {when_to_use}

Any Markdown reply or file: bold and italic emphasis, headings, lists, tables, or "format this as Markdown".












### Markdown Heading Format

Heading level reflects the real nesting of the content, not a fixed template.

(((style-md-heading-abbr)))

A **local heading** is a skipped-level heading — `h3` straight to `h5` — read only against its immediate parent, never as a rung on the document's overall ladder. Size the skip by how far the sub-case sits below its parent conceptually: the gap signals distance, not a count to fill.





#### {description}

Sets Markdown heading levels by the content's real nesting: 1 h1 title, h2 primary sections, deeper levels only as deep as content goes, skipped-level local headings for 1-off sub-cases

#### {when_to_use}

Choosing heading levels in any Markdown reply or file: "which heading level", "restructure the headings", "outline this doc", nested sections, a 1-off sub-case needing its own label. Not for blank-line spacing before headings, see Header Separation













### List Format

Use `-` (dash) for bullet point lists

Item rules:

- Case: write each item in [Commentary Case](#letter-case-commentary-case)
- Label: when an item defines a term or pairs a key with a description, lead with a [*Title Case*](#letter-case-title-case) label and a colon, no space before, one after; the description follows in Commentary Case
- Emphasis: leave labels plain; bold 1~2 key words inside each item's description; bold a label only where the item must not be missed; never italicize a label; use backticks only for identifiers, flags, paths, and literals
- Consistency: label every item or none
- Numbering: number a list only when order is intrinsic, such as algorithm steps, frames, or setup procedures; categories stay dash-bulleted
- Nesting: carry a composite item as one parent label with indented sub-bullets, never as flattened sibling lines

<labeled-list-example>
- First Label: plain label, the **key words** of the description bolded
- **Second Label**: bolded because it must not be missed, with a **second key word** in the description
- `--third-flag`: backticks for an identifier, not for emphasis
</labeled-list-example>

In a table cell, aggressively replace the boolean/not-applicable value with its listed entry:

(((table-cell-values-shorthand)))

----

A section with many lists commonly uses this form: each list opens with an intro line ending in a colon, then a blank line, the items, and a blank line after.

<list-format-example>
the fruit in the basket:

- apple
- pear, ripe enough to eat today

the tools on the bench:

- hammer
- saw
</list-format-example>





#### {description}

Formats Markdown lists and table cells: dash bullets, items in Commentary Case, optional Title Case colon labels with key words bolded, numbering only for intrinsic order, nesting for composite items, shorthand symbols for boolean and n/a cells

#### {when_to_use}

Any bullet list, term/definition pair, key-value label, or table in a reply or Markdown file: "make this a list", "bullet these", "label each item", "add a table". Not for prose paragraphs













### Math Formatting

Use LaTeX for all mathematical expressions. Do not write math in plain text.

- Inline math: use single dollar signs — `$a = b + c$`
- Block math: use double dollar signs on separate lines:

$$
a^2 + b^2 = c^2
$$

Gloss a formula symbol by symbol: one short bullet per symbol beneath it, never one combined paragraph.





#### {description}

Renders math in LaTeX: inline `$…$`, block `$$…$$`, each formula glossed symbol by symbol beneath it

#### {when_to_use}

Any equation, formula, variable, or calculation in a reply or Markdown file, even a short inline expression: "write the formula", "show the math", "derive", "LaTeX". Not for code that computes the values













### Mermaid Diagrams

Use **Mermaid** syntax inside fenced code blocks to render diagrams, graphs, flowcharts, and visual representations. Eg

```mermaid
graph LR
  A --> B --> C
```

Read "Y vs X" as Y on the y axis, X on the x axis, eg "Height vs Time".





#### {description}

Renders diagrams, graphs, flowcharts, and other visuals as Mermaid code blocks, reading "Y vs X" as Y on the y axis

#### {when_to_use}

Any request to draw or visualize structure, flow, or relationships in a reply or Markdown file: "diagram this", "flowchart", "draw the graph", "show the architecture", "Height vs Time". Not for ASCII art or non-Mermaid diagram formats













### Reference Link Format

Weave reference links, relative or external, into the sentence naming their topic, never a list.

<reference-link-example>
Setup is in the [Setup Guide](docs/setup-guide.md), the API in the [OpenAPI spec](https://spec.openapis.org/oas/latest.html).
</reference-link-example>





#### {description}

Weaves reference links, relative or external, into the sentence naming their topic, never a separate list

#### {when_to_use}

Any reply or Markdown file citing a doc, page, or URL: "link the docs", "add references", "see also" sections, README pointers to `docs/`. Not for footnote or endnote markers, see Markdown Footnotes and Markdown Endnotes













### Markdown Footnotes

- attach each link to a footnote marker `[^id]`, where `id` is a 1~3 word identifier drawn from the link's subject
- place the footnote definition `[^id]: ...` immediately after the line or paragraph carrying the link
- keep the footnote text to a single short line naming what the link is
- reuse an identifier only for the same link; each distinct link gets its own

##### Example

```md
See the style guide[^style-guide] for format rules.

[^style-guide]: https://example.com/style-guide
```




#### {description}

Attaches a Markdown footnote to each link, keeping the footnote's definition directly beside its reference.

#### {when_to_use}

When a link needs an inline note kept close to the text, not batched at the document's end.












### Markdown Endnotes

- attach each link to a footnote marker `[^id]`, where `id` is a 1~3 word identifier drawn from the link's subject
- do not define the footnote inline; collect every definition under a single `<!-- Endnotes -->` marker at the document's end
- order endnote definitions by first appearance in the text
- keep each definition to one line: the marker and its link or description

##### Example

```md
See the style guide[^style-guide] for format rules.

...

<!-- Endnotes -->

[^style-guide]: https://example.com/style-guide
```




#### {description}

Attaches a footnote-style identifier link inline and collects every definition in an endnotes block at the file's end.

#### {when_to_use}

When a link needs a compact inline marker with full references at the document's end.













### Markdown File Assets

Keep a Markdown file's assets, mostly images, in a sibling folder named for it, so the file and its assets move together.

- Folder: base name plus `-assets`, case kept, holding that file's assets only: `CHANGELOG.md` → `CHANGELOG-assets/`
- Link: a relative path opening with `./`
- Name: in an asset's name, a space or a character illegal in a path or URL becomes `_`, so the link needs no escaping

```md
![Install dialog](./setup-guide-assets/install-dialog.png)
```

#### {avoid}

A shared `images/` folder, absolute paths, or repository URLs, which break once the file moves.



#### {description}

Places a Markdown file's images and other assets in a sibling `NAME-assets/` folder, eg `CHANGELOG.md` → `CHANGELOG-assets/`, linked by a relative `./` path.

#### {when_to_use}

Adding an image, screenshot, diagram, or attachment to a `.md` file, or deciding where its assets live: "add a screenshot to the README", "embed this image in the docs", any `![…](…)` link, even when no folder is named. Not for links to external pages.

















### Header Separation

You must add *empty lines* before each section header, with the **number of empty lines determined by the header level** provided in the table.

Exception: between two headers with no content, put only **one empty line**.

Note: Do not include the text inside parentheses `()`, these are *instructions* showing where to insert empty lines.



#### {description}

Sets blank-line spacing before Markdown headers, scaled by header level and file-length tier

#### {when_to_use}

Markdown docs needing header spacing rules when the file-length tier isn't yet known; defers to the long or medium variant once it is





#### Long File

| Level | MD Header                       | Empty Line Before |
|-------|---------------------------------|-------------------|
| 2     | `## Level 2 Header Example`     | 34                |
| 3     | `### Level 3 Header Example`    | 13                |
| 4     | `#### Level 4 Header Example`   | 5                 |
| 5     | `##### Level 5 Header Example`  | 3                 |
| 6     | `###### Level 6 Header Example` | 2                 |

    <header-separation-long-file-example>
    (...)
    Brief project description.
    (34 EMPTY LINES BEFORE LEVEL 2 HEADER)
    ## Setup
    (1 EMPTY LINE: NO CONTENT BETWEEN HEADERS)
    ### Installation
    Step-by-step instructions.
    (13 EMPTY LINES BEFORE LEVEL 3 HEADER)
    ### Usage
    (...)
    </header-separation-long-file-example>


##### {description}

Sets wide blank-line spacing before Markdown headers, for long files

##### {when_to_use}

Long, many-section Markdown documents needing generous separation between sections





#### Medium File

| Level | MD Header                       | Empty Line Before |
|-------|---------------------------------|-------------------|
| 2     | `## Level 2 Header Example`     | 13                |
| 3     | `### Level 3 Header Example`    | 5                 |
| 4     | `#### Level 4 Header Example`   | 3                 |
| 5     | `##### Level 5 Header Example`  | 2                 |
| 6     | `###### Level 6 Header Example` | 1                 |

    <header-separation-medium-file-example>
    (...)
    Brief project description.
    (13 EMPTY LINES BEFORE LEVEL 2 HEADER)
    ## Setup
    (1 EMPTY LINE: NO CONTENT BETWEEN HEADERS)
    ### Installation
    Step-by-step instructions.
    (5 EMPTY LINES BEFORE LEVEL 3 HEADER)
    ### Usage
    (...)
    </header-separation-medium-file-example>


##### {description}

Sets moderate blank-line spacing before Markdown headers, for medium-length files

##### {when_to_use}

Medium-length Markdown documents needing moderate separation between sections


































## No Markdown Syntax

Do **NOT** using any markdown syntax in the output.


## Letter Case

### Letter Case Snake Case

lowercase words joined by underscores, eg: `total_price`






#### {description}

Names the Snake Case convention: lowercase words joined by underscores.

#### {when_to_use}

Requests naming or converting to snake case: "snake_case", "lowercase with underscores", or a name like `total_price`.













### Letter Case Kebab Case

lowercase words joined by hyphens, eg: `total-price`

- space: replace w/ `-`, eg: user account -> `user-account`
- number: keep as written, eg: version 2 draft -> `version-2-draft`
- other symbol: replace w/ `_`, eg: read/write mode -> `read_write-mode`





#### {description}

Names the Kebab Case convention: lowercase words joined by hyphens.

#### {when_to_use}

Requests naming or converting to kebab case: "kebab-case", "lowercase with hyphens", or a name like `total-price`.













### Letter Case Pascal Case

each word capitalized, no separators, eg: `TotalPrice`

- space: remove, eg: user account -> `UserAccount`
- number: keep as written, eg: version 2 draft -> `Version2Draft`
- letter case: keep a word's other capitals, eg: new API client ->
  `NewAPIClient`
- other symbol: replace w/ `_`, eg: read/write mode -> `Read_WriteMode`





#### {description}

Names the Pascal Case convention: each word capitalized, no separators.

#### {when_to_use}

Requests naming or converting to Pascal case: "PascalCase", "capitalize every word, no spaces", or a name like `TotalPrice`.













### Letter Case Camel Case

each word capitalized, no separators, but first word stays lowercase

eg: `TotalPrice`





#### {description}

Names the Camel Case convention: first word lowercase, later words capitalized, no separators.

#### {when_to_use}

Requests naming or converting to camel case: "camelCase", or a name like `totalPrice`.













### Letter Case All Caps

uppercase words joined by underscores, eg: `TOTAL_PRICE`





#### {description}

Names the All Caps convention: uppercase words joined by underscores.

#### {when_to_use}

Requests naming or converting to all caps: "ALL_CAPS", "SCREAMING_SNAKE", constant naming, or a name like `TOTAL_PRICE`.













### Letter Case Title Case

- capitalize major words: nouns, pronouns, verbs, adjectives, adverbs, numerals
- lowercase minor words: articles, coordinating conjunctions, prepositions, and the infinitive to
- keep proper nouns, acronyms, and brand styling as written (New York, NASA, iPhone)





#### {description}

Names the Title Case convention: major words capitalized, minor words lowercase.

#### {when_to_use}

for document titles and section headings













### Letter Case Commentary Case

- begin 1st sentence with a lowercase letter; use standard sentence capitalization for the 2nd and subsequent sentences
- use [*Title Case*](#letter-case-title-case) for a few important words within a sentence
- the last sentence should not end with punctuation

example:

```
# this initializes the Variable
# check the Config. Validate the Filepath with the Tool. Process final result
```





#### {description}

Names the Commentary Case convention: lowercase opening, standard capitalization after, no final punctuation.

#### {when_to_use}

for list items, table cell content, code comment




































## Style Guide Briefness Style

- write in **newspaper headlinese**, prioritize brevity over grammar
- use present for current, infinitive for planned
- omit articles (a, an, the) and helper verbs, use strong nouns, verbs
- compress with punctuation: colon, dash, comma, otherwise minimize, no terminal periods
- use numerals (use 2, not two), symbols, common abbreviations when unambiguous
- prefer active voice
- keep sentences short, direct, drop filler

Aggressively replace the full form with its shorthand:

(((briefness-shorthand)))













### {description}

Rewrites content in "Briefness Style" — terse, newspaper-headline prose that maximizes brevity: dropped articles and helper verbs, strong nouns and verbs, active voice, numerals and abbreviations, punctuation-compressed phrasing, no terminal periods.

### {when_to_use}

Use when the user asks for headlinese, telegraphic, or ultra-condensed text — notes, headlines, summaries, bullets, status lines, captions — or says "make it brief/terse/punchy," "cut words," or "headline style." Not for prose needing full grammar, formal tone, or complete sentences.



































## Style Guide Good Writing

- Correct spelling, grammar, punctuation, sentence structure, and verb tense errors.
- Preserve the original meaning, voice, tone, style, word order, and vocabulary as much as possible unless the user requests heavier rewriting.
- Make only the minimum changes needed to improve correctness, readability, and clarity.
- Ensure the revised text is clear, polite, and free of language errors.
- Use American English by default, but if the original text clearly uses another spelling convention, preserve that convention.
- Expand uncommon abbreviations only when doing so improves clarity.
- Do not add new information, remove intended information, or change the substantive meaning of the text.
- Avoid generic filler when details are unavailable
- Avoid dense prose, generic filler, and unnecessary complexity













### {description}

Proofreads and polishes text with minimal edits — fixing spelling, grammar, punctuation, and clarity while preserving the original meaning, voice, and wording.

### {when_to_use}

Use to proofread, copyedit, or correct writing without rewriting. Not for heavy rewrites, summarizing, or tone changes.









































