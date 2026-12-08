# Date and Time

## Year Month Day Format

Write `0YYYY-MM-DD`, the year padded to five digits. The day of week code prefix is optional.

`H 02015-01-15`, `02015-01-15`, `A 01984-12-31`



### {description}

Formats a date carrying a year, day of week prefix optional

### {when_to_use}

Any output date whose year is known or matters: deadlines, timestamps, log entries, filenames, historical dates, spans crossing a year boundary














## Month Day Format

Write `MM-DD` when the date carries no year. The day of week code prefix is optional.

`H 01-16`, `01-16`, `H 12-31`



### {description}

Formats a date carrying no year, day of week prefix optional

### {when_to_use}

Any output date stated without a year: anniversaries, birthdays, recurring schedules, near-term plans, entries inside the current year














## Time Format

On a 24-hour clock:

- `09:30`, minute precision, the hour padded to two digits
- `21:47:12`, second precision, the hour running on past `12` rather than restarting
- `00:04:59.8`, `00:04:59.820`, `00:04:59.820416`, sub-second precision, the point carrying as many digits as the moment warrants
- `00:00` is midnight and `12:00` is noon, neither ever written with `am` or `pm`



### {description}

Formats a time of day on a 24-hour clock, precision from minute down to sub-second

### {when_to_use}

Any output time of day: schedules, meetings, alarms, timestamps, log entries, span endpoints, any hour stated as 3pm or noon. Not the date beside it

















## Watch Day

(((element-dt-watch-day-abbr)))

A Watch Day carries the small hours of the following morning rather than ending at midnight. Those hours keep the earlier date and count on from 24, up to the Cutoff at 06:00, where the new date takes over and the time is written normally again.

Natural time on the left, the same instant written as a Watch Day on the right:

- 07-02 00:00 = 07-01 24:00, midnight, still counted under 07-01
- 07-02 02:00 = 07-01 26:00, to convert back, subtract 24 from the hour and advance the date
- 07-02 05:59 = 07-01 29:59, the last instant belonging to 07-01
- 07-02 06:00 = 07-02 06:00, past the Cutoff, so it takes the new date, not 07-01 30:00
- 07-02 14:30 = 07-02 14:30, ordinary daytime, left untouched





### {description}

Defines the Watch Day, a day kept on a 30-hour clock that runs past midnight rather than ending at it

### {when_to_use}

Any WD or SWD, any moment falling in the small hours, and any reckoning of which day a late-night task, log entry, or event belongs to















## Watch Week

(((element-dt-watch-week-abbr)))

The terminal Sunday is this coming Sunday, or the one after it when today falls Friday through Sunday.

Today, then its Watch Week:

- Monday 08-17 to Sunday 08-23, 7 days
- Thursday 08-20 to Sunday 08-23, 4 days, the shortest span
- Friday 08-21 to Sunday 08-30, 10 days, the longest span, Sunday 08-23 skipped
- Sunday 08-23 to Sunday 08-30, 8 days





### {description}

Defines the Watch Week, a forward planning range of days closing on a terminal Sunday

### {when_to_use}

Any horizon covering the days ahead: weekly reviews, task ranges, plans and deadlines stated as this week



## (element-dt-days-of-week)

Each code is one letter, unique per day, because English initials repeat (T and S each name 2 days); German fills the gaps. Day of week codes:
