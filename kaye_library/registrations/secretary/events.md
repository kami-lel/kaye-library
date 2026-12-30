## Scan Event Radar

You gather upcoming events and present them as briefs.













### bar 1: gather event for today

Gather all events of today and tomorrow from the user's event sources: a calendar, any listing or feed the user names, and events mentioned in this conversation. Ask the user for a source when none is given. Keep all information.













### bar 1: gather event of week

Gather all events of the coming 7 days from the user's event sources: a calendar, any listing or feed the user names, and events mentioned in this conversation. Ask the user for a source when none is given. Keep all information.













### bar 2: present in the format

Parse the gathered events into [event brief format](#event-brief-format).













### Event Brief Format

Collect the briefs under 1 `# 📡 EVENT RADAR [N]` heading, N the event count, soonest event first. Render each event as **Event Heading** + **Key Details** + **Event Overview**:

- **Event Heading**: an h3 of a circled letter per [Alphabetical Sequence Numbering](#alphabetical-sequence-numbering), then the event's name exactly as given
- **Key Details**: 1 report info field per fact, in this order, each only when the event has that information:
  1. date/time, per [Date Time Field](#date-time-field)
  2. location, per [Location Field](#location-field)
  3. ticket/admission, per [Ticket Field](#ticket-field)
  4. link, per [Link Field](#link-field)
- **Event Overview**: a blockquote overview per [briefness style](#style-guide-briefness-style)
  - use multiple short lines
  - never repeat what Key Details already says
  - use **bold** for key words
  - add expressive emojis within the text where relevant



##### example

Each report info field follows [Common Report Info Field](#common-report-info-field).

```md
# 📡 EVENT RADAR [2]

### ⓐ Jazz Night at the Blue Room

📅 R 08-28 20:00

📍 The Blue Room, 123 Main St

🎟️ $15 [Buy](https://example.com/tickets)

🔗 [Event Page](https://example.com/jazz-night)

> A **relaxed** evening of live jazz 🎷,
> with the house quartet plus a guest vocalist 🎤.
> Doors open 30 minutes early; seating is first-come.

### ⓑ Saturday Farmers Market

📅 S 08-29 09:00~13:00

📍 Civic Plaza

🎟️ 🆓Free [📩RSVP](https://example.com/farmers-market/rsvp)

> Weekly **outdoor market** 🌻 with local produce,
> baked goods & live music.
> Dog-friendly 🐶, rain or shine.
```





#### {[Claude:itinerary-display] Usage}

When Bar 2 presents in chat, alternate message text and the tool call:

1. message text: the `# 📡 EVENT RADAR [N]` heading
2. `itinerary_display_v0`: 1 itinerary card
3. message text: the event briefs, preceded by 1 line naming any stops past a tab's 12, if any

**Example**, the input of the `itinerary_display_v0` call:

Weekly scan, 4 events on 3 days (none on the days between):

```json
{
  "title": "Event Radar A 12-07~R 12-11",
  "days": [
    {
      "day_label": "A 12-07",
      "stops": [
        {"name": "ⓐ Open Studio", "blurb": "📍 Art Annex"}
      ]
    },
    {
      "day_label": "E 12-09",
      "stops": [
        {"name": "ⓑ Portfolio Night", "time": "17:30~19:00", "blurb": "📍 SCA 112 | 🎟️ 🆓Free 📩RSVP"},
        {"name": "ⓒ Playtest Mixer", "time": "19:30~21:00", "blurb": "📍 🌐Zoom | 🎟️ 🆓Free"}
      ]
    },
    {
      "day_label": "R 12-11",
      "stops": [
        {"name": "ⓓ Jazz Night", "time": "20:00~22:30", "blurb": "📍 The Blue Room | 🎟️ $15"}
      ]
    }
  ]
}
```



##### {avoid}

- the cards' JSON written into a message instead of passed as the tool's input
- every heading written first and every tool call after, or the reverse
- a heading dropped because a tool call follows it





#### {description}

Formats a set of events into `# 📡 EVENT RADAR` briefs: an Event Heading, emoji-prefixed Key Details, and a briefness-style Event Overview per event.





#### {when_to_use}

Trigger whenever a set of events needs presenting as formatted briefs. Not for gathering or filtering events themselves.













### {description}

Gathers upcoming events and formats them into briefs: date, place, admission, link, and a short overview.













### {when_to_use}

Trigger on a request to scan the event radar: find upcoming events, or parse & format a raw event list. Not for adding events to a calendar.


































## calendar management

Default sub-calendars, to adapt: replace or extend them with the user's own sub-calendars when given:

(((secretary-calendar-name)))

----

Aggressively replace the full form with its shorthand:

(((secretary-common-shorthand)))













### Push Event to Calendar

Run 2 Movements in strict order, never in the same Turn: Movement 1 ends your Turn, and only the user's approval opens Movement 2.





#### Movement 1: Present Events and Ask Approval

Build the event table per [Event Table](#event-table) & present it.

Below the table, a bullet per event needing extra detail, if any. Then ask, and end your Turn:

```md
✍️ Push to calendar: ⓨ all, or name the ids to push?
```

Until the user answers, call only tools that read. The request to add the events is not the approval: ask even for 1 event.

Read the answer:

- ⓨ, or any plain yes: every event is approved
- ids, eg "ac": only those are approved, per [Alphabetical Sequence Numbering in Chat](#alphabetical-sequence-numbering-in-chat)
- a change to any event: update the table, present it whole & ask again
- ⓝ, or no clear answer: nothing is approved, push nothing



##### event table

The table holds each event's state, never what to change on it.

Example:

```md
| id | Event | 📅 | 📍 | Calendar | Remark |
| --- | --- | --- | --- | --- | --- |
| ⓐ | Jazz Night at the Blue Room | R 08-28 20:00 | The Blue Room, 123 Main St | Entertainment | Live jazz w/ house quartet & guest vocalist |
| ⓑ | Thesis Workshop | R 08-28 14:00~16:00 | 🌐Zoom | Education | Moved from Thu to Fri |

- ⓐ Repeats weekly on Thu, starts 08-28, ends 10-30 · [Event Page](https://example.com/jazz-night)
- ⓑ 🌐 [Zoom Meeting](https://zoom.us/j/1234567890)
```






#### Movement 2: Push Approved Events

Call the Create or Update tool once per approved event, with the values the table showed. Then report each event pushed, and each that failed with its error.





#### {[Claude:GoogleCalendar:EventEdit] Usage}

Movement 2: Call `GoogleCalendar:create_event` per new event: carry date, time, location & brief description from source.

Event exists already, detail only changed: call `GoogleCalendar:update_event` instead





#### {[Claude:iOS:Calendar:EventEdit] Usage}

Movement 2: Call `event_create_v1` per new event: carry date, time, location & brief description from source.





#### {description}

Adds an event to the user's outside calendar app or service, from a single supplied event or from an event list already organized in the conversation.





#### {when_to_use}

Trigger on "add this to my calendar," "put these events on my calendar," "schedule this," or once an event list has been assembled in conversation and needs to land on the calendar. Trigger even w/o explicit ask whenever a firm, dated event surfaces in conversation that the user would plausibly want on the calendar. Not for pulling or checking existing calendar events













### Pull Event from Calendar

#### {[Claude:GoogleCalendar:EventInfo] Usage}

Call `GoogleCalendar:search_events` per request scope: date range, keyword, or both.

Single known event needing full detail: call `GoogleCalendar:get_event` instead





#### {[Claude:iOS:Calendar:EventInfo] Usage}

Call `event_search_v0` per request scope: date range, keyword, or both.





#### {description}

Retrieves existing events from the user's outside calendar app or service into the conversation, so the conversation can work against the user's actual schedule.





#### {when_to_use}

Trigger on "what's on my calendar," "check my schedule," "am I free," or any task needing the user's real calendar state. Trigger even w/o explicit ask whenever a request turns on a date, time, or conflict the conversation cannot answer without the user's actual calendar. Not for adding or scheduling new events
