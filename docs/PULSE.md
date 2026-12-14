# Weekly pulse form (pilot)

A short weekly survey sent to pilot members. It asks for no name or email, and its totals feed the stop/go report (`python scripts/skillbook.py stopgo`). In a small group answers can still point to someone, so the rules below limit who sees what.

## Before you send anything
- [ ] The privacy contact has approved the form, the notice below and the retention plan.
- [ ] For each country where pilot members sit, the works-council or employee-representative question is answered. Members in a country not yet cleared are **not** sent the form.
- [ ] The form tool is one Synopsys approves (**Confirm**).
- [ ] The privacy contact has recorded the DPIA screening outcome, the lawful basis, and whether a record of processing is needed (**Confirm**). Data from the form tool is probably still personal data even without names.
- [ ] The form owner is named, is not the line manager or sponsor of any respondent, and is the only person with access to responses in the tool.
- [ ] Members in countries not yet cleared are not counted in `sent`. If the cleared group is under about 10 people, 5 responses are hard to reach and answers are easier to trace: tell the privacy contact.
- [ ] The privacy contact has accepted the residual risk that a week where everyone answers the same way reveals every answer to anyone who sees counts.

## Form settings
- Anonymous: no sign-in capture, no name or email fields, and no IP or device collection where the tool lets you turn it off.
- One response per person per week (honour system).
- Free text is optional.

## Questions (use this text exactly)
1. Did you use a skill from the pilot this week? (yes / no)
2. Roughly how many minutes did skills save you this week? (0, 1–15, 16–60, more than 60)
3. *(optional)* Anything to improve? — notice under the box: **Do not include names, customer or project information.**

## Notice shown on the form
> This weekly survey helps decide whether the AI skills pilot continues. It is voluntary and does not ask for your name or email. The form tool may still record technical details we cannot switch off. In a small group, free text or unusual answers could point to you, so keep comments general. Only the form owner sees individual answers; others see weekly totals, and only for weeks with at least 5 responses. Answers are never used to assess individuals. Raw answers are deleted by [date]. Questions: [pilot lead], [privacy contact]. Do not include names, customer or project information.

## Weekly routine (form owner)
1. Note how many people you sent the form to (`sent`), how many answered (`responses`) and how many answered "yes" to question 1 (`used_yes`).
2. Add one row to your PULSE.csv, kept **outside the repo** (it is never committed; the repo's `.gitignore` also ignores `pulse.csv`):
   ```
   week,sent,responses,used_yes
   1,20,14,5
   ```
   Weeks are numbered 1 to 4. For a rerun, start a fresh file.
3. Share only team totals, and only for weeks with **at least 5 responses**; a week with fewer than 5 is reported as "fewer than 5 responses". The stop/go report does this for you: by default it prints only met / not met per week; `--counts` adds numbers for the pilot channel only.
4. For question 2, report only the count in each band, and only for weeks with at least 5 responses (it is not in PULSE.csv and is never used for go/no-go).
5. Read free-text answers yourself. Pass on themes, never quotes that could identify someone. Delete any free text that contains personal data as soon as you have read it.

## What the numbers are for
- Question 1 decides the "weekly use" stop/go criterion: used ÷ sent at least 30% in 2 of weeks 2–4, with at least 50% response and at least 5 responses in those weeks.
- Question 2 is reported but **never used for go/no-go**: people overestimate time saved, so only measured results (`skillbook.py measure`) support savings claims.

## Retention
- Delete the raw responses in the form tool by the calendar date written in the notice (no later than the end of Phase 2, sign-off). Never export raw responses.
- Keep PULSE.csv totals with the stop/go record; they contain no per-person data.
