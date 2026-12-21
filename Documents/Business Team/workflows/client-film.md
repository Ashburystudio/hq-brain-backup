# Workflow: client film (Business side)

The Studio makes the film (its own folder, `Ashbury Studios`, and its own workflow). Business owns everything with the client.

## Before production: onboarding (04 Client Success)
1. Robert confirms the deal is signed (the bots never decide that).
2. 04 creates `clients/<client-slug>/` and fills `intake.md` (client-delivery skill): contacts, approver, assets, brand rules, legal lines, deadlines, revision rounds, delivery formats, usage rights.
3. 04 writes the **client brief**: only what production needs (brand rules, product facts, assets, deliverables, usage rights, revision rounds, deadlines). No contract, prices, or contact details.
4. 00 sends it to the Studio as an `order` (`TEAMS.md`), written to `outbox/` with the brand assets in a folder next to it (`<same-name>-assets/`); run `py ops/relay.py` to deliver.

## During production
- Client reviews after the Studio's G1 and G3: 04 drafts the review request for Robert to send, collects notes, and 00 sends them to the Studio as a `request`. 04 tracks rounds in `clients/<slug>/revisions.md`.
- Anything outside the contract becomes `memos/<client>-scope-<date>.md` for Robert. Never agree to it.

## Delivery and after
- The Studio sends a `release` message. 04 drafts the delivery note; 00 puts it in the G4 packet; Robert sends it.
- Feedback request at delivery + 7 days (04). Feedback goes to `clients/<slug>/feedback.md`, and the craft parts go to the Studio as a `request` so it can learn from them.
- 12 records cost (from the Studio's `costs` message), price, and margin per film and per client.
- Case studies only with written permission recorded in `intake.md`.
