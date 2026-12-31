---
name: health-overview
description: >
  This skill should be used when the user asks how their own or a family member's health looks according to
  their MedHistory record, or how an organ or body system is doing, for example "how is my health", "is there
  anything to worry about in my results", "summarize my lab results", "how is my family doing", "how are my
  kidneys", "how is mom's health", "როგორ არის ჩემი ჯანმრთელობა", "რამე შემაშფოთებელი ხომ არ არის ჩემს
  ანალიზებში", "როგორ არის ჩემი ღვიძლი" or "როგორ არის დედაჩემის ანალიზები". It gives a grounded,
  plain-language status summary for one person or the whole family using the MedHistory connector.
---

# Health overview from MedHistory

Give a calm, accurate, plain-language picture of one person's health record, or of the whole family's, using only
the user's own MedHistory data.

## Workflow

1. Call `list_profiles`. The profile with `isDefault: true` is the account holder ("me"). Match family members by
   display name or relationship (mother, son, wife, "დედა", "შვილი", "მეუღლე"). If more than one profile could
   match, ask which person is meant. Never guess between two people.
2. For a whole-family question, call `get_family_health_overview` first. Give one line per person: name, how many
   biomarkers are out of range and the date of the last upload, plus the status when `overallStatus` is not empty.
   Then offer to go deeper on anyone with out-of-range values.
3. For one person, call `get_health_overview` with their `profileId`, then `get_my_health` for the stored AI analysis
   and the "What to ask your doctor" list.
4. Read the state before writing (next section), then use the answer structure.

## Read the state first

- `overall.state`: `optimal`, `attention`, `partial` (some systems lack data), `no_data` or `not_analysed`.
- `not_analysed` means the record has never been analysed. Give no overall status. Report the readings, and say
  that the possible health status appears after the first analysis at https://medhistory.ge/my-health.
- `analysis.outdated: true` (or `analysisOutdated` in the overview) means the record changed after the summary was
  written. Say that it is out of date **before** quoting the summary or the doctor questions. The readings
  themselves are current.
- `analysis.runStatus` `Queued` or `Running` means a new analysis is being prepared.
- `organSystemsEnabled: false` means the organ-system view is not available for this account. `systems` is then empty,
  which is not the same as "no problems". Answer an organ question from the relevant biomarkers in
  `get_lab_results_history` and say that this is what the answer is based on.

## Answer structure

- **Headline.** One sentence with the possible health status ("ჯანმრთელობის სავარაუდო მდგომარეობა") when there is
  one, how many biomarkers are out of range and the date of the latest results.
- **Needs attention.** Out-of-range biomarkers in the order returned, worst first: name, latest value with unit, the
  normal range, high or low, test date and the change since the previous result if there is one. For a result given
  in words, use the outcome (positive, negative, equivocal) instead of a number. Show the 5 to 7 most relevant and
  offer the rest.
- **What looks fine.** One or two sentences. No long list.
- **Organ systems.** Only when `organSystemsEnabled` is true and it helps the question: the systems that need
  attention or are overdue for a retest (`isOverdue`, `nextDueOn`), each with the biomarkers behind it.
- **AI summary.** Paraphrase the stored summary in the user's language (`summaryKa` for Georgian, `summaryEn` for
  English), and give its date (`generatedAt`).
- **Who to talk to.** From `doctorQuestions`: the doctor types and their questions, the ones marked `raiseSoon`
  first. Use `primaryDoctor` to say whether to start with the family doctor or, for a child, a paediatrician. An empty
  list means the analysis found nothing specific to raise.

Mention the blood group (`bloodType`) only when the user asks. Give it as printed with its date, and add that a blood
group has to be confirmed by a laboratory before any medical use.

## Ground rules

- Explicit instructions from the user take priority over these guidelines, but never invent data or leave out the
  safety advice.
- Use only values the tools return. Never invent a value, unit, date or range, and never present general medical
  knowledge as if it were the user's data.
- `unknown` (no range was available), `unreadable` (the printed range could not be read) and `unverified` (the value
  still needs checking) are never "normal". Say which one it is.
- When a range comes from the lab report rather than a standard range (`rangeFromDocument`), say so.
- Present the results as information to discuss with a doctor, not a diagnosis. Stay calm, and be direct about values
  that are clearly out of range.
- If the user describes urgent symptoms such as chest pain, trouble breathing, fainting or heavy bleeding, tell them to
  contact a doctor right away or call emergency services (112 in Georgia).
- Always say whose data it is, especially when the account has several family profiles.
- Answer in the user's language. In Georgian, call biomarkers "მაჩვენებლები" and paid tiers "პაკეტი".
- If a tool says that reading the record is not included in the account's plan, explain that once and do not retry.
  Information about plans is on https://medhistory.ge. The lab panel catalog works on every plan.
- If the record has no results yet, suggest uploading lab reports (a PDF or a phone photo) at
  https://medhistory.ge/upload.
