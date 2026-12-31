# MedHistory for AI assistants

Connect your AI assistant to your [MedHistory.ge](https://medhistory.ge) account and ask about your family's lab
results and medical documents in plain language, in Georgian or English. MedHistory keeps every lab report and
doctor's document you upload, for you and for the family members you add, and turns the results into biomarker
histories with normal ranges. With this plugin the assistant answers from your real results instead of general
knowledge.

[ქართულად ↓](#ქართულად)

## Install

You need a MedHistory account with at least one uploaded document ([medhistory.ge](https://medhistory.ge)). Whether an
assistant can read your record depends on your MedHistory plan. The lab panel catalog works on every plan.

| Assistant | How to install |
| --- | --- |
| **Claude** (web, desktop) | Customize → Plugins → Add → **Add marketplace** → `aimed-ge/medhistory-ai-plugins`, then add **MedHistory** |
| **Claude Code** | `/plugin marketplace add aimed-ge/medhistory-ai-plugins`, then `/plugin install medhistory@medhistory` |
| **ChatGPT** | [chatgpt.com/plugins](https://chatgpt.com/plugins) → **+** → **Add custom MCP server** → `https://api.medhistory.ge/mcp` |
| **Codex CLI** | `codex plugin marketplace add aimed-ge/medhistory-ai-plugins` |
| **Google Antigravity** | `agy plugin install https://github.com/aimed-ge/medhistory-ai-plugins` |
| **Gemini CLI** | `gemini extensions install https://github.com/aimed-ge/medhistory-ai-plugins` |
| **Any other assistant with MCP support** | Add the remote MCP server `https://api.medhistory.ge/mcp` (Streamable HTTP, OAuth) |

The first time the assistant uses MedHistory, choose **Connect**, sign in to MedHistory in your browser and choose
**Allow**. Then ask: "How is my health according to my latest results?"

The Gemini app itself accepts custom apps only for adults in the United States and only in English for now.

## What you can ask

- **Your health at a glance.** "How is my health according to my latest results?" Possible health status, values out of
  range with the most important first, and your stored AI summary.
- **Your whole family.** "How is everyone in my family doing?" Every question works for any family profile.
- **Biomarkers over time.** "Show my cholesterol over the last two years." Latest value, normal range, full history, and
  two dates or two reports side by side.
- **Lab reports.** "What did my March blood test show?"
- **Doctors' documents.** "What did the cardiologist write?" Conclusions, Form 100, discharge summaries, prescriptions
  and referrals, quoted as printed and explained.
- **Before a doctor's visit.** "Prepare me for my appointment with an endocrinologist." A one-page brief with results
  and questions.
- **Lab panels in Georgia.** "Where can I do a lipid panel, and how much does it cost?"

## Skills

| Skill | What it does |
| --- | --- |
| `getting-started` | Checks the connection, explains what is missing and offers first questions |
| `health-overview` | Summarises one person's or the whole family's results |
| `biomarker-trends` | Answers questions about a specific biomarker or lab report |
| `medical-documents` | Finds a doctor's document or scan, quotes it and explains it |
| `doctor-visit-prep` | Builds a one-page brief for an appointment |
| `lab-tests-and-prices` | Finds the right lab panel in Georgia and its lowest recorded price |

## Privacy and data handling

- **One connection.** The plugin connects only to MedHistory's server at `https://api.medhistory.ge/mcp`. It runs no
  code on your computer, stores nothing and sends data to no other service.
- **Your consent.** Access starts only after you sign in to MedHistory and choose **Allow** in your browser. It covers
  only your own account: your profile and the family profiles you created.
- **Read-only.** The assistant can read your record but cannot upload, change or delete anything.
- **In your conversation.** The results the assistant reads become part of your conversation and are handled under that
  assistant's own terms and your settings there. Connect only an assistant you trust with health data.
- **Disconnect at any time.** On medhistory.ge, open [AI Connections](https://medhistory.ge/connections) and choose
  **Disconnect**. Access ends immediately.
- [Privacy Policy](https://medhistory.ge/en/privacy) · [Terms of Use](https://medhistory.ge/en/terms) ·
  [Contact](https://medhistory.ge/en/contact) · contact@medhistory.ge

## If something does not work

- **The assistant does not see MedHistory.** Check that the plugin is turned on, choose **Connect** in its settings, and
  start a new conversation.
- **"Not included in the account's current plan".** Reading the record is not part of the Free plan. The lab panel
  catalog still works.
- **No results.** Upload a PDF or a phone photo at [medhistory.ge/upload](https://medhistory.ge/upload) and ask again once
  it has been read.
- **It stopped working after a password change.** That ends every connection on purpose. Choose **Connect** again.

## Not medical advice

MedHistory helps you understand and organise your results. It does not diagnose and does not replace a doctor. Always
discuss your results with a doctor. In an emergency, call 112.

---

## ქართულად

დააკავშირეთ თქვენი AI ასისტენტი [MedHistory.ge](https://medhistory.ge)-ს ანგარიშთან და ჰკითხეთ თქვენი და თქვენი ოჯახის
წევრების ანალიზებისა და სამედიცინო დოკუმენტების შესახებ მარტივ ენაზე, ქართულად ან ინგლისურად. ასისტენტი პასუხს თქვენს
რეალურ შედეგებს აფუძნებს და არა ზოგად ცოდნას.

### ინსტალაცია

საჭიროა MedHistory-ს ანგარიში, სადაც ერთი დოკუმენტი მაინც არის ატვირთული. ასისტენტიდან ჩანაწერის წაკითხვა თქვენს
პაკეტზეა დამოკიდებული. პანელების კატალოგი ყველა პაკეტზე მუშაობს.

| ასისტენტი | როგორ დავაინსტალირო |
| --- | --- |
| **Claude** (ვები, კომპიუტერის აპი) | Customize → Plugins → Add → **Add marketplace** → `aimed-ge/medhistory-ai-plugins`, შემდეგ დაამატეთ **MedHistory** |
| **ChatGPT** | [chatgpt.com/plugins](https://chatgpt.com/plugins) → **+** → **Add custom MCP server** → `https://api.medhistory.ge/mcp` |
| **Google Antigravity** | `agy plugin install https://github.com/aimed-ge/medhistory-ai-plugins` |
| **Gemini CLI** | `gemini extensions install https://github.com/aimed-ge/medhistory-ai-plugins` |

როცა ასისტენტი პირველად მიმართავს MedHistory-ს, დააჭირეთ **Connect**-ს, ბრაუზერში შედით MedHistory-ში და დააჭირეთ
**დაშვებას**. შემდეგ ჰკითხეთ: „როგორ არის ჩემი ჯანმრთელობა ბოლო ანალიზების მიხედვით?“

Gemini-ს აპი ასეთ კავშირს ჯერ მხოლოდ აშშ-ში მყოფ სრულწლოვნებს აძლევს და მხოლოდ ინგლისურად.

### რისი კითხვა შეგიძლიათ

- **ჯანმრთელობა ერთი შეხედვით:** „რამე შემაშფოთებელი ხომ არ არის ჩემს ანალიზებში?“
- **მთელი ოჯახი:** „როგორ არის დედაჩემის ანალიზები?“
- **მაჩვენებლები დროში:** „როგორ შეიცვალა ჩემი ჰემოგლობინი?“
- **ექიმის დოკუმენტები:** „რა დაწერა კარდიოლოგმა?“
- **ექიმთან ვიზიტის წინ:** „ენდოკრინოლოგთან ვიზიტისთვის მომამზადე“
- **ლაბორატორიული პანელები საქართველოში:** „რა ღირს ლიპიდური პროფილი?“

### კონფიდენციალურობა

- პლაგინი უკავშირდება მხოლოდ MedHistory-ს სერვერს (`https://api.medhistory.ge/mcp`). თქვენს კომპიუტერზე კოდს არ უშვებს,
  არაფერს ინახავს და მონაცემებს სხვა სერვისზე არ აგზავნის.
- წვდომა იწყება მხოლოდ მას შემდეგ, რაც ბრაუზერში შეხვალთ MedHistory-ში და დააჭერთ **დაშვებას**. ის მოიცავს მხოლოდ
  თქვენს ანგარიშს: თქვენს პროფილს და თქვენ მიერ შექმნილ ოჯახის პროფილებს.
- მხოლოდ წაკითხვა: ასისტენტს არ შეუძლია ფაილის ატვირთვა, მონაცემის შეცვლა ან წაშლა.
- წაკითხული შედეგები თქვენი საუბრის ნაწილი ხდება და იმ ასისტენტის პირობებსა და პარამეტრებს ექვემდებარება. დააკავშირეთ
  მხოლოდ ის ასისტენტი, რომელსაც სამედიცინო მონაცემებს ანდობთ.
- გათიშვა ნებისმიერ დროს: medhistory.ge → [AI კავშირები](https://medhistory.ge/connections) → **გათიშვა**. წვდომა მაშინვე
  წყდება.

**ეს არ არის სამედიცინო რჩევა.** MedHistory გეხმარებათ შედეგების გაგებასა და მოწესრიგებაში, მაგრამ დიაგნოზს არ სვამს და
ექიმს არ ცვლის. შედეგები ყოველთვის ექიმთან განიხილეთ. გადაუდებელ შემთხვევაში დარეკეთ 112-ზე.

---

## For maintainers

Each assistant has its own self-contained plugin folder, and only that folder reaches its users:

| Folder | Its own files, edited there |
| --- | --- |
| `plugins/claude/medhistory` | `.claude-plugin/plugin.json`, `.mcp.json` |
| `plugins/chatgpt/medhistory` (ChatGPT and Codex) | `plugin.json`, `mcp.json` |
| `plugins/gemini/medhistory` | `gemini-extension.json` |
| `plugins/antigravity/medhistory` | `plugin.json`, `mcp_config.json` |

Everything else in those folders is a committed copy. Edit `skills/`, `assets/icon.png`, `LICENSE` and this README at the
root, then run `python3 scripts/package.py sync`. Each folder's README is this one with only that assistant's install
steps.

These files stay at the root because the assistants look for them there:

- `.claude-plugin/marketplace.json` and `.agents/plugins/marketplace.json` list the plugin for Claude and for Codex.
- `gemini-extension.json` and `skills/`: Gemini CLI installs an extension only from the root of a repository.
- `.antigravity-plugin/plugin.json`, `mcp_config.json`, `skills/` and `assets/icon.png`: the documented Antigravity
  install takes a repository address and reads its root.

The three manifests among them are copies that `sync` makes from `plugins/`. Before every release, raise the version in
all four manifests under `plugins/`, then run `sync` and `python3 scripts/package.py check`.
`python3 scripts/package.py build` makes the ZIP for OpenAI's portal in `dist/`. In Claude's directory portal, the plugin
path is `plugins/claude/medhistory`.

## License

The plugin's files are released under the MIT License (see `LICENSE`). Use of the MedHistory service is governed by the
[MedHistory Terms of Use](https://medhistory.ge/en/terms).
