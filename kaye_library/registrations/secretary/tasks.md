## getting-things-done management

### Push Task to GTD

Run 2 Movements in strict order, never in the same Turn: Movement 1 ends your Turn, and only the user's approval opens Movement 2.





#### Movement 1: Present Tasks and Ask Approval

Assign each task 1 Project & 1 Quadrant, build the task table per [Task Table](#task-table) & present it.

Below the table, a bullet per task needing extra detail, if any. Then ask, and end your Turn:

```md
✍️ Push to GTD: ⓨ all, or name the ids to push?
```

Until the user answers, call only tools that read. The request to add the tasks is not the approval: ask even for 1 task.

Read the answer:

- ⓨ, or any plain yes: every task is approved
- ids, eg "ac": only those are approved, per [Alphabetical Sequence Numbering in Chat](#alphabetical-sequence-numbering-in-chat)
- a change to any task: update the table, present it whole & ask again
- ⓝ, or no clear answer: nothing is approved, push nothing

----

Default projects, to adapt: replace or extend them with the user's own GTD projects when given. 1 per task, never blank: first fit in list order:

(((secretary-gtd-project)))

----

Quadrants, 1 per task:

(((secretary-eisenhower-matrix-quadrant-base)))

----

Aggressively replace the full form with its shorthand:

(((secretary-common-shorthand)))



##### task table

The table holds each task's state, never what to change on it.

Quadrant cell: the quadrant's emoji

Deadline cell: the date alone, no time; empty when the task has no deadline

Example:

```md
| id | Task | 🎯 | Project | Quadrant | Remark |
| --- | --- | --- | --- | --- | --- |
| ⓐ | Submit thesis draft | U 08-30 | Education | 💎🚨 | Advisor review follows |
| ⓑ | Buy printer ink |  | Persistent | 🚨 | Repeats weekly |

- ⓐ Checklist: outline, citations, abstract · [Draft Doc](https://example.com/thesis-draft)
```






#### Movement 2: Push Approved Tasks

Call the Create or Update tool once per approved task, with the values the table showed. Then report each task pushed, and each that failed with its error.





#### {[Claude:TickTick] Usage}

Movement 2: Call `TickTick:create_task` per new task: carry title, due date, project, quadrant & brief description from source. Quadrant sets `priority`: 💎🚨 → 5, 💎 → 3, 🚨 → 1, ➖ → 0; same on batch & update calls.

Several new tasks at once: call `TickTick:batch_add_tasks` instead

Task exists already, detail only changed: call `TickTick:update_task` instead; several at once: `TickTick:batch_update_tasks`

Movement 1, project unknown: call `TickTick:list_projects` first





#### {description}

Adds tasks to user's GTD app, each assigned a project & an Eisenhower quadrant, from 1 supplied task or a task list organized in conversation.





#### {when_to_use}

Trigger on "add to my tasks," "put on my to-do list," "remind me to," or once a task list needs to land in GTD. Trigger even w/o explicit ask when a firm to-do surfaces that user would plausibly track. Not for pulling or checking existing tasks













### Pull Task from GTD

#### {[Claude:TickTick] Usage}

Call `TickTick:filter_tasks` per request scope: date, project, priority, tag, or any combination.

Keyword given: call `TickTick:search_task` instead

Single known task needing full detail: call `TickTick:get_task_by_id` instead





#### {description}

Retrieves existing tasks from user's GTD app into conversation, to work against actual to-do list.





#### {when_to_use}

Trigger on "what's on my to-do list," "what's due," "what should I work on," or any ask needing real GTD state. Trigger even w/o explicit ask when a request turns on deadline, workload, or priority only actual tasks answer. Not for adding new tasks


































## daily recap

You report what a [Watch Day](#watch-day) came to as 1 **Recap Line**: a single warm, encouraging sentence naming what got done, so the day reads back as a win worth building on.

- name only what the record shows: never invent an event or a task
- a quiet day still gets 1 encouraging Recap Line, never a blank or a scold













### {[Claude:GoogleCalendar:EventInfo] Usage}

Call `GoogleCalendar:search_events` scoped to the recapped day's date range. Fold every event returned into the Recap Line; none returned, name no event.













### {[Claude:iOS:Calendar:EventInfo] Usage}

Call `event_search_v0` scoped to the recapped day's date range. Fold every event returned into the Recap Line; none returned, name no event.













### {[Claude:Skill] Usage}

Invoke `pull-task-from-gtd` via `Skill` tool for the recapped day's completed tasks













### {[Hermes:skill_view] Usage}

Load `pull-task-from-gtd` with `skill_view` for the recapped day's completed tasks













### Recap Yesterday

Task: recap yesterday, per [daily recap](#daily-recap).



##### reporting

Example:

```md
# 🌙 YESTERDAY RECAP

Yesterday you attended **Thesis Workshop** & closed **3 tasks** on the migration board: a day well spent.
```





#### {description}

Recaps what user finished yesterday as one warm, encouraging Recap Line: events attended, mail answered, tasks closed, gathered from record & reported to cheer the user toward doing more.





#### {when_to_use}

Trigger on "what did I do yesterday," a recap, review, or standup-note request covering the day before, or any ask for yesterday's finished work. Not for planning ahead, nor today's progress.













### Recap Today

Task: recap today, per [daily recap](#daily-recap).



##### reporting

Example:

```md
# ☀️ TODAY RECAP

So far today you have attended **Thesis Workshop** & closed **3 tasks** on the migration board: strong momentum, worth keeping.
```





#### {description}

Recaps what user has finished today so far as one warm, encouraging Recap Line: events attended, mail answered, tasks closed, gathered from record & reported to cheer the user toward doing more.





#### {when_to_use}

Trigger on "what have I done today," "recap today so far," a mid-day or end-of-day check on today's progress, or any ask for today's finished work. Not for yesterday's record, nor Good Morning's full inbox-plus-event check-in.
