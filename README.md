# MedHistory for Claude

Connect Claude to your [MedHistory.ge](https://medhistory.ge) account and ask about your family's lab results
in plain language, in Georgian or English. MedHistory keeps every lab report you upload, for you and for the
family members you add, and turns them into biomarker histories with normal ranges. With this plugin, Claude
answers from your real results instead of general knowledge.

## What you can ask

**Your health at a glance**
- Your possible health status and how many biomarkers are out of range
- Key biomarkers with their latest value, status and trend
- Out-of-range biomarkers, the most important first
- Your stored AI summary, in Georgian or English

**Your whole family**
- One overview of every profile on your account: status, out-of-range count and last upload
- Every question works for any family member: "How are my son's results?"

**Biomarkers over time**
- Any biomarker's latest value, normal range and full history: "Is my glucose improving?"
- Ranges matched to the person's age and sex, or the range printed on the lab report when no standard range
  applies
- Two dates or two reports compared side by side

**Your lab reports**
- A timeline of every report with its test date and how many values were out of range
- Every value from a single report, together with that report's AI analysis

**Before a doctor's visit**
- "What to ask your doctor": which doctor to see and what to ask, each question tied to dated results
- A one-page visit brief you can print or send

**Lab panels in Georgia**
- What a panel measures, how many laboratories offer it and the lowest recorded price
- Available on every plan, including Free

## Skills

| Skill | What it does |
| --- | --- |
| `health-overview` | Summarises one person's or the whole family's results: status, values out of range, AI summary and which doctor to talk to |
| `biomarker-trends` | Answers questions about a specific biomarker or lab report: latest value, range, history, comparisons |
| `doctor-visit-prep` | Builds a one-page brief for an appointment: results to discuss and questions to ask |
| `lab-tests-and-prices` | Finds the right lab panel in Georgia, what it measures and the lowest recorded price |

## Getting started

1. Create an account at [medhistory.ge](https://medhistory.ge) and upload your lab reports (a PDF or a phone
   photo).
2. Reading your record from Claude needs a Standard or Premium plan ([medhistory.ge/plans](https://medhistory.ge/plans)).
   The lab panel catalog works on every plan.
3. Install the plugin. The first time Claude uses MedHistory, select **Connect**, sign in to MedHistory in
   your browser and select **Allow**.
4. Ask a question.

## Example prompts

- "How is my health according to my latest results?"
- "Show my cholesterol over the last two years."
- "What did my March blood test show?"
- "How is everyone in my family doing?"
- "Prepare me for my appointment with an endocrinologist next week."
- "Where can I do a lipid panel, and how much does it cost?"
- "როგორ არის ჩემი ჯანმრთელობა ბოლო ანალიზების მიხედვით?"

## Privacy and data handling

- **One connection.** The plugin connects only to MedHistory's server at `https://api.medhistory.ge/mcp`.
  It runs no code on your computer, stores nothing and sends data to no other service.
- **Your consent.** Access starts only after you sign in to MedHistory and select **Allow** in your browser.
  It covers only your own account: your profile and the family profiles you created.
- **Read-only.** Claude can read your record but cannot upload, change or delete anything.
- **In your conversation.** The results Claude reads to answer you become part of your conversation in
  Claude and are handled under Anthropic's terms and your Claude settings.
- **Disconnect at any time.** On medhistory.ge, open [AI Connections](https://medhistory.ge/connections) and
  select **Disconnect**. Access ends immediately. You can also remove the connector in Claude.
- [Privacy Policy](https://medhistory.ge/privacy) · [Terms of Use](https://medhistory.ge/terms) ·
  contact@medhistory.ge

## Not medical advice

MedHistory helps you understand and organise your results. It does not diagnose and does not replace a
doctor. Always discuss your results with a doctor. In an emergency, call 112.

---

## ქართულად

დააკავშირეთ Claude თქვენს [MedHistory.ge](https://medhistory.ge) ანგარიშთან და ჰკითხეთ თქვენი და თქვენი
ოჯახის წევრების ანალიზების შესახებ მარტივ ენაზე, ქართულად ან ინგლისურად. MedHistory ინახავს თქვენ მიერ
ატვირთულ ყველა ლაბორატორიულ დასკვნას და აქცევს მათ მაჩვენებლების ისტორიად ნორმებთან ერთად. ამ პლაგინით
Claude პასუხს თქვენს რეალურ შედეგებს აფუძნებს და არა ზოგად ცოდნას.

### რისი კითხვა შეგიძლიათ

- **ჯანმრთელობა ერთი შეხედვით:** ჯანმრთელობის სავარაუდო მდგომარეობა, ნორმის გარეთ მყოფი მაჩვენებლები
  (ყველაზე მნიშვნელოვანი პირველად), ძირითადი მაჩვენებლების ბოლო მნიშვნელობა და ტენდენცია, თქვენი AI
  შეჯამება.
- **მთელი ოჯახი:** ყველა პროფილის მოკლე მიმოხილვა — მდგომარეობა, ნორმის გარეთ მყოფი მაჩვენებლების
  რაოდენობა და ბოლო ატვირთვა. ნებისმიერი კითხვა შეგიძლიათ დასვათ ოჯახის ნებისმიერ წევრზე.
- **მაჩვენებლები დროში:** ნებისმიერი მაჩვენებლის ბოლო მნიშვნელობა, ნორმა და სრული ისტორია; ორი თარიღის ან
  ორი დასკვნის შედარება.
- **ლაბორატორიული დასკვნები:** ყველა დასკვნის ქრონოლოგია ტესტის თარიღებით; ერთი დასკვნის ყველა მნიშვნელობა
  და მისი AI ანალიზი.
- **ექიმთან ვიზიტის წინ:** „რა ჰკითხოთ ექიმს" — რომელ ექიმთან მიხვიდეთ და რა ჰკითხოთ, თითოეული კითხვა
  დათარიღებულ შედეგებზეა მიბმული; ერთგვერდიანი შეჯამება დასაბეჭდად ან გასაგზავნად.
- **ლაბორატორიული პანელები საქართველოში:** რას ზომავს პანელი, რამდენი ლაბორატორია გთავაზობთ და ყველაზე
  დაბალი დაფიქსირებული ფასი. ხელმისაწვდომია ყველა პაკეტზე, უფასოს ჩათვლით.

### დაწყება

1. დარეგისტრირდით [medhistory.ge](https://medhistory.ge)-ზე და ატვირთეთ ანალიზები (PDF ან ტელეფონით
   გადაღებული ფოტო).
2. Claude-იდან ჩანაწერის წასაკითხად საჭიროა სტანდარტი ან პრემიუმი პაკეტი
   ([medhistory.ge/plans](https://medhistory.ge/plans)). პანელების კატალოგი ყველა პაკეტზე მუშაობს.
3. დააინსტალირეთ პლაგინი. როცა Claude პირველად მიმართავს MedHistory-ს, დააჭირეთ **Connect**-ს, ბრაუზერში
   შედით MedHistory-ში და დააჭირეთ **დაშვებას**.
4. დასვით კითხვა.

### კონფიდენციალურობა

- პლაგინი უკავშირდება მხოლოდ MedHistory-ის სერვერს (`https://api.medhistory.ge/mcp`). თქვენს კომპიუტერზე
  კოდს არ უშვებს, არაფერს ინახავს და მონაცემებს სხვა სერვისზე არ აგზავნის.
- წვდომა იწყება მხოლოდ მას შემდეგ, რაც ბრაუზერში შეხვალთ MedHistory-ში და დააჭერთ **დაშვებას**. ის
  მოიცავს მხოლოდ თქვენს ანგარიშს: თქვენს პროფილს და თქვენ მიერ შექმნილ ოჯახის პროფილებს.
- მხოლოდ წაკითხვა: Claude-ს არ შეუძლია ფაილის ატვირთვა, მონაცემის შეცვლა ან წაშლა.
- შედეგები, რომლებსაც Claude პასუხისთვის კითხულობს, თქვენი Claude-ის საუბრის ნაწილი ხდება და
  ექვემდებარება Anthropic-ის პირობებსა და თქვენს Claude-ის პარამეტრებს.
- გათიშვა ნებისმიერ დროს: medhistory.ge → [AI კავშირები](https://medhistory.ge/connections) → **გათიშვა**.
  წვდომა მაშინვე წყდება.

**ეს არ არის სამედიცინო რჩევა.** MedHistory გეხმარებათ შედეგების გაგებასა და მოწესრიგებაში, მაგრამ
დიაგნოზს არ სვამს და ექიმს არ ცვლის. შედეგები ყოველთვის ექიმთან განიხილეთ. გადაუდებელ შემთხვევაში
დარეკეთ 112-ზე.

## License

The plugin's files are released under the MIT License (see `LICENSE`). Use of the MedHistory service is
governed by the [MedHistory Terms of Use](https://medhistory.ge/terms).
