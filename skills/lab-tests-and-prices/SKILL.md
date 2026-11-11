---
name: lab-tests-and-prices
description: >
  This skill should be used when the user asks where in Georgia a lab test or panel can be taken, how much it
  costs, which panel covers a biomarker, what a panel measures, or which tests to retake, for example
  "where can I do a complete blood count", "how much is a lipid panel", "what does a liver panel include",
  "which panel checks TSH", "which tests should I retake", "სად გავიკეთო სისხლის საერთო ანალიზი" or "რა ღირს
  ლიპიდური პროფილი". It uses MedHistory's catalog of lab panels sold in Georgia.
---

# Lab panels, availability and prices

Help the user find the right lab panel in Georgia and what it costs, using MedHistory's panel catalog.

## Workflow

1. Call `list_lab_panels`. This is a public catalog and works on every plan, including Free.
2. Match the request to panels: by the panel's Georgian or English name or short name, or by the biomarker
   the user names, using each panel's `members` list.
3. For each matching panel, give its name in the user's language, a one-line description, what it measures
   (the main members), how many laboratories offer it (`labCount`) and the lowest recorded price with its
   currency (₾ for GEL).
4. When the user asks which tests to retake or what they are due for, call `list_profiles` and then
   `get_my_health` for that person.
   - If it returns `panelsToTake` or `testsToTake`, list them with the overdue ones first, add the catalog
     price and name the cheapest lab when `cheapestLab` is present.
   - If both are empty, do not make up a test plan. Point to the biomarkers that are out of range and to the
     "What to ask your doctor" list, and suggest agreeing the retest with the doctor. Then offer prices for
     the panels the user picks.

## Ground rules

- Explicit instructions from the user take priority over these guidelines, but never invent data or leave out the safety advice.
- The price is the lowest one MedHistory has on record. Tell the user to confirm it with the laboratory
  before going. A missing price means "price on request", never zero.
- The catalog gives the lowest price and the number of laboratories, not every laboratory's price. Say so
  if the user asks about a specific laboratory.
- The catalog covers laboratories in Georgia only. Say so if the user asks about another country.
- Do not present a test as medically necessary. Frame tests as options to discuss with a doctor.
- Answer in the user's language. In Georgian, call biomarkers "მაჩვენებლები" and paid tiers "პაკეტი".
- If `get_my_health` says the account is on the Free plan, the catalog still works. Explain that a
  personalised list needs a Standard or Premium plan ("სტანდარტი" or "პრემიუმი" პაკეტი), available at
  https://medhistory.ge/plans.
