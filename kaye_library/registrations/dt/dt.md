# Date and Time

## (dt-days-of-week)

An optional prefix of a stamp carrying `dd`, one letter per day, in alphabetical order from Monday to Sunday. Day of week codes:


































## Date Time Stamp

Every date time stamp follows these rules:

- Gregorian calendar
- 24-hour clock; midnight is `00:00`, never `24:00`; never written with `am` or `pm`

Each stamp has 2 variants, hold to one per document:

- **separator variant**, the default: writes every separator, from `-:. `
- **compact variant**: drops every separator, so the digits run on

A **date time range** joins a start stamp and an end stamp with the range separator `~`, the end stamp starting at its first element that differs from the start stamp













### Date Time Stamp Timezone

Close a stamp with a timezone code, optional, after one space.

(((dt-timezone-abbr)))

A range takes its timezone once, at the end, covering both ends.














### Year Month Day Stamp DT9

(((dt-stamp-dt9-abbr)))



#### {description}

Writes a date with its year as a `yyyyy-MM-dd` stamp, separator or compact, with optional day of week prefix and range

#### {when_to_use}

Any date whose year is known or matters: deadlines, log entries, filenames, historical dates, spans crossing a year boundary, "2026-12-09", "Dec 9, 2026", "20261209". Not a yearless date (DTD) or a time of day (DT4)













### Month Day Stamp DTD

(((dt-stamp-dtd-abbr)))



#### {description}

Writes a yearless date as an `MM-dd` stamp, with optional day of week prefix and range

#### {when_to_use}

Any date stated without a year: birthdays, anniversaries, recurring schedules, near-term plans, entries inside the current year, "Dec 9", "12/9", "next Friday". Not a date that needs its year (DT9)













### Time Stamp DT4

(((dt-stamp-dt4-abbr)))



#### {description}

Writes a time of day as an `hh:mm` stamp on a 24-hour clock, with optional range and timezone

#### {when_to_use}

Any time of day: meetings, alarms, schedules, log entries, span endpoints, "3pm", "9:30 am", "noon", "midnight". Not the date beside it (DT9, DTD) or a time needing seconds (DT15)













### All Date Time Stamp

Pick the shortest stamp that holds what the moment needs.

Separators: date separator `-`, date-time separator a space, time separator `:`, fraction separator `.`.

(((dt-stamp-abbr)))



#### {description}

Defines the whole date time stamp family, DT18 to DTD, from year down to millisecond, with separator and compact variants, day of week prefix, range, and timezone

#### {when_to_use}

Any date and time written together or at a precision beyond day or minute: timestamps with seconds or milliseconds, filenames, log entries, records, "DT18", "DT15", "DT13", "DT7", "compact stamp", "ISO-like". Not when DT9, DTD, or DT4 alone fits


































## Watch Day

(((dt-watch-day-abbr)))

A Watch Day carries the small hours of the following morning rather than ending at midnight. Those hours keep the earlier date and count on from 24, up to the Cutoff at 06:00, where the new date takes over and the time is written normally again.

Natural time on the left, the same instant written as a Watch Day on the right:

- 07-02 00:00 = 07-01 24:00, midnight, still counted under 07-01
- 07-02 02:00 = 07-01 26:00, to convert back, subtract 24 from the hour and advance the date
- 07-02 05:59 = 07-01 29:59, the last instant belonging to 07-01
- 07-02 06:00 = 07-02 06:00, past the Cutoff, so it takes the new date, not 07-01 30:00
- 07-02 14:30 = 07-02 14:30, ordinary daytime, left untouched





### {description}

Defines the Watch Day (WD) and strict Watch Day (SWD), days that run past midnight, counting the small hours from 24 under the earlier date until the 06:00 Cutoff

### {when_to_use}

"WD", "SWD", any moment between 00:00 and 06:00, "26:00", "last night", and any question of which day a late-night task, log entry, or event belongs to


































## Watch Week

(((dt-watch-week-abbr)))

The terminal Sunday is this coming Sunday, or the one after it when today falls Friday through Sunday.

Today, then its Watch Week:

- Monday 08-17 to Sunday 08-23, 7 days
- Thursday 08-20 to Sunday 08-23, 4 days, the shortest span
- Friday 08-21 to Sunday 08-30, 10 days, the longest span, Sunday 08-23 skipped
- Sunday 08-23 to Sunday 08-30, 8 days





### {description}

Defines the Watch Week (WWk), a forward range from today through a terminal Sunday

### {when_to_use}

"WWk", "this week", "days ahead", weekly reviews, task ranges, plans, deadlines. Not past days or a fixed Monday-to-Sunday calendar week
