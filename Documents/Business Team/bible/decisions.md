# Decision log

Newest first. Only the Chief of Staff adds entries, and only for decisions Robert stated in chat. Each entry: date, decision, why, what it changes. To reverse a decision, add a new entry. Don't edit old ones.

## 2026-11-22 — Team setup

**D-001. Robert's AI clone runs the personal account. This overrides brief §4 ("No AI clone").** Robert decided in chat: the clone, built from his own face, voice, and approved words, runs `Robert Lastname | Ashbury Studio` and grows its following. The purpose is proof. Ashbury will sell clone projects to clients, so the account has to show that a well-run clone grows an audience while the founder spends his time elsewhere. Rules that come with it:
- **Always disclosed.** The bio, the pinned post, and every post say the account is run by Robert's AI clone, and each platform's AI-content label is switched on. The clone never claims or implies it is human and never denies being AI. The disclosure is the proof, so hiding it would defeat the purpose.
- **Robert stays the approver.** The clone drafts and produces everything. Robert approves at G4 in one weekly session. Autonomy grows only through the ladder in the `founder-clone` skill.
- **Measured from day one,** so the result can become a case study: Robert's hours per week on social, followers, saves, shares, profile visits, site clicks, and inquiries, against a baseline taken before launch.
- **The Ashbury account and client films stay human-directed** and follow the brief unchanged.
- Risk on record: brief §4 warned that a clone could undercut a luxury buyer's trust in the director. Brand Strategist and Finance watch for it (inquiry quality from luxury brands) in the monthly review.
- To update `bible/ashbury-brief.md` §4 and §6 to match, Robert says "confirmed" to the proposed edit in the G1 packet for the clone build.

Other conflicts with the earlier strategy notes (AI business roadmap, AI employee architecture), where the Ashbury brief wins:
- **Spec films stay as the portfolio** (brief §2 "Now"). The roadmap's "avoid spec ads" is read as: spec films are portfolio and outreach assets, not the whole content strategy. Content is films plus breakdowns, studies, and director's notes (`plans/content-plan.md`).
- **Audience is luxury brand marketers** spending about $2k–$100k a month (brief §1), not general founders.

**D-002. Public specs use fictional brands.** Real-brand specs are private outreach assets labeled "Spec film. Not commissioned by [Brand]." (AGENTS.md §3). Open for Robert to revisit: posting labeled real-brand specs publicly for reach.

**D-003. Platform.** MausBot is the team shell (one chat per bot, routines, mixed engines). Bots that use skills or files run on the Claude Code engine with their team's folder as the working folder (D-011). The folder is the master copy because MausBot has no team export. `ops/build_claude_agents.py` turns the bot files into Claude Code subagents as a fallback.

**D-004. Separate folder and account.** Ashbury runs from its own folders (two since D-011) in the **Bots** Windows account, separate from the YouTube channel folder. Client folders never go to Tier C (free-tier) engines.

**D-005. Team shape.** 15 bots (14 + Clone Producer, added for D-001). Folded in instead of separate bots: Security/permissions → AGENTS.md §3–5, owned by Ops; Performance reporting → Finance & Analytics; QA and rights review → one auditor bot with two passes; Ashbury Originals → a workflow run by the existing production bots (split into its own Development bot when episodic work starts).

**D-006. The meme account stays outside this team.** It is unlinked from Ashbury by design (brief §4). No Ashbury bot drafts for it, tags it, or stores its logins.

**D-008. Two teams.** Business team led by 00 Chief of Staff; Studio team led by 15 Studio Director (new), who plans and directs every production. QA stays independent and checks both. (AGENTS.md §1a.)

**D-009. The studio learns Robert's taste and earns autonomy.** Every change Robert makes is logged with his reason, turned into rules and examples (`taste/` in the Studio folder), and read before every job. Robert raises the autonomy level one step at a time based on the numbers. Own content can reach spot-check only; **client films always keep Robert's final approval (G3).** Robert's goal: no monitoring needed except by choice.

**D-010. (Superseded by D-011.) One folder, two team subfolders** (Robert, 2026-11-22). Everything stays in `C:\Users\Bots\Documents\Ashbury Studios`: shared files at the top (rules, `bible/`, `plans/`, skills, `ops/`), the Business team in `business/`, the Studio team in `studio/` (`TEAMS.md`). Every bot's working folder is the top folder. Each team stays in its subfolder; leads hand work over by dropping a message in the other team's `inbox/`. One graphify map and one weekly task cover both. Film research and G1 cost estimates belong to the Studio (05, 15); QA checks Business drafts by `qa-request`. (Robert first asked for a separate Business Team folder, then chose subfolders once he saw the teams need to stay connected. The empty `Documents\Business Team` folder isn't used.)

**D-011. Two folders, one per team** (Robert, 2026-11-26). The Business team works in `C:\Users\Bots\Documents\Business Team`. The Studio team makes every production, including content that has nothing to do with the business side, and works in `C:\Users\Bots\Documents\Ashbury Studios`. Each folder is self-contained: its own `AGENTS.md`, `TEAM.md`, skills, graph map, and backup. The only bridge is the relay (`ops/relay.py`, task "Ashbury relay", every 5 minutes): a team writes a message into its `outbox/`; the relay puts it in the other team's `inbox/` and keeps the Studio's read-only copies of the shared files up to date. Business Team holds the master copy of the shared files: rules, brand brief, this log, the content plan, and four shared skills (list in `TEAMS.md`). Nobody opens the other team's folder. Everything else in D-010 about who owns what still holds.

**D-007. Clone projects become an Ashbury offer** once the personal account has 90 days of measured results. The offer's scope, price, and audience (for example, founders of luxury brands) are defined after that, from real numbers. Until then, nothing public sells a clone service.

**D-012. Robert's creative skills are the Studio's creative engine** (Robert, 2026-11-28). Short-drama idea bank and screenwriter, cinematic-shorts, outfit-designer, location-prompter, image-prompter-2 and video-prompter-2 are installed in the Studio folder and kept as written. `creative-pipeline` says which bot uses which, and where the Ashbury defaults apply (D-014).

**D-013. A Technique Scout works beside the Studio** (Robert, 2026-11-28). Bot 16 researches competitors' methods and new tools, keeps `lab/`, and proposes tested changes. It edits no other file and spends nothing. Its proposals are applied after Robert says "confirmed".

**D-014. The Ashbury look is a default, and exploring is a principle that Robert directs** (Robert, 2026-11-28). Pieces don't all have to follow the Ashbury look and sound; a piece explores when he says so. A piece's brief names what it departs from, and Robert approves that with the idea at G1. Hard limits (AGENTS.md §3), rights and safety, a client's own brief and the clone disclosure don't move.

**D-015. Robert is in at the start and the end** (Robert, 2026-11-28). He confirms every idea and story before it begins (G1), can interrupt or add ideas at any time, and approves or changes the final (G3). Own content stops at autonomy Level 2. The studio learns from every pick and change he makes. A Content Analyst (17) tracks how posted content does and feeds lessons back into the ideas.

## Open (Robert to decide; bots use the default until then)
| Item | Default until decided |
|---|---|
| Headline with or without "AI" in outreach | Test both (brief §7). Sales Lead alternates and logs replies. Working site line set in D-024 |
| Accent: Foxfire vs Noctiluca vs Ultraviolet | Foxfire |
| Display face | Instrument Serif |
| Turnaround promise | No turnaround promise in any draft. Prices and tiers are set in D-024 |
| Final personal-account handle | Write `[handle]` in drafts |
| Per-film credit cap | Finance proposes at G1; Robert sets it |
| Model per bot | Tiers in `bots/README.md` |

**D-016. Content numbers are fetched, not dropped** (Robert, 2026-11-28). 17 reads post numbers from Instagram through a read-only script that runs daily; Robert sets it up once and only types in what it can't see (inquiries) or when it is down. Exploring is directed by Robert alone; the studio has no explore quota. He starts a project by asking 05 for ideas, refines, then gives the go.

**D-017. The Studio stands on its own, with a Critic and hands-off jobs** (Robert, 2026-11-29). Ashbury Studios works for Robert on whatever he wants; his own projects never go through Business (no `release` or `costs` message; he posts them himself). 18 Critic reviews creative quality at four checkpoints (story, stills, takes, cut) and sends work back until it is at a high level; 13 QA stays the final check on rights, claims and specs. When Robert asks for a job "hands-off", his request is G1 and 18 and 13 stand in for G2 and G3; a job that can't reach the bar goes on HOLD, nothing is posted, and client films and clone content are never hands-off.

**D-018. QA is easy-going on Robert's own projects** (Robert, 2026-11-29). For his own shorts, series, studies and hands-off jobs, 13 QA blocks only direct copying of a protected work, a real person used without consent, or lifting from a movie, show or game; the safety items stay (anything sexual, a character who could read under 18, graphic violence, client-confidential material). Everything else is a fix or a note, and the score is advice. Client films, Ashbury posts and business drafts keep the full hard-fail list and the 85 pass mark. Any block goes to Robert with its reason the same session.

**D-019. Bots never buy anything** (Robert, 2026-11-29). No credit packs or top-ups, plan or subscription changes, GPU rentals, ads, stock assets, domains, or anything with a price. A bot that needs something paid for stops and tells Robert what and why; he buys it. Spending credits already on the account, inside the approved cap, is not buying. AGENTS.md §3 holds the rule for both teams.

**D-020. A radar for jobs, gigs and cash contests, and a browser for research** (Robert, 2026-12-05). 01 Research Analyst runs a twice-weekly radar (`workflows/job-radar.md`): legit AI studio and agency jobs and gigs, and AI film and creative contests, **cash-prize contests first** (Chroma Awards, Higgsfield contests, Runway AIF and the like). Radar files in `market/radar/` are temporary (jobs leave after 14 days, contests after their deadline) and never mapped by graphify; only patterns are kept (`market/portfolio-gaps.md`). Robert decides what to pursue or enter and sends or submits everything himself; a contest entry is a Studio project. 01 may use the Obscura browser (`workflows/web-browsing.md`), connected to the Business folder only: no stealth, no proxies, stop at any block, login or CAPTCHA. Outreach prospects now come from named sources with ad evidence in each dossier.

**D-021. The contest radar catches every AI contest that pays cash** (Robert, 2026-12-05). Any AI contest with money counts, whatever the format (film, ads, auditions, images, apps), not only film. Each run 01 does a prize sweep (dated web searches), an organizer sweep (`market/contest-sources.md`, including their recent X posts, never logged in) and only then the aggregators, which lag. A contest is listed as open only after its deadline is read on the organizer's page; otherwise it is `unverified`. Every open cash contest is logged whatever its grade; **BIG** ones ($25k+ pool or $10k+ top prize) are logged the run they're found, even unverified, and lead the report. A contest Robert finds that the radar missed is logged in the Misses section of contest-sources.md with its fix. A short daily prize sweep runs between the twice-weekly radars. Trigger: the radar listed the closed Higgsfield Talent Contest as open and missed Magnific x Kling's $50k Santa audition contest.

**D-022. The contest list is a web page, not Excel** (Robert, 2026-12-05). Robert has no Excel. After each radar run or purge, `py ops/contests_page.py` rebuilds `market/radar/contests.html` from `contests.csv`, and the weekly refresh does it too. The radar report ends with the page path. `contests.csv` stays the bots' working file.

**D-023. Ashbury has a default look, not one look; viral skeletons are fair game** (Robert, 2026-12-06). "One light in the dark" is Ashbury's default look and its own identity (logo, site, decks), not a limit on the work. For a client Ashbury makes whatever the brief calls for, in any style, and copies a viral ad's skeleton (topic, format, hook) when it's a good idea, never its footage, audio, script, text or faces. "No trends" is gone from the brief, the content plan, 02, the competitor, sales and outreach rules, and the Studio's shot, edit and taste defaults; a client brief or a chosen skeleton overrides the defaults and the film's Look and sound line names what changes. New in the Studio: `viral/` and `workflows/viral-breakdown.md` (Robert drops viral videos, 17 Content Analyst breaks them into topic, format and hook, and translates them into Ashbury ideas for 05).

**D-024. The offer: one studio, a Systems block, any brand that can pay** (Robert, 2026-12-06).
- **Who:** luxury brands stay the main target, but Ashbury works with any brand that can pay. The work is made to luxury standards whoever the client is. Working site headline: "AI cinematic studio." with the line "Films, campaigns and content, made to luxury standards." (replaces "AI cinematic studio for luxury brands." on the site; outreach still tests with and without "AI").
- **Studio services:** commercials; brand films; social and performance content; product and campaign imagery; digital ambassadors; episodic brand entertainment; special productions ($25,000 to $100,000+, scoped individually).
- **Partnerships** (three-month start, capacity and deliverables agreed before work): Essential from $3,000/month, Premium from $6,000/month, Signature from $10,000/month. These may appear on the site and in proposals. Cold outreach still names no price; prices come after a call.
- **Ashbury Systems:** AI agent teams, workflow automation, and marketing and content systems, sold through a separate discovery and proposal, never at a published price. On the site it is one text-only block on the homepage (no page of its own), so clients know it exists before Robert asks. Flagship: an AI marketing team modelled on Ashbury's own bots. Digital ambassadors and product imagery are Studio services, not Systems. Customer-facing bots Ashbury builds say they are AI by default (EU AI Act Article 50). Sales rule: raise Systems only when a client shows a real need; if they're not interested, drop it.
- **Disclosure:** Ashbury doesn't police how clients publish. The contract makes publishing compliance the client's (`client-delivery/templates/contract-clauses.md`), and Ashbury looks out for them: when a delivery shows a synthetic person or a realistic likeness, 13 QA flags it and 04's delivery note names the disclosure rules that may apply (New York's synthetic performer law since June 9, 2026; the EU AI Act) and offers to add a label at no charge. Not legal advice; Robert has a lawyer review the contract template before the first signed client.
- **Fiverr:** if Robert uses it, it's his own freelancer profile, not an Ashbury listing; it doesn't change Ashbury's prices.
- **First client:** the Business team's job now is landing Ashbury's first client. The first outreach cycle targets watch brands, the vertical with a finished proof piece.

