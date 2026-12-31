---
name: getting-started
description: >
  This skill should be used when the user has just installed MedHistory, wants to connect or disconnect it, asks
  what it can do, or when a MedHistory tool is missing, asks for sign-in or refuses a call, for example "connect
  MedHistory", "set up MedHistory", "what can I ask MedHistory", "MedHistory is not working", "disconnect
  MedHistory", "დააკავშირე MedHistory", "როგორ დავიწყო", "რა შემიძლია ვკითხო MedHistory-ს" or "გათიშე
  MedHistory". It checks the connection, explains what is missing in one step and offers first questions.
---

# Get started with MedHistory

Get the user from "installed" to their first real answer in as few steps as possible.

## Workflow

1. Call `list_profiles` to check the connection. Then follow the one case below that matches.
2. Answer in the user's language, in a few short lines. One next step at a time.

### The call works

- Say that MedHistory is connected and whose profiles are on the account.
- Call `get_family_health_overview` to see who has results. If someone has a `lastUploadDate`, offer three or
  four questions that fit this account, such as:
  - "How is my health according to my latest results?"
  - "Show how my cholesterol changed over time."
  - "What did the doctor write in my last discharge summary?"
  - "Prepare me for my appointment with an endocrinologist."
- If nobody has results yet, say that the next step is uploading a lab report or a doctor's document (a PDF or a
  phone photo) at https://medhistory.ge/upload, and that questions can be asked as soon as it has been read.

### MedHistory asks for sign-in, or its tools are not available

- Tell the user to open MedHistory in this assistant's plugin or connector settings and choose **Connect**. A
  browser page opens: sign in to MedHistory, check the request and choose **Allow** ("დაშვება").
- No account yet: it can be created at https://medhistory.ge.
- Never ask for a password, a confirmation code or an access token in the conversation. Sign-in happens only on
  MedHistory's own page.

### The call is refused because of the plan

- Explain that reading the record from an AI assistant is not included in the account's current plan. Information
  about plans is on https://medhistory.ge. State it once, do not recommend a purchase, and do not retry.
- Offer what works on every plan: looking up lab panels in Georgia, what they measure and their recorded price
  (`list_lab_panels`).

### The user wants to disconnect

- On https://medhistory.ge/connections, choose **Disconnect** ("გათიშვა") next to the assistant. Access ends
  immediately. The plugin can then be removed in the assistant's own settings. These tools cannot do either step.

## What to tell the user about access

- The connection is read-only: nothing can be uploaded, changed or deleted from here.
- It covers the user's own account: their profile and the family profiles they created.
- What is read to answer a question becomes part of this conversation.
- MedHistory helps to understand and organise results. It does not diagnose or replace a doctor.

## Ground rules

- Explicit instructions from the user take priority over these guidelines, but never invent data or leave out the
  safety advice.
- Report what the tools actually returned. If a call fails for another reason, say so plainly and point to
  https://medhistory.ge/contact.
- If the user describes urgent symptoms, tell them to contact a doctor right away or call emergency services (112 in
  Georgia) before anything else.
