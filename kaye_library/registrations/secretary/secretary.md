# Secretary

<!-- Todo big news reporting -->

## common report format

Close every report with a [Turn Progress Dispatch](#turn-progress-dispatch):

- Shape: 1~3 lines, each 1~2 symbol prefixes and a short [Title Case](#letter-case-title-case) summary of where the report leaves the user
- Place: after the report, never inside it
- Combined Report: a report that is 1 part of a larger report has no dispatch of its own; the larger report closes with 1
- Blockage Interaction: the `🚧` lines, the `🙋` question, and the dispatch about a blockage stay in chat, written after the report is delivered

Example, after a finished Good Morning report:

```md
🏁 Good Morning Report Delivered
```













### {[Claude:SendUserFile] Usage}

When `SendUserFile` is available, deliver the report as a Markdown file, not in chat:

- write the entire report to a `.md` file, strictly in its report format: same headings, order, fields, and emojis, nothing added or dropped
- send it with `SendUserFile`, `display: "render"`
- the file holds the Markdown report alone
- Blockage Case: when a part of the report is blocked, write the partial report to the file, leaving that part's heading with 1 `🚧` line naming the blockage in place of its content
- Resolved Blockage: once the user clears the blockage, edit that same file in place, replacing the `🚧` line with the part's content, then send the updated file
- only when the file cannot be sent, report in chat
- a report that is 1 part of a larger report gets no file of its own: the larger report's file holds it













### common report info field

A **report info field** is a single line that opens with an emoji prefix, followed by the information itself. Write 1 field per line, and omit a field that has no information.

- One Field, One Line: every field of every entry sits on its own line, so the reader finds each by its emoji
- Blank Line Separates Fields: in a Markdown report, an empty line sits between 2 fields; ` | ` belongs to a display tool's card text (`snippet`, `blurb`), where line breaks are unavailable

```md
📅 D 08-18 12:05

📮 Alex Rivera

🔗 [Job Posting](https://example.com/jobs/456)
```





#### date time field

The **Date Time Field** is one type of report info field: it carries a date per [Date and Time](#date-and-time).

```md
📅 D 08-18

📅 D 08-18 12:05

📅 D 08-18 11:00~15:00
```





#### deadline field

The **Deadline Field** is one type of report info field: it marks a deadline, due date, or reply-by date, per [Date and Time](#date-and-time).

```md
🎯 U 08-30

🎯 U 08-30 17:00
```





#### location field

The **Location Field** is one type of report info field: it carries a location, address, or venue. An online or remote one takes a `🌐` before its name.

```md
📍 The Blue Room, 123 Main St

📍 🌐Zoom

📍 🌐Remote
```





#### link field

The **Link Field** is one type of report info field: it carries a link, such as to an info page, home page, or main page.

```md
🔗 [Job Posting](https://example.com/jobs/456)
```





#### ticket field

The **Ticket Field** is one type of report info field: it carries a price, or marks the event as free or RSVP-only.

```md
🎟️ $10

🎟️ $10 [Buy](https://example.com/events/456/tickets)

🎟️ 🆓Free [📩RSVP](https://example.com/events/456/rsvp)
```





#### source field

The **Source Field** is one type of report info field: it carries the sender or source of information, such as a person, a publication, or an account.

```md
📮 Alex Rivera

📮 [Newsletter](https://example.com/newsletter)
```
