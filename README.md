## Links

- Demo video (3 min, view access for everyone): https://drive.google.com/drive/folders/1Kc8XjAuv05QWoAxcZjPPfCsyYR0I3glq?usp=sharing
- Weekly pulse: weekly_pulse.md
- Fee explainer: fee_explainer.md

# Weekly Product Pulse + Fee Explainer: HDFC Mutual Fund app

An AI workflow that turns recent public app reviews into (1) a short weekly product pulse for the internal team and (2) a neutral, facts-only explainer for one recurring fee/charge confusion. After a human approves it, the result is written to a Google Doc log and saved as a Gmail **draft** (never sent) through a Make.com scenario.

Built as the final course milestone (RAGs and Context Engineering).

## What it does

| Step | What happens | Where |
|---|---|---|
| 1. Collect | Public Play Store reviews of the HDFC Mutual Fund app (`com.hdfcfund.investor`), 7 Sep to 28 Nov 2026 (about 12 weeks), 256 reviews | `get_reviews.py` (google-play-scraper) |
| 2. Cluster | Each review is tagged with exactly one of 5 themes by an LLM (Gemini). Top 3 problem themes are picked, 3 real quotes are extracted | Colab notebook |
| 3. Verify | Every quote is checked to be an exact substring of a real review (no invented quotes) | Colab notebook |
| 4. Pulse | Weekly pulse, 250 words or fewer: themes, quotes, key observation, 3 actions | `weekly_pulse.md` |
| 5. Fee explainer | 6 neutral bullets, 2 official links, "Last checked" date | `fee_explainer.md` |
| 6. Approve + act | Human approval gate, then Doc append and Gmail draft | Colab cell + Make.com |

## Results

- Reviews analysed: **256** (Play Store)
- Theme counts: Praise / unclear 146, **Login 67**, **App failing 26**, **Usability 11**, Missing features 6
- Top 3 problem themes: **Login, App failing, Usability**
- Share of 1-2 star reviews by app version (rough, keyword-based, small counts): about 66% on v2.7.7, 35% on v2.7.8, 14% on v2.7.9

## Fee / charge issue identified: Exit load

Exit load (the fee charged when units are redeemed or switched before a set holding period) was chosen as the fee topic.

**Honest note on the signal:** it is thin. 0 of 256 Play Store reviews mention a fee or charge directly, and none were found in a keyword check of the App Store reviews. The closest signal is one Play Store review about switching from a regular to a direct plan, where exit load and redemption rules commonly cause confusion. Exit load was chosen because it is the most common point of fee confusion for that action, and the explainer is built only from official sources. With more reviews or a longer time window, a stronger fee signal may appear.

## How to run

1. Open the notebook in Google Colab.
2. Add two **Secrets** (key icon in the left sidebar) and switch **Notebook access** on for each:
   - `GEMINI_API_KEY`: a Google AI Studio API key
   - `MAKE_WEBHOOK_URL`: the address of your Make.com custom webhook
3. Download reviews (run `get_reviews.py`, or upload your own CSV with columns `date, rating, review, thumbs_up, app_version`).
4. Run the tagging cell. It uses `gemini-3.5-flash-lite`, `temperature=0`, JSON output, batches of 20, retries on temporary errors, and checks that every review returns a valid theme. It saves `tagged_reviews_final.csv`.
5. Run the quote check cell. Every quote must print `True`.
6. Write or update `weekly_pulse.md` and `fee_explainer.md` from the results.
7. Run the final cell. It prints a preview and waits for approval.

## Where MCP approval happens

The approval gate is in the **final Colab cell**. It prints a full preview of everything that will be written, then asks:

```
Approve? type yes or no:
```

Only if you type `yes` does it POST the payload to the Make.com webhook. Any other answer sends nothing. Make.com then runs two actions:

1. **Google Docs: Insert a Paragraph to a Document.** Appends to the "Weekly Pulse Log" doc: date, top themes, fee issue, weekly pulse, explanation bullets and source links.
2. **Gmail: Create a Draft.** Subject `Weekly Product Pulse + Customer Clarification — <date>`, body = pulse + the fee explanation as a support snippet. The scenario has **no send step**, so nothing is ever emailed automatically.

## Official sources used

1. https://investor.sebi.gov.in/exit_load.html (SEBI Investor)
2. https://www.hdfcfund.com/services/faqs/switch-related-faqs (HDFC MF, switch FAQs)
3. https://www.hdfcfund.com/services/faqs/redemption-related-faqs (HDFC MF, redemption FAQs)
4. https://www.hdfcfund.com/learn/blog/mutual-fund-fees-and-charges-india (HDFC MF, fees and charges guide)
5. https://www.sebi.gov.in/sebi_data/meetingfiles/sep-2025/1758696854726_1.pdf (SEBI board meeting paper, Sept 2025)

Last checked: 13 Dec 2026.

## Files

- `README.md` – this file
- `notebook.ipynb` – the Colab notebook (tagging, quote check, approval gate)
- `get_reviews.py` – review download
- `tagged_reviews_final.csv` – the 256 tagged reviews (sample data)
- `weekly_pulse.md` – the weekly pulse
- `fee_explainer.md` – the fee explainer
- `doc_entry.png`, `email_draft.png`, `approval_gate.png` – evidence screenshots

## Limitations

- **Vague reviews can be tagged differently between runs** (for example a review that only says "not working"). Rules, definitions with examples and a tie-break rule reduce this, and 5 rows were corrected by hand after checking. 146 reviews are "Praise / unclear" because many Play Store reviews are one-word comments.
- **Small sample and one source.** 256 Play Store reviews only. The per-version trend uses small counts and is a signal, not proof.
- **Thin fee signal** (see above).
- **Fee explainer is not financial advice.** It states facts from official pages, and rates and periods differ by scheme. The scheme's offer document or factsheet is the authority.
- **The 5% to 3% exit-load cap** that appears in news coverage is deliberately left out, because it was not confirmed in SEBI's own text.
- Model names change. This run used `gemini-3.5-flash-lite` on 13-14 Dec 2026.

## Privacy and secrets

No API key or webhook address is stored in the code, notebook or this repo. Both live only in Colab Secrets. The review data contains only date, rating, review text, thumbs-up count and app version. No reviewer names are included.
