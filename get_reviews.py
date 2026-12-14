# Run on your own computer:
#   pip install google-play-scraper pandas
#   python get_reviews.py
#
# Step 1: run once as-is to see the app search results and pick the right app ID.
# Step 2: paste that ID into APP_ID below and run again to download the reviews.

from datetime import datetime, timedelta
import pandas as pd
from google_play_scraper import search, reviews, Sort

APP_NAME = "HDFC Mutual Fund"   # change if your Milestone 4 product was a different app
APP_ID = "com.hdfcfund.investor"  # official HDFC Mutual Fund app (Play Store)
WEEKS = 12

if not APP_ID:
    for r in search(APP_NAME, lang="en", country="in", n_hits=8):
        print(r["appId"], "|", r["title"], "|", r.get("developer"))
    raise SystemExit("\nPick the right appId above, set APP_ID, and run again.")

cutoff = datetime.now() - timedelta(weeks=WEEKS)
rows, token = [], None
while True:
    batch, token = reviews(
        APP_ID, lang="en", country="in",
        sort=Sort.NEWEST, count=200, continuation_token=token,
    )
    if not batch:
        break
    for b in batch:
        if b["at"] < cutoff:
            token = None
            break
        rows.append({
            "date": b["at"].date(),
            "rating": b["score"],
            "review": b["content"],
            "thumbs_up": b["thumbsUpCount"],
            "app_version": b.get("reviewCreatedVersion"),
        })
    if token is None:
        break

df = pd.DataFrame(rows).dropna(subset=["review"])
df = df[df["review"].str.strip() != ""]
df.to_csv("reviews.csv", index=False)
print(f"Saved {len(df)} reviews to reviews.csv")
