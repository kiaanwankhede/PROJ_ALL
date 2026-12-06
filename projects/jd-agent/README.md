# JD Agent: role-based JD assistant for SAP SuccessFactors

> One HR-owned master job description per job role, controlled versions for hiring managers on top, and job requisitions filled automatically without running AI again. Designed on SAP BTP around SuccessFactors, SAP AI Core and HANA Cloud.

## What's in this folder

| Path | What it is |
|---|---|
| [`design/index.html`](design/index.html) | **The project's page and full design document**, *Role-Based JD Assistant*, version 4.7 (28 November 2026), live at <https://kiaanwankhede.github.io/PROJ_ALL/projects/jd-agent/design/>. Five tabs: 1 client requirements, 2 details and validations, 3 Solution 1 (with Joule), 4 Solution 2 (SAP BTP without Joule, recommended), 5 Solution 3 (outside SAP). It is hand-written HTML in one self-contained file, so edit it directly; `proj.py` does not generate it (`page_mode` is `custom`). |
| [`mockups/index.html`](mockups/index.html) | **Clickable mock screens** of the JD Workbench, live at <https://kiaanwankhede.github.io/PROJ_ALL/projects/jd-agent/mockups/>. They cover every screen for the hiring manager, HR, the recruiter and the talent acquisition admin, plus the SuccessFactors home page, emails and a requisition, with a step-by-step walkthrough, and market research. Hand-written HTML |
| [`build/index.html`](build/index.html) | **Build plan** for Solution 2, live at <https://kiaanwankhede.github.io/PROJ_ALL/projects/jd-agent/build/>: 5 phases, AI first (the AI design, jd-ai on your laptop, jd-ai on BTP, the rest on BTP, SuccessFactors), as short mini steps: who does it, why, and how where needed. Generated from `build/src/` by `python3 projects/jd-agent/build/src/render.py`; edit `build/src/steps/plan.json`, not the HTML. |
| `index.html` | Forwards the old project address to `design/` |
| `README.md` | This summary of the design |
| `project.json` | The project's details for the hub |

The project used to live in its own repository, PROJ_JD, which held only the design document (`docs/index.html`). On 28 November 2026 that file was moved here, with **its full history of 13 commits** (version 1 to version 3.1). Run `git log --follow projects/jd-agent/design/index.html` to see them. **All further work on this project happens here.**

Everything below summarises the design document. The nine-step walk-through of Solution 2 follows the JD Agent Claude session's explanation of it (22–28 November 2026).

## The problem

- In SuccessFactors, each job role has one official description, its **job profile** in Job Profile Builder. When a recruiter opens a job requisition, SuccessFactors copies that profile onto it.
- SAP's own AI button, **Enhance Job Description**, rewrites one requisition at a time. You can't give it instructions, and the next requisition starts from scratch.
- **Hiring managers** want their own version, reused on all their requisitions. For example, the Pune manager wants to mention their team and "clean core".
- **HR** wants control: some parts, such as required skills and legal text, must not be changed by managers.

## The idea: three layers

1. **Master JD**: owned by HR, one per role. Some sections are locked.
2. **Manager's version**: a small list of changes on top of the master, like "track changes" in Word. It is stored as a patch, not a full copy, so it can be re-applied automatically when HR moves the master to a new version.
3. **The JD on each requisition**: master + the manager's changes + blanks filled from the requisition, such as `{location}` and `{salary_range}`.

AI runs **only when text is written or changed** (layers 1 and 2). Filling requisitions needs no AI, so it's fast and costs nothing.

## Eight design decisions

1. The role master lives in Job Profile Builder. SuccessFactors stays the system of record, while the assistant keeps versions and drafts. Edits made directly in SuccessFactors are imported every night.
2. Manager variants are patches stored in HANA Cloud. HR-locked sections can't be patched.
3. SuccessFactors copies the master into new requisitions itself. The assistant writes only when a variant, another language or a placeholder makes the requisition different, and never over a person's edit.
4. AI runs only when content is created: a draft, a refinement, a master change, a translation or a merge.
5. Joule is the conversation, and a signed-in review page is where things change. This is because SAP does not pass the user's identity to MCP servers.
6. Everything is keyed by SuccessFactors IDs. Names are used only for display, search and the JD text.
7. The requisition side sits behind an adapter: SuccessFactors Recruiting now, SmartRecruiters later.
8. Evidence is optional and governed: market benchmarks by default, past-hire patterns only after legal approval.

The version 2 review checked the first design against SAP's documentation again. **Seventeen findings** changed the solution.

## Three solutions

Each solution has its own tab in the design (tabs 3 to 5). The parts all three share are in tab 2.

| | 1 · With Joule | 2 · No Joule (SAP BTP) | 3 · Outside SAP |
|---|---|---|---|
| Where people draft | Joule chat | **JD Workbench**: a web page with an instruction box and quick asks like "Shorter" | Microsoft Teams bot |
| Where people approve | Review page | The same workbench | Workbench, as a Teams tab or in a browser |
| AI and database | SAP AI Core, HANA Cloud | SAP AI Core, HANA Cloud | Claude, PostgreSQL with pgvector (on Azure) |
| Biggest risk | Getting Joule Studio and its set-up | Managers have one more app to open | The service holds a key that can act as any SuccessFactors user |

**Chosen: Solution 2 first.** Solution 1 needs the same workbench anyway (it's the review page), so Joule can be added later without rework.

## Solution 2: how it works

**People:** hiring manager (writes their version), HR (owns the master and approves big changes), HR Head (approves master changes and market results), recruiter (creates requisitions in SuccessFactors, as today).

**Pieces:** SuccessFactors (already exists), the **JD Workbench** (a SAPUI5 app), a **CAP service** and an internal **Python AI service** (the three pieces to build, see below), plus SAP AI Core (writes text), HANA Cloud (versions, history and audit log) and Job Scheduling (timers), all on SAP BTP. Sign-in goes through IAS, the same sign-in SuccessFactors uses.

**The steps:**

1. **The problem and the idea**: the three layers above.
2. **The pieces**: who and what is involved.
3. **Where the JD is stored**: SuccessFactors holds the official current text. HANA holds the master versions, the managers' changes, which requisition got which JD, and the audit log, all by ID.
4. **A manager creates their version**: open the workbench from a SuccessFactors home-page quick link, type an instruction, and the AI drafts only the open sections. Checks run (locked parts untouched, required skills kept, no promises, inclusive language, length), and the AI fixes its own mistakes, at most twice, before the manager compares the draft with the master.
5. **Approve and apply**: a small change applies at once, and a big change waits for HR. The JD is built per requisition (blanks filled, each language, internal and external posting) and written to SuccessFactors. Jobs already posted are left for the recruiter.
6. **A new requisition is created**: the service hears about it, or checks every 10 minutes, and applies the manager's version. Hand-edited requisitions are left alone. No AI is needed.
7. **HR changes the master**: once the HR Head approves, managers' versions are moved onto the new master automatically, in parallel. Clashes go to the manager, unposted requisitions update, and posted ones wait for the recruiter.
8. **Background jobs**: every night, HR's direct edits in SuccessFactors become new master versions. Every quarter (and whenever HR runs it), a market check of similar postings keeps only counts (common skills, salary ranges); if fewer than 50 match, it widens the search within a budget. The HR Head approves new results.
9. **How it gets built**: see the delivery plan below.

## Solution 2: how it's built

Sections C3.1 to C3.7 in tab 4 of the design (versions 4.3 to 4.7).

- **App setup (C3.1): three layers.** A **SAPUI5 app** (the JD Workbench) calls only a **CAP service** (`jd-srv`, Node.js) through the SAP Application Router with IAS sign-in. The CAP service holds the business logic, the HANA tables and the calls to SuccessFactors. For every AI step it calls an **internal Python AI service** (`jd-ai`, FastAPI), the only part that calls SAP AI Core. The AI service is never exposed to the UI:
  - it has only an internal Cloud Foundry route, and a network policy lets only the CAP service reach it
  - every call needs a technical token (`AI.Invoke`)
  - it has no database or SuccessFactors access; its one outside call is a read-only search of the market data API, for market research
- **Why this split:** the UI never reaches the AI, CAP handles the SAP plumbing (sign-in, scopes, OData, HANA, calls as the user), and the AI work stays in Python where it can be tested and changed on its own. The cost is two services to run, and Solution 3 now shares only the AI service. Chosen on 28 November 2026 over a single Python service, a Python business layer, or CAP only.
- **Screens (C3.2):** people open the JD Workbench from a quick link on the SuccessFactors home page, a SuccessFactors to-do item or an email, with single sign-on. It has four pages: My roles and Draft for hiring managers, HR (approvals and the master editor), and the recruiter queue.
- **APIs (C3.3):** the SAPUI5 app calls the CAP service's OData V4 API, and every entity and action has a scope. CAP calls the internal AI API: `/ai/draft`, `/ai/merge`, `/ai/translate`, `/ai/check`, `/ai/research`, `/ai/embed` and `/ai/eval`. CAP also takes the SuccessFactors requisition events and the Job Scheduling jobs, and calls SuccessFactors OData V2 and email; the AI service calls the market data API, read-only. The names are a proposal. **Gaps found:** the design had no recruiter scope (now `JD.Recruiter`) and no HR Head scope (now `JD.HRHead`, for approving master changes and market results), and who may read the audit log is still to decide.
- **Database (C3.4):** SuccessFactors keeps the official text: masters in Job Profile Builder, and each requisition's own JD. HANA Cloud holds nine tables as a CDS model in an HDI container bound only to the CAP service: `ROLE_CACHE`, `JD_MASTER`, `JD_VARIANT`, `REQ_JD_LINK`, `MARKET_BENCHMARK`, `POSTING_SEEN`, `HIRE_PROFILE` (optional), `EVAL_RUN` and `AUDIT_LOG`. No candidate personal data is stored.
- **AI flows (C3.6, version 4.6):** three AI steps run as LangGraph graphs inside the AI service, because the next step depends on what the AI returned:
  - **G1, drafting with a self-check:** draft, check, and fix the AI's own rule breaks, at most twice and within 15 of FR-1's 20 seconds. It never rewrites what a person typed and never shrinks a change to avoid HR's approval; CAP runs the rule checks again before storing.
  - **G2, re-merge in parallel:** after a master change, one branch per manager's version (LangGraph `Send`), at most 5 at a time. The AI merges only sections both HR and the manager changed, and those versions go to the manager.
  - **G3, market research with a search step:** search the market data API (read-only), read postings into facts and, if fewer than 50 match, let the AI pick how to widen the search from allowed options (a similar title, a nearby city, a longer period), within 4 searches and 200 postings. The results wait for the HR Head.
  - Every model call still goes through AI Core orchestration. The graphs keep no state between requests, approvals stay in CAP rather than in LangGraph interrupts, and no traces leave the client's account (LangSmith off).
  - G1 and G2 are workflows the code controls; G3's widen step and G4's decision let the AI choose the next action, only from options the code offers. The other AI steps stay single calls.
- **Build plan (C3.7):** 5 phases, AI first: 1 the AI design (screens, approval flow, which graph runs when, each graph's nodes), 2 jd-ai on your laptop (a fake model first, then SAP AI Core; alongside, the BTP basics for AI Core and the SuccessFactors checks, S2 first), 3 jd-ai on BTP, 4 the rest on BTP (CAP service, screen, router, roles), 5 integration with SuccessFactors. Written as mini steps, one at a time, in the build plan (`build/`).

## Solution 2: who builds it

Four people implement Solution 2, one per layer (section C3.5 in tab 4 of the design, with each role's responsibilities, deliverables, skills, handovers and work per phase). It's a proposal to agree with the client.

| Role | Owns | Builds or configures | Involvement |
|---|---|---|---|
| SuccessFactors consultant | SuccessFactors set-up and its side of the integration | Job Profile Builder, requisition templates, permissions, events, quick link; real-tenant checks S1 to S9 | Part-time; heavy on the real tenant |
| SAP BTP developer | The platform and its security | Subaccount, IAS and XSUAA (including `AI.Invoke`), Application Router, destinations, HANA Cloud and AI Core instances, the AI service's private route, MTA and pipeline | Heavy in Sprint 0 and on the real tenant |
| CAP developer | The application, everything except the AI | `jd-srv` (CDS model, OData API, business rules, sync, SuccessFactors calls, notifications, audit log), the SAPUI5 workbench, the mock SuccessFactors | Full-time |
| AI developer (Python) | The AI and its quality | `jd-ai` (prompts, the three LangGraph flows, AI Core orchestration, AI checks, market research, embeddings, evaluation set) | Full-time in Sprint 0 and Phase 1; part-time after |

**The most important handover** is the contract between the CAP service and the AI service: the request and response JSON of each call, agreed by the end of Sprint 0. Long AI work, such as re-merging many versions after a master change, runs in the background rather than inside a user's request.

**Smallest team that works:** three people. One is a CAP developer who also does the BTP set-up, one an AI developer, and one a SuccessFactors consultant (part-time until the real tenant). For the 10 to 12 week plan, add a part-time BTP developer and a SAPUI5 developer for Phases 1 and 2.

## Rules for managers

| Section | What the manager can do |
|---|---|
| Summary, long description, team context | Rewrite freely |
| Nice-to-have skills | Add or remove |
| Responsibilities | Add only (HR's items can't be removed) |
| Education | Add a preferred qualification; can't remove or lower HR's minimum |
| Required skills, employment conditions, legal text | Locked |

- **Big change goes to HR:** less than about 85% similar to the master, or outside 70%–140% of its length. These are starting values that HR can tighten, or HR can send every change for approval.
- **FR-15, no promises:** a manager's version may describe the job (skills, education, experience, responsibilities, team) but never promise anything (bonuses, raises, ESOPs, perks, guaranteed promotion). It is enforced in three layers: the AI is told not to write it, a word list plus a short AI review checks the manager's changes, and **Approve and apply** is blocked until the sentence is removed. On a false alarm, the manager can click **Ask HR**. A promise typed directly into SuccessFactors is flagged to HR and the recruiter, usually within about 10 minutes.

## Requirements and measures

| Measure | Example target |
|---|---|
| Time to create a JD for a requisition | From about 2 hours to under 15 minutes |
| Requisitions using an approved role JD | 80% within 6 months of go-live |
| AI generations per requisition | 0 after the first approved version for that manager and role |
| JDs passing compliance checks before posting | 100% |
| Hiring-manager satisfaction with drafts | 4 out of 5 or higher in a quarterly survey |

The targets are examples to agree with the business. The design has 16 functional requirements, FR-1 to FR-16:
- drafting by instruction, the quarterly market benchmark, and past-hire patterns with legal approval
- applying one approved JD to many requisitions, per-manager versions, and HR master changes
- compliance checks, languages, the audit trail and reports
- internal and external postings, never overwriting a person's manual edit, and no promises in a manager's version
- market research run by HR, with new results used only after the HR Head approves them; the HR Head also approves master changes (FR-16)

**Out of scope:** posting to external job boards, screening or ranking candidates, setting salaries, and creating or changing job roles and families.

## Delivery plan

Development uses a SuccessFactors test instance from day one (assumed on 28 November 2026; before that the plan was mock-first). Each phase ends with a demo and a pass/fail test. The 25 build steps are in the [build guide](build/index.html).

| Phase | Length | What (Solution 2) |
|---|---|---|
| Sprint 0 | 1 week | The platform and the SuccessFactors connection, test data, the database, both services, sign-in and the first real AI call |
| Phase 1 | 4–5 weeks | Steps 4, 5 and 6 working |
| Phase 2 | 3 weeks | Step 7, the nightly job, a second language, internal and external postings |
| Phase 3 | 2–3 weeks | The market check |
| Go-live | | Real-tenant checks S1–S9 (they can start early on the test instance), test and production environments, acceptance tests |

## Costs

- SAP AI Core (Generative AI Hub) is charged in capacity units through BTP, but only for drafts, refinements, master changes, merges and evidence. The LangGraph flows add a bounded number of calls: a draft makes at most two extra calls for fixes, plus the short reviews, and a market research run at most 13 calls per role and city.
- The smallest HANA Cloud instance is enough for the MVP.
- For comparison, SAP's Enhance Job Description comes with **Joule Premium for HCM**: EUR 3.50 per SuccessFactors user up to 5,000 users, falling to EUR 0.70 above 75,000 (list price).
- The design's own takeaway: the custom build is not automatically cheaper. Its case is what SAP doesn't offer: instructions, role-level reuse, manager versions under HR control, importing outside edits, and evidence.

## SAP changes to watch

- SAP ended development of Intelligent Services, the source of the requisition events, on 13 November 2026, and recommends SAP Cloud Application Event Hub. Also, "Update of Job Requisition" fires only for approved or closed requisitions, so a brand-new requisition may only be picked up by the 10-minute poll.
- SuccessFactors no longer has home-page tiles, so the workbench opens from a home-page quick link.
- SAP removes the `/oauth/idp` token helper on 14 May 2027 (this affects Solution 3). Basic authentication for SuccessFactors APIs ends on 12 November 2027.

## Next steps

- **Where it stands (2 December 2026):** the design is at version 4.7, the clickable mock covers every screen, and the build is planned in 5 phases, AI first, written as mini steps one at a time; phase 1, the AI design, is written. No code yet.
- **Next:** phase 2, jd-ai on your laptop, one mini step at a time. Alongside: the BTP basics for AI Core (BTP developer) and the SuccessFactors checks, S2 first (SuccessFactors consultant).
- **Decisions for the client:** whether the quarterly market run reaches the HR Head as one batch; the original client brief, to add to tab 1. The other decisions the business must make are listed in tab 1 of the design.
- **Later:** code, when it starts, goes in subfolders here, `jd-ai/` and `jd-app/`, one per repository in the plan.

## Résumé bullet

Designed and built a role-based job-description assistant on SAP BTP for SuccessFactors: one HR-owned master per role, governed hiring-manager versions and AI-free requisition filling. It cut JD creation from [x] to [y] minutes across [n] requisitions, with [z]% passing compliance checks before posting.

Built the AI service in Python with LangGraph on SAP AI Core: a write-and-review flow in which an AI reviewer checks the changed sections and the AI fixes what it finds (at most two rounds, within a 20-second limit), a parallel re-merge of managers' versions after a master change, and a market research agent that widens its search within a fixed budget, run once per role and reused. Across [m] evaluation cases, drafts passing the review rose from [a]% at the first try to [b]% after the fixes, at [s] seconds per draft (95th percentile).

_Replace the placeholders in brackets ([x], [y], [n], [z], [m], [a], [b], [s]) with what you measure once it's built._

## Log

- 2026-11-22: Design document created; version 2 followed a review that changed 17 findings.
- 2026-11-22: Version 3 added the "Three solutions" tab and recommended Solution 2 (JD Agent session).
- 2026-11-26: Version 3.1 added rule FR-15 (no promises) and the scan for promises typed into SuccessFactors. The step-by-step walk-through of Solution 2 started.
- 2026-11-28: All 9 steps of Solution 2 listed; next is the deep dive into Step 4.
- 2026-11-28: Project added to the PROJ_ALL hub.
- 2026-11-28: PROJ_JD moved here in full: the design document (version 3.1) is now `design/index.html`, with its 13-commit history. PROJ_JD is no longer needed.
- 2026-11-28: Version 4: the design reorganised into five tabs (client requirements, details and validations, Solutions 1 to 3), with a compact header, an at-a-glance card and a nine-step summary of Solution 2. It is now the project's page on the hub.
- 2026-11-28: Version 4.2: Solution 2's app setup (no CAP; when CAP fits), screens, APIs and database (C3.1 to C3.4). Found two gaps: no scope for recruiters, and none for reading the audit log.
- 2026-11-28: Version 4.3: Solution 2 refined so the UI never calls the AI service directly. The SAPUI5 app calls a CAP service, which calls an internal Python AI service; the setup, APIs, database and team are updated to match.
- 2026-11-28: Version 4.4: C3.5 now covers only the four people who implement Solution 2 (SuccessFactors, BTP, CAP, AI): responsibilities, deliverables, skills, handovers and work per phase. Client roles were removed from the section.
- 2026-11-28: Clickable mock screens added (`mockups/`): every screen for each person, the SuccessFactors home page, emails and a requisition, with a step-by-step walkthrough of the whole story. Linked from the design's Screens section.
- 2026-11-28: Mock screens: added Market research (HR and the admin; run on demand, gaps against the master, pay, responsibilities), gap hints on the Draft page, and a walkthrough step. On-demand runs by HR and the admin are my proposal; the design says only "each quarter (or on demand)".
- 2026-11-28: Version 4.5 (decided): HR runs market research, and new results (on demand or quarterly) are used only after the HR Head approves them. The HR Head also approves every master change. New requirement FR-16 and scope `JD.HRHead`. The mock gets Nina Das (HR Head) and her approvals page.
- 2026-11-28: Version 4.6: three AI steps become LangGraph flows in the AI service (new section C3.6): G1 drafting with a self-check (at most 2 fixes, within FR-1's time), G2 re-merge in parallel, G3 market research with a widen step and a budget. The market data API moves from the CAP service to the AI service (read-only), and `/ai/research` replaces `/ai/extract`. LangGraph added to the AI developer's skills and to each phase's AI work.
- 2026-11-28: Mock screens for version 4.6: the Draft page shows what the AI fixed in its own draft (G1); after a master change, the clash shows the AI's proposed merge, and versions with no shared change move in code (G2); Market research has a Hyderabad search that had to widen, with each search and the AI's reason (G3). Settings shows the widening rules and the audit log each flow's steps. The walkthrough now has 21 steps.
- 2026-11-28: Version 4.7: the 25 build steps (C3.7) and the build guide (`build/`), with a beginner's walkthrough for every BTP, SuccessFactors and AI step and shorter notes for the CAP steps. Assumes a SuccessFactors test instance from day one.
- 2026-11-29: Build guide: line numbers in every step, code lines included, so a line can be quoted ("step 7, line 120"); a pill shows the line and the step's total while you scroll, and a switch turns them off. Fixed "Check:" lines, which the design's styles had split onto separate rows.
- 2026-11-29: The design is personal notes: removed version history, the version 2 review (R1, R2), the "new" tags and text written for other readers. Tab 1 now starts from the ask: SuccessFactors has one Enhance Job Description button and nothing else, so build something better; then what SuccessFactors does today and what better means, mapped to the requirements.
- 2026-11-29: Tab 1: a user flow above the functional requirements: five flows (a manager's version, a new requisition, changing a role's master, market research, settings and oversight), each step showing who does it, what happens and the requirements it covers; together they cover FR-1 to FR-16.
- 2026-11-29: Tab 1 shows SuccessFactors' Enhance Job Description dialog (the screen map with its numbered key, and links to SAP's real screenshots) under "SuccessFactors today: one button".
- 2026-11-29: Design header trimmed to notes: the "At a glance" box and the pitch line are gone; the title, the ✓/◐ key and links to the mock screens and the build guide stay.
- 2026-11-29: Highlights, Revisit flags, Marked only, My highlights and read aloud, as in MyNotes, on the design and the build guide (and every project page, from `assets/reader.js`); the design has line numbers per tab. Fixed a stray tag that pushed the rest of tab 1 onto every tab, and the build guide's role filter, which never hid anything.
- 2026-12-01: Build guide, Step 1 redone in mini steps as we go, short and in bullets (who, what, why, done when), in parts A to E (access, working area, sign-in and roles, database and AI, SuccessFactors). Step 1 shows only the mini steps agreed so far: A1 the client's BTP account, A2 admin access to IAS.
- 2026-12-02: Step 1's mini steps cut to one line each, with who does it: A1 log in to the BTP account with global admin rights; A2 admin access to IAS.
- 2026-12-02: Step 1's mini steps are plain bullets (no A1, A2 numbers). Added: SuccessFactors consultant gets access to Extension Center on the test system.
- 2026-12-02: Step 1: a why sub-point under the IAS access and Extension Center access bullets.
- 2026-12-02: Step 1, part A: five test users in SuccessFactors and IAS (hiring manager, HR, HR Head, recruiter, admin).
- 2026-12-02: Step 1, part A: a GitHub repository for the code, with admin rights.
- 2026-12-02: Step 1, part A: a shared password vault; the app gets its secrets from service bindings through VCAP_SERVICES, never from the vault.
- 2026-12-02: Step 1, part B: create the dev subaccount, jd-agent-dev.
- 2026-12-02: Step 1, part B: enable Cloud Foundry in the subaccount.
- 2026-12-02: Step 1, part B: create the space dev and add the team.
- 2026-12-02: Step 1, part B: install the cf CLI and log in to the dev space, with how (cf login --sso, cf target).
- 2026-12-02: Step 1, part B: entitlements (XSUAA, Destination, HANA Cloud and HDI, AI Core extended, Job Scheduling, about 4 GB memory).
- 2026-12-02: Step 1, part C: connect the subaccount to IAS (establish trust).
- 2026-12-02: Step 1, part C: IAS passes on each person's SuccessFactors user ID; no how for this and the IAS trust bullet.
- 2026-12-02: Step 1, part C: write xs-security.json (the app's roles), with a short example and what each part means.
- 2026-12-02: xs-security.json closed: Step 1 shows the complete file with the simple explanation. Decided: the admin (JD.Admin) reads the audit log, no separate auditor role; legal and data protection read it through an admin (design, mock and build guide updated).
- 2026-12-02: Decided: two repositories, because the CAP and AI teams are different: jd-app (screen, router, CAP service, xs-security.json, main mta.yaml) and jd-ai (the AI service, its own mta.yaml). Two MTAs, jd-app deployed first; the AI service uses jd-app's jd-uaa. Step 1 and the design updated; the mta.yaml split, the AI service's address for CAP and two pipelines come in later steps.
- 2026-12-02: Step 1, part C: the Application Router (front door) in jd-app: what it does, its folder and files, the first 2 lines of xs-app.json; its rules come next.
- 2026-12-02: New build plan, AI first, in 4 phases: 1 jd-ai on your laptop (fake model first, then SAP AI Core; alongside, the BTP basics for AI Core and the SuccessFactors checks, S2 first), 2 jd-ai on BTP, 3 the rest on BTP, 4 SuccessFactors. The build page shows only the plan's mini steps; the agreed Step 1 bullets moved into the phases, and the 25-step walkthroughs stay in build/src/steps as source material. Design C3.7 shows the phases.
- 2026-12-02: Phase 1: install Python 3.12 and Git on your laptop (AI developer).
- 2026-12-02: Phase 1: clone jd-ai and create a virtual environment (with how).
- 2026-12-02: Phase 1: requirements.txt with the packages (fastapi, uvicorn).
- 2026-12-02: AI features agreed, first part of phase 1 with the screen and the flow: the JD shown by its SuccessFactors sections (current next to proposed, accept or discard each); one prompt for the whole JD, the AI picks the sections unless named; enrich or rewrite with market research; G3 an agent, once per role, saved and reused; G1 write and review with an AI reviewer, no rules in code, at most 2 fixes; LangGraph, no LangChain.
- 2026-12-02: Phase 1, AI features: tools instead of rules for the SuccessFactors limits (the reviewer's `count_bytes`, the writer's `search_library`; locked sections never go to the AI). When the reviewer finds a problem: fixed ones are listed, asked-for but not allowed is left out with the reason, and a problem left after 2 fixes turns Accept off until the text is changed or HR overrules (audit log). Approvals kept from tab 1: a manager's version needs the HR business partner only for a big change; master changes and market research results need the HR Head. Each image now sits under its bullet.
- 2026-12-02: Design updated to the agreed AI design: C3.6 G1 is now write and review (the writer searches the library with a tool, an AI reviewer counts bytes with a tool, no rules in code, Accept off for a problem left); D6 has the reviewer's checklist instead of the word list, and the system prompt's modes are prompt, enrich and rewrite; CAP no longer runs rule checks (components, APIs, team). The mock's check notes name the AI reviewer.
- 2026-12-02: Phase 1, AI features: the reviewer's checklist (6 checks); G4, an approval agent for all three cases (a manager's version to the HR business partner, a master change or new research results to the HR Head) only when needed, with the reason; it compares with the original every time; approvers give a reason too, and the audit log keeps both reasons and the policy version; the HR Head owns the policy, legal approves changes. The reviewer and G4 run on a different model from the writer. No locked sections: a change to the legal text always goes to HR. Speed: 20 seconds, measured in phase 1.
- 2026-12-02: Design updated to match: tab 1 (roles, flows, FR-1, FR-5, FR-6, FR-11, FR-16: the HR Head approves master changes and research results only when the approval agent sends them); no locked sections anywhere (JD model, patch policy, prompts, screens); D6 has the approval prompt (G4) in place of the deviation thresholds, and the reviewer now gets what was left out; D5 keeps both reasons and the policy version (AUDIT_LOG, APPROVAL_POLICY); /ai/approval in the APIs; G4 in C3.6.
- 2026-12-02: Mock screens follow: no locked sections (sections marked "Changes go to HR" instead); the approval agent's reason on Apply, in the HR and HR Head approvals, the master change and market research; approvers must give a reason to approve or reject, and it goes in the audit log; the reviewer's sample problems use the byte count; settings show the approval policy text instead of section rules and similarity thresholds; the walkthrough is updated.
- 2026-12-02: Phase 1 now starts with Step 1, the AI design: the four screens (JD by sections, reviewer problems, approve and apply, market research), the approval flow, LangGraph in short (state, node, edge, conditional edge, tool; workflow or agent), then G1, G3, G4 and G2, each with its graph and every node's input, work, output and model, and models, speed and cost. Step 2 is setting up jd-ai on the laptop. The build page can now group parts and nest sub-points. Design C3.6: every tool is read-only; G4's limit is 3 tool rounds.
- 2026-12-02: Phone reading: the G1, G4 and G2 graphs are drawn top to bottom (G1 and G4 at phone width), the LangGraph explainer uses the vertical G1, and on phones each picture says it opens full size on tap.
- 2026-12-02: The AI design is its own first tab; the other phases move one place right (2 jd-ai on your laptop, 3 jd-ai on BTP, 4 the rest on BTP, 5 SuccessFactors). The general LangGraph explanation is gone; instead: which graph runs when (with each jd-ai endpoint), and for G1, G3, G4 and G2 the state, routing and wiring code and every node's reads, inside steps, writes and model. Design C3.7 and its links follow the new numbers.
- 2026-12-03: Tab 1 gaps closed: G3 gets a patterns node (code counts the shares, AI groups responsibility themes, labels market standard and differentiators, finds gaps and rare items against the master), and G1 gets only the approved patterns; count drops duplicate postings and counts each employer once per title; research runs as a background job; G4 also sees what HR last approved and has compare_results for research; a manager's confirmed merge goes through G4; G1 streams its progress; the flow shows /ai/check for a person's edits and hand edits and /ai/translate with a review of each translation; past-hire patterns are an optional input; every AI node has its answer format; a new part covers retries, content filter blocks, prompts and tests; two more reviewer checks (placeholders, audiences). G3, G4 and the flow pictures are redrawn.
- 2026-12-03: The patterns node spelled out: code counts the skill shares, applies the Settings thresholds, finds skill gaps and rare items by exact library match, and works out experience, work model and pay; one AI call groups the responsibility phrases into themes and answers with the posting IDs behind each, so code counts the theme shares. Picture of the inside added.
- 2026-12-03: Research for a redesign of the graphs: how comparable JD products work (Textio, Datapeople, Workday, LinkedIn, SuccessFactors, SmartRecruiters, Eightfold, Beamery, Phenom, Greenhouse, Lightcast, open-source demos) and which LangGraph patterns fit each graph, with sources, in `build/src/research/`. Tab 1 stays as it is until the redesign is agreed.
- 2026-12-06: The LangGraph flows are being redesigned node by node, every decision mine. Apply my prompt is done: write (AI, picks the sections and writes them in one call, 9 rules in its system prompt, tool check_draft at most once) → check (code: size, words to avoid) → review (AI, another vendor's model, the whole JD, problems only, always runs) → fix once (AI, only the sections with problems) → check → review → end. All sections are free text (no library); the Header and Footer are fixed, and only HR changes them in SuccessFactors. A problem left keeps Accept off, HR can overrule judgment problems only, and the prompt box comes pre-filled to fix it; a second prompt works on the current draft. Build plan tab 1 now holds this flow in place of the old G1–G4 parts; design C3.6 is a summary that links to it.
- 2026-12-06: Mock screens follow Apply my prompt: Header and Footer are shown as fixed sections; the checks are split into check (code: size, words to avoid) and review (another vendor's model); one fix; each changed section shows Accept, off while a problem is left; the prompt box comes pre-filled to fix it, and Draft with it clears the problem; "Ask HR to overrule" is for judgment problems only. The walkthrough follows.
- 2026-12-06: A manager's own edit is designed: any section except the Header and Footer can be edited by hand; code checks size and words to avoid while typing; Save my work runs check and one AI review of the whole JD (rules 1 and 7 skipped); a problem is only shown, never rewritten by the AI; Apply or Approve with unsaved edits saves and checks them first. In tab 1 (with the open list now its own part), in design C3.6, and in the mock: Edit per section, a live byte counter and words-to-avoid warning, Save my work, and a walkthrough step.
- 2026-12-06: When something fails, decided one scenario at a time: temporary errors retried twice (1 s, 2 s); timeouts of 20 s (write, fix) and 15 s (review), retried once; content filter blocks never retried, and the manager sees what was blocked; every answer is a Pydantic model, with one re-ask on a wrong format; write fails: nothing changes, Try again; review fails: the draft is shown with Accept off until Check again; fix fails: the problems become problems left; no LangGraph checkpointer. jd-ai keeps its own run log (every step and failure, no JD text) in PostgreSQL on SAP BTP, linked to the audit log by run ID. In tab 1, design C3.6, tab 4 (app setup) and D5 (ai_step_log, AUDIT_LOG.RUN_ID), and in the mock: Write fails, Review fails and Filter blocks demos, and a walkthrough step.
- 2026-12-06: Speed target for Apply my prompt: 9 in 10 runs within 20 seconds without a fix, 30 seconds with one, measured in phase 2 on real prompts. What the screen shows while the AI works is left for the end.
- 2026-12-06: No approval for a manager's version: Approve, their sign-off, writes it to all their requisitions at once. The manager owns the hire, so requirements such as experience are their call; pay and grade stay on the requisition; HR owns the master and the rules, overrules false alarms and can read the audit log. No approval agent: considered as a workflow, then dropped, as the review before Approve already stops text that can't be used. Guardrails instead, with 10 rules: rule 2 now also bans threats, rule 3 covers every protected group, and rule 10 bans personal data (code finds phone numbers and emails, review flags people's names). In tab 1 (new parts Approve and Guardrails; the old approval flow removed; every node picture redrawn for the 10 rules), design C3.6, and the mock: no HR approvals page, Approve writes straight to the requisitions, the new checks, the rules in Settings, and a 21-step walkthrough.
- 2026-11-28: Solution 2 deep dive started. Version 4.1 adds who is needed (now section C3.5 in tab 4): the build team, when each role is needed, the client team and the smallest team that works.
