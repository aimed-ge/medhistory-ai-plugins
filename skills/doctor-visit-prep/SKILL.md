---
name: doctor-visit-prep
description: >
  This skill should be used when the user wants to get ready for a doctor's appointment using their
  MedHistory record, for example "prepare me for my doctor visit", "what should I ask my doctor",
  "make a summary of my results for my doctor", "I'm seeing an endocrinologist next week",
  "prepare a visit summary for my son's paediatrician", "ექიმთან ვიზიტისთვის მომამზადე" or "რა ვკითხო
  ექიმს". It produces a one-page visit brief with the results to discuss and the questions to ask.
---

# Doctor visit preparation

Produce a short, printable visit brief for one person, built only from their MedHistory record and what the
user says in the conversation.

## Workflow

1. Call `list_profiles` and pick the person. The profile with `isDefault: true` is the account holder.
2. Call `get_my_health` for `doctorQuestions` (doctor type, question, `raiseSoon` and the readings behind
   each question), `primaryDoctor` and the AI summary with its generation date.
3. Call `get_health_overview` for the biomarkers that are currently out of range and the key vitals.
4. Call `get_medical_timeline` for the reports the brief relies on: how many there are, the dates they span
   and the latest test date.
5. If the user named a doctor type (endocrinologist, cardiologist, paediatrician), keep that doctor's
   questions and the biomarkers relevant to them. Otherwise group the questions by doctor type, starting
   with `primaryDoctor`.
6. Ask at most one question, and only if it is needed (which person, which doctor). Otherwise go ahead.

## Brief layout

Write the brief in the user's language and keep it to one page.

1. **Title.** "<name>: visit brief, <today's date>".
2. **Person.** Name, age and sex when they are on file.
3. **Records covered.** Number of lab reports, the dates they span and the latest test date.
4. **Results to discuss.** A table with biomarker, latest value and unit, normal range, high or low, date and
   trend.
5. **Questions to ask.** Numbered, `raiseSoon` first, each followed by the readings behind it (value, unit,
   date). Use `questionKa` for Georgian and `questionEn` for English. Questions may be reworded for clarity
   but must not gain new medical claims.
6. **Notes from the user.** Symptoms, medicines or concerns the user mentions in the conversation, in their
   words. Leave this section out if they mention none.
7. **Footer.** "Prepared from MedHistory.ge records. This is not a diagnosis."

After the brief, offer to save it as a document the user can print or send. Mention that the doctor can see
the full, current record through a share link the user creates at https://medhistory.ge/sharing. These tools
cannot create share links.

## Ground rules

- Explicit instructions from the user take priority over these guidelines, but never invent data or leave out the safety advice.
- Use only values the tools return and facts the user states. Never invent a value, range, date, symptom or
  medicine.
- A status of `unknown` or `unreadable` is never "normal". Show it as "no range to compare".
- If the AI analysis is older than the latest report, say the questions may not cover the newest results.
- The brief supports the conversation with the doctor and does not replace it. For urgent symptoms, tell
  the user to contact a doctor right away or call 112 in Georgia.
- Include only the person the visit is for. Do not mix in other family members' data.
- In Georgian, call biomarkers "მაჩვენებლები" and paid tiers "პაკეტი".
- If a tool says the account is on the Free plan, explain that reading the record from an AI assistant needs a
  Standard or Premium plan ("სტანდარტი" or "პრემიუმი" პაკეტი), available at https://medhistory.ge/plans.
  Do not retry the call.
