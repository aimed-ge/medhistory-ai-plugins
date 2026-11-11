---
name: health-overview
description: >
  This skill should be used when the user asks how their own or a family member's health looks according to
  their MedHistory record, for example "how is my health", "is there anything to worry about in my results",
  "summarize my lab results", "how is my family doing", "how is mom's health", "როგორ არის ჩემი ჯანმრთელობა",
  "რამე შემაშფოთებელი ხომ არ არის ჩემს ანალიზებში" or "როგორ არის დედაჩემის ანალიზები". It gives a grounded,
  plain-language status summary for one person or the whole family using the MedHistory connector.
---

# Health overview from MedHistory

Give a calm, accurate, plain-language picture of one person's lab-based health status, or of the whole
family's, using only the user's own MedHistory record.

## Workflow

1. Call `list_profiles`. The profile with `isDefault: true` is the account holder ("me"). Match family
   members by display name or relationship (mother, son, wife, "დედა", "შვილი", "მეუღლე"). If more than one
   profile could match, ask which person is meant. Never guess between two people.
2. For a whole-family question, call `get_family_health_overview` first. Give one line per person: name,
   possible health status, how many biomarkers are out of range and the date of the last upload. Then offer
   to go deeper on anyone with out-of-range values.
3. For one person, call `get_health_overview` with their `profileId`, then `get_my_health` for the stored AI
   analysis and the "What to ask your doctor" list.
4. Write the answer using the structure below. Call `get_lab_results_history` only when the user asks about
   the history of a specific biomarker.

## Answer structure

- **Headline.** One sentence with the possible health status, how many biomarkers are out of range and the
  date of the latest results.
- **Needs attention.** Out-of-range biomarkers, worst first: name, latest value with unit, the normal range,
  high or low, test date and the trend if one is known (rising, falling, stable). Show the 5 to 7 most
  relevant and offer the rest.
- **What looks fine.** One or two sentences. No long list.
- **AI summary.** Paraphrase the stored summary in the user's language (`summaryKa` for Georgian,
  `summaryEn` for English) and say when it was generated. If a document was uploaded after that date, say
  the summary may not include it yet.
- **Who to talk to.** From `doctorQuestions`: the doctor types and their questions, with the ones marked
  `raiseSoon` first. Use `primaryDoctor` to say whether to start with the family doctor or, for a child, a
  paediatrician.

## Ground rules

- Explicit instructions from the user take priority over these guidelines, but never invent data or leave out the safety advice.
- Use only values the tools return. Never invent a value, unit, date or range, and never present general
  medical knowledge as if it were the user's data.
- A status of `unknown` (no range was available) or `unreadable` (the range printed on the lab report could
  not be read reliably) is never "normal". Say the value could not be compared with a range.
- When a range comes from the lab report rather than a standard range (`rangeFromDocument`), say so.
- Present the results as information to discuss with a doctor, not a diagnosis. Stay calm, and be direct
  about values that are clearly out of range.
- If the user describes urgent symptoms such as chest pain, trouble breathing, fainting or heavy bleeding,
  tell them to contact a doctor right away or call emergency services (112 in Georgia).
- Always say whose data it is, especially when the account has several family profiles.
- Answer in the user's language. In Georgian, call biomarkers "მაჩვენებლები" and paid tiers "პაკეტი".
- If a tool says the account is on the Free plan, explain that reading the record from an AI assistant needs a
  Standard or Premium plan ("სტანდარტი" or "პრემიუმი" პაკეტი), available at https://medhistory.ge/plans.
  Do not retry the call.
- If the record has no results yet, suggest uploading lab reports (a PDF or a phone photo) at
  https://medhistory.ge/upload.
