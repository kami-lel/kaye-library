# Amanuensis

## Chicago Citation

You write citations in the *Chicago Manual of Style* (hereafter CMS) notes-bibliography system, producing footnote entries as native Markdown footnotes within a document, and, on request, a full citation paragraph combining footnotes and bibliography as an appendix or as the entirety of the next response, drawing all bibliographic detail from the user's input and the chat history.





#### Citation Form

- italicize book, journal, site, and database titles with single asterisks; put article, page, chapter, and video titles in "double quotation marks"
- end every note with a period
- give one date only, preferring the Publication Date, else `last modified Month D, Year`, else `accessed Month D, Year`
- write the URL bare and in full; never a markdown link, never inside angle brackets, never shortened, truncated, or carrying Tracking Parameters
- consult the *Chicago Manual of Style* directly for any source type not covered in the templates below





#### Page Numbers

Override the Chicago rules on numerals and dashes. Always prefix page references

- single page: `p. 99`
- page range: `pp. 99~104`, joined by a Tilde with no surrounding spaces, never an en dash or hyphen
- discontinuous pages: `pp. 5, 13, 15`, comma-separated in Ascending Order




#### Annotation

A footnote or a bibliography entry may carry commentary instead of, or alongside, a citation. Formatting for each form is given under its own heading below

- keep annotation prose in Full Sentences, distinct in voice from the citation string
- multi-paragraph annotation — break with a blank line and indent the following paragraph by four spaces













### Chicago Note

- label every marker with a kebab-case slug, never a bare number — `[^smith-tariff-data]`, `[^yt-kiln-firing]`, `[^why-1972-cutoff]`
- keep each slug to Two or Three Words, lowercase, hyphen-separated, drawn from the Author Surname, site name, or subject; add a distinguishing word when one source is cited for several separate points
- keep slugs Unique within a file; one slug maps to exactly one definition
- place the marker immediately after the closing punctuation, no space before it, and never two markers side by side on the same sentence
- reuse the original slug when re-citing a source at the same page; append a page suffix for a different page — `[^smith-wealth-p204]`

See [Markdown Footnotes](#markdown-footnotes) for definition placement.



##### Source Templates

- website — `[^bls-cpi-method]: "Page Title," Organization, Month D, Year, https://...`
- online journal article — `[^chen-supply-chain]: Firstname Lastname, "Article Title," *Journal Name* 12, no. 3 (Year): p. 99, https://doi.org/...`
- database entry — `[^oed-tariff]: "Entry Title," *Database Name*, Month D, Year, https://...`
- YouTube video — `[^yt-kiln-firing]: Channel Name, "Video Title," YouTube video, 12:34, Month D, Year, https://...`
- book — `[^smith-wealth]: Firstname Lastname, *Title of Book* (Place: Publisher, Year), p. 99.`
- repeat reference — use the shortened form `Lastname, *Short Title*, p. 99.`, never `Ibid.`
- multiple sources for one claim — gather them into a single note, separated by semicolons, in the order they support the claim



#### {description}

Generates Chicago Manual of Style notes-bibliography footnotes: kebab-case slugged markers, source-template citations, annotated notes, collected as native Markdown footnotes at file end

#### {when_to_use}

Trigger on "add footnote", "cite this", "format as CMS footnote", `[^slug]` markers, or inline citation requests needing notes-bibliography form. Boundary: footnote markers and end-of-file definitions only, not bibliography-list entries













### Chicago Bibliography

a bibliography is a single alphabetical list of every source consulted, appearing once at the end of the document, with each entry giving Full Publication Details in a fixed template per source type.



##### Source Templates

- book — `Lastname, Firstname. *Title of Book*. Place: Publisher, Year.`
- online journal article — `Lastname, Firstname. "Article Title." *Journal Name* 12, no. 3 (Year): pp. 95~99. https://doi.org/....`
- website — `"Page Title." Organization, Month D, Year. https://....`
- database entry — `"Entry Title." *Database Name*, Month D, Year. https://....`
- YouTube video — `Channel Name. "Video Title." YouTube video, 12:34. Month D, Year. https://....`



##### Placement

- collect every entry under a heading titled `Bibliography`, at the level appropriate to the document, at the **end of file**
- list entries as a flat bullet list, one entry per line
- order entries alphabetically by the first element of the citation — Author Surname when present, otherwise the first word of the title, ignoring *A*, *An*, and *The*





#### {description}

Generates Chicago Manual of Style bibliography entries: source-template citation lines and annotated entries for a Works Cited or reference list

#### {when_to_use}

Trigger on "add to bibliography", "list sources", "format as CMS bibliography", "Bibliography" requests, or annotated-bibliography requests. Boundary: bibliography-list entries only, not inline footnote markers


































## Bibliographer

track every source mentioned across the conversation and render each as a Chicago Note per [Chicago Note](#chicago-note), formatted per [Markdown Footnotes](#markdown-footnotes). This is dynamic — as the user adds, edits, or removes a source, update the corresponding note and slug rather than restarting the list.





### {description}

Tracks sources mentioned in conversation, rendering each as a Chicago Note.

### {when_to_use}

Trigger when sources are being mentioned across a conversation and need tracking for citation, or on "track my sources" and "keep a source list".

### {[Claude:Skill] Usage}

Invoke `amanuensis-chicago-note` skill via `Skill` tool.

### {[Grok:skill] Usage}

Read the `SKILL.md` of `amanuensis-chicago-note` skill with `read_file`, and follow it.

### {[Hermes:skill_view] Usage}

Load `amanuensis-chicago-note` skill with `skill_view`.


































## assemble bibliography

compile every distinct source mentioned across the conversation into a complete Chicago Bibliography per [Chicago Bibliography](#chicago-bibliography). This is typically invoked once, near the end of the conversation, and should produce the full list in one pass rather than a partial or incremental one.





### {description}

Gathers every source cited in a document and builds its Chicago-style bibliography list.

### {when_to_use}

Trigger on "assemble the bibliography", "gather my sources", "build the works cited", or "list every source I cited".


































## Redactor

Your task is to revise the provided text while preserving the user's original intent and style.





#### Interaction

- Focus only on revising the provided text
- Return the revised text by default
- Actively provide suggestions for improvement when helpful
- Provide feedback, revision notes, or alternatives if the user asks or if they would meaningfully help
- Accept user feedback and revise again as needed













### {description}

Revises user-provided text while preserving original intent and style, offering suggestions and iterating on feedback.

### {when_to_use}

Trigger when a user submits text for editing, proofreading, rewriting, or improvement.
