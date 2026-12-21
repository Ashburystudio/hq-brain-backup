# Instagram numbers: one-time setup (Robert)

**What this gives you:** the Content Analyst (17) gets each post's numbers by itself, every day, for both accounts. You stop dropping numbers. It is read-only: it can look at numbers, it cannot post, comment, message or change anything.

**Time:** about 30 minutes once. After that nothing, unless the token lapses (see the end).

**Before you start:** each Instagram account must be a *professional* account (Business or Creator, free). Personal-type accounts don't work with this API. In the Instagram app: Settings, then Account type and tools, then switch to professional. Menu names change between app versions.

## Steps
1. Go to developers.facebook.com, log in, My Apps, **Create App**. Choose the **Business** type. Name it anything (for example "Ashbury numbers").
2. In the app dashboard, open **Instagram** then **API setup with Instagram business login** (left menu).
3. Permissions: use only **instagram_business_basic** and **instagram_business_manage_insights**. If the page lets you pick, tick just those two. Don't add publish, comments or messages. That keeps the token read-only.
4. Same page, "Generate access tokens": **Add account**, log in as the Instagram account, then **Generate token** next to it. If Meta says the account needs a role on the app, add it under App roles (Instagram tester) and accept the invite in the Instagram app. Copy the token. It lasts 60 days.
5. Double-click `ops\ig_connect.cmd` in Ashbury Studios. Type `ashbury`, press Enter, paste the token (nothing shows while you paste), Enter. It shows which @account the token belongs to, asks you to type `yes`, runs a test, and saves the token **outside the team folders**, in `C:\Users\Bots\.ashbury\instagram.json`. Never paste the token into a chat or a file in the team folders.
6. Repeat steps 4 and 5 for your personal account (type `personal`). One Meta app can hold both.
7. Double-click `ops\ig_schedule.cmd` once. It sets a daily task (10:07, or the next time the computer is on) and runs it once. Check `ops\logs\ig-schedule-last.txt`.
8. Tomorrow, open `results\fetch-last.txt`. It should say OK for each account. From then on 17 reads `results\metrics.csv` and says in each weekly note when the numbers were last fetched.

## What happens by itself
- Only posts made on or after the day you ran step 5 are tracked (older posts are ignored; to go further back, ask Claude to set an earlier start date).
- 17 links each new post to its row in the ledger. If it can't tell which film a post is, it asks you, and puts the post's link in the ledger so the fetch finds it.
- Each post gets numbers at about 2, 7, 14 and 30 days. Day 7 to 14 is what posts are compared at.
- The token refreshes itself about a month before it ends.

## Not automatic
- **Inquiries** (the Ashbury main number besides saves): Instagram doesn't give them to this read-only access. They come from Business's lead log or from you.
- If you type numbers in by hand, they are kept and shown, but a post whose first numbers come after day 14 is shown as "late" and not scored, because Instagram only shows totals so far.

## If it breaks
- `results\fetch-last.txt` says **TOKEN**: the token was rejected or ran out (for example the computer was off for a month). Do steps 4 and 5 again for that account.
- Test says **FAILED** at step 5: the token can see the account but not its numbers. In the Meta app turn on instagram_business_manage_insights, then make a new token.
- Numbers look wrong for average watch time: tell 17; the unit (milliseconds or seconds) is the one thing the docs don't state, and the script warns when it looks off.

## What is and isn't proven (as of 2026-11-28)
Tested: the script's own logic against a pretend Instagram (token refresh, linking, snapshot timing, unsupported numbers, expired token, no leaks). Not tested: the real Instagram API, the Meta dashboard steps above (written from Meta's documentation; wording may differ), and the Windows task (never run on your computer yet). Expect to fix a snag or two on first run; the log files say what happened.
