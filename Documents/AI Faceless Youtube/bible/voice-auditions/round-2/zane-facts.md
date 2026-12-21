# Zane - Calm, Suspenseful Storyteller: API facts (2026-11-18)

Source: ElevenLabs `GET /v1/shared-voices` (voice `G4MBEL8urIiRY12lcDzS`, public owner id `7398804d9eaf2f463899a907587c33a390591775784f87857b6d0e1e4e3e66f6`) and `GET /v1/user/subscription`. Only fields the API returned; anything else is "not available".

| Fact | Value |
|---|---|
| Users who added it (`cloned_by_count`) | 16,953 |
| Characters generated, last 1 year (`usage_character_count_1y`) | 31,897,205 |
| Characters generated, last 7 days (`usage_character_count_7d`) | 2,178,151 |
| Characters generated via Play/API, last 1 year (`play_api_usage_character_count_1y`) | 82,372,594 |
| Category / listing date | high_quality; listed 2025-08-05 (`date_unix` 1754387633) |
| Listing | British (en-GB), male, middle aged, "deep", use case narrative_story. Description names YouTube as a target platform. |
| Notice period if the owner stops sharing (`notice_period`) | 730 days |
| Share rate / free users allowed | rate 1.0; `free_users_allowed` true |
| Model listed as verified for this voice | `eleven_v4_turbo` is in its verified list |
| Commercial use on our plan | Not available as a field in the voice data. The voice is `free_users_allowed: true` (so it is usable on every tier, ours included). The commercial-use terms are the plan's, not the voice's; the plan below is a paid tier. Confirm in ElevenLabs terms before G4; I did not read them. |
| Our plan | `creator` (monthly, status active, no pending change, no open invoices) |
| Characters this period | 246,445 limit; 1,826 used before this render (the API's count also includes round-1 and checks) |
| Voice slots | 0 of 30 used (Zane is added via the library, shown `is_added_by_user: true`) |

Read: very common (about 17k adders, ~32M characters in a year), so other YouTube channels likely use the same voice. If the owner wants a distinct channel sound, that is the trade-off. The 730-day notice period means a 2-year warning before the voice could be removed.
