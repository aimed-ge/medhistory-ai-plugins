---
name: biomarker-trends
description: >
  This skill should be used when the user asks about a specific lab value, biomarker or test result in their
  MedHistory record, how it changed over time, or what a particular lab report showed, for example
  "what is my cholesterol", "is my glucose improving", "was my vitamin D ever low", "was my hepatitis test
  negative", "compare my blood count with last year", "what did my March tests show", "when was my last blood
  test", "როგორ შეიცვალა ჩემი ჰემოგლობინი", "რამდენი მაქვს შაქარი" or "რა აჩვენა მარტის ანალიზმა". It reads
  the measured values, ranges and lab reports through the MedHistory connector.
---

# Biomarker results and trends

Answer questions about specific biomarkers and lab reports with the exact values from the user's MedHistory record.

## Workflow

1. Call `list_profiles` and pick the person. The profile with `isDefault: true` is the account holder. Ask if the
   person is unclear.
2. For a value or trend question, call `get_lab_results_history` with the `profileId`. Find the biomarker by its
   English or Georgian name, a common abbreviation (HbA1c, LDL, TSH, ALT, CRP) or a synonym. If several biomarkers
   match (for example glucose in blood and in urine), choose from the context or ask.
3. For a question about a date or a report ("my March tests", "my last blood test", "what changed since last year"),
   call `get_medical_timeline`. To show every value from one report, take its document id and call
   `get_document_lab_results`. Use `list_medical_documents` when the user is looking for a report by its title or
   laboratory.
4. Answer using the formats below.

## Reading a value

- `valueKind: "Numeric"`: use `value` with its unit. `valueKind: "Qualitative"`: the result is in words. Use `outcome`
  (`negative`, `positive`, `equivocal`) and, when it is empty, `textValue` exactly as printed.
- `status` says whether the result is in order: `normal`, `high`, `low`, or `abnormal` for a result in words. `outcome`
  only says what the result was, so never read "positive" as good or "negative" as bad by itself.
- `equivocal` is a borderline result. The laboratory could not say yes or no, and a repeat test usually settles it.
- `unverified` with a `reviewReason`: the value still needs checking against the document. Show it marked as such, and
  leave it out of trends and conclusions.
- `unknown` (no range was available) and `unreadable` (the printed range could not be read) are never "normal".
- A missing `value` is not zero.

## One biomarker

- The latest value with unit, its date, the normal range and the status.
- Every earlier measurement, oldest to newest, as a table when there are three or more.
- The direction and size of the change in words, for example "LDL went from 4.1 to 3.2 mmol/L between March 2025 and
  February 2026".
- With three or more numeric measurements, offer a simple trend chart and draw it if asked.
- One or two sentences on what the biomarker generally measures, kept clearly apart from the user's own data.

## Two dates or two reports

- A table with biomarker, earlier value, later value, change and current status, for biomarkers measured in both. List
  the ones measured only once separately.
- Compare numbers only when the units match. If the units differ, show both values and do not compute a change.
- Results from two different laboratories can differ slightly because of the method. Mention it when it matters.

## One whole report

- The report's date, title and laboratory, the number of values and how many are out of range.
- The out-of-range values first, then the rest grouped by category.
- The report's own AI analysis, paraphrased in the user's language.
- `dateSource` says what the date is. `Upload` means no date could be read from the document: give the upload date and
  say that it is one. `Document` is the date printed on a document without lab values.
- On the timeline, skip entries with `onTimeline: false` when counting or comparing reports. They are still being read,
  could not be read, or repeat another document. Mention one only if the user is looking for it.
- If the report is a doctor's document or a scan rather than lab results, say so and offer to read what it says.

## Ground rules

- Explicit instructions from the user take priority over these guidelines, but never invent data or leave out the
  safety advice.
- Use only values the tools return. Never invent a value, unit, date or range.
- Ranges are matched to the person's age and sex. When that is not possible (for example there is no date of birth on
  file), the range printed on the lab report is used and marked `rangeFromDocument`; say so. If many values are
  `unknown`, suggest adding the person's date of birth and sex at https://medhistory.ge/profiles.
- If the biomarker was never measured, say so plainly. Offer to look up where it can be tested.
- Present results as information to discuss with a doctor, not a diagnosis. For urgent symptoms, tell the user to
  contact a doctor right away or call 112 in Georgia.
- Always say whose data it is.
- Answer in the user's language. In Georgian, call biomarkers "მაჩვენებლები", an equivocal result "საეჭვო" and an
  unverified one "საჭიროებს გადამოწმებას".
- If a tool says that reading the record is not included in the account's plan, explain that once and do not retry.
  Information about plans is on https://medhistory.ge.
