# Gift film shop (local test version, 2026-12-23)
- `prices.js`: lengths, extras and bundle; `node test_prices.js` checks them. The real checkout must recalculate prices on the server.
- `index.html`: sales page and 6-step quiz. Each of the 16 occasions has its own painted cast and pet; keep a broad mix across the whole page (Robert, 2026-12-23), and never show the same couple twice in one section (originals in `covers_src/`). The customer posts section stays hidden until `POSTS` holds real ones. Reviews stay hidden until `REVIEWS` holds 5 real ones; the average counts all of them, good and bad. `?demo` shows the layout with labelled examples. Version 1 is in `../_trash/2026-12-23-gift_film_shop-v1/`. Ends by saving `order.json`; no payment, upload or email is connected.
- `seasons.js`: themes, dates and wording. The page changes by itself. Preview any season with `?season=easter`, `mothers`, `fathers`, `anniversary`, `halloween`, `thanksgiving`, `christmas`, `valentines`.
- `node test_seasons.js` checks the calendar.
- Run: `python -m http.server 8123 --bind 127.0.0.1` in this folder.
- Still needed: shop name and web address, Stripe checkout, private photo storage, free poster, approval emails, privacy and refund pages, top-of-page season pictures (these still borrow scenes from the Valentine's films), storybook PDF. The promised times and refund terms are proposals; Robert must approve them before launch.

## Asking for reviews
Send to EVERY customer 2 days after delivery, happy or not. No reward, and never ask for 5 stars or only write to happy buyers: Trustpilot's guidelines ban both. The $10 reward is for the private survey only and goes in a different email.

> Subject: How was your film?
>
> Hi [first name], thank you for letting us paint your story. Would you leave an honest review? It takes about a minute and helps the next family decide: [review link]
>
> If anything is wrong with your film, reply here and we will fix it or refund you.

Robert opens the Trustpilot account. Raise the score by fixing problems fast, not by choosing who gets asked.
