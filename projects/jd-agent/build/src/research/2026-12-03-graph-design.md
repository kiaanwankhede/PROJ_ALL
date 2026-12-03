# Research for the graph redesign (3 Dec 2026)

Source material for tab 1, not shown on the page. Vendor numbers are the vendors' own claims.

## Comparable products

- **Textio**: drafts a post "from just a few details"; the Textio Score predicts who will apply; gender meter, age graph, brand guidance, a JD library with statuses; data: "millions of real hiring outcomes". <https://textio.com/recruiting>
  - 2016, 50M postings: fixed-mindset phrases ("best and brightest") took 11 times longer to fill. <https://fortune.com/2016/11/11/hire-women-textio/>
  - 2017: best length 300–700 words, about a third in bullets. <https://textio.com/blog/how-to-write-your-best-job-post-ever-part-2>
  - 2023: more specific ChatGPT prompts gave more race and age bias; ChatGPT accepted most problematic prompts. <https://textio.com/blog/chatgpt-writes-job-posts>
- **Datapeople** (Payscale since Sep 2025): first-draft AI, a guidance and compliance AI (pay transparency, DEI, EVP), policy and style guides, pre-approved templates; "over 100 million jobs and outcomes". <https://datapeople.io/>
  - Flags posts with no salary. <https://www.hr-brew.com/stories/2025/09/16/payscale-acquires-datapeople>
  - Candidate pool size estimator: how common the role's mix of attributes is within 40 miles; "Small" signals over-qualification, often from preferred qualifications. <https://help.datapeople.io/article/235-candidate-pool-size-estimator>
  - 2021: "Senior" in analyst titles meant 29% fewer applicants, 27% fewer women. <https://news.marketersmedia.com/datapeople-research-reveals-negative-impact-of-senior-in-job-titles/89041597>
- **Workday Recruiting**: "Generate with AI" on the requisition's Job Description field and on job profiles, from title, company and skills; "first drafts". No market data or bias check found. <https://doc.workday.com/admin-guide/en-us/human-capital-management/recruiting/job-requisitions-for-recruiting/steps--set-up-generate-job-description-for-job-req.html>, <https://techcrunch.com/2023/09/27/workday-unveils-new-hr-focused-generative-ai-features/>
- **LinkedIn**: drafts JDs from title, company, job type and location (2023); turns the JD into qualifications and sorts applicants by must-haves; Hiring Assistant (Sep 2025) turns "scrappy notes" into JDs. Data source not stated. <https://business.linkedin.com/hire/post-jobs/ai-assistant>, <https://techcrunch.com/2024/10/29/linkedin-launches-its-first-ai-agent-to-take-on-the-role-of-job-recruiters>
- **SAP SuccessFactors**: "Enhance Job Description" on the requisition's Job Profile tab; admin-chosen fields plus the internal JD and title; skips header, footer and interview questions; needs AI Units (KBAs 3529402, 3609932); German came back in English until a prompt fix (KBA 3564632). AI skills validation feeds applicant matching (KBA 3524927), rerun only on posting (KBA 3527071). No AI drafting found in Job Profile Builder. sap.com refused the fetch (403): this rests on KBAs and search text.
- **SmartRecruiters** (SAP since Sep 2025): Job Ad Copilot writes an ad from title, location and language, "based on your organization's past posts", about 30 languages. JD sections feed AI match scores, skills mapped to ESCO, recalculated when sections change. <https://ta.smartrecruiters.com/rs/664-NIC-529/images/SmartRecruiters-AI-Whitepaper.pdf>
- **Eightfold**: JD generation since 2023; Job Intelligence Engine sets skills per role from internal and market data and corrects biased language; its agents "research market conditions, create the job posting", with points where a person reviews. <https://eightfold.ai/blog/ai-agents-recruiting/>
- **Beamery**: "Generate Job Description" from Work Architecture role data; quality "correlates with the accuracy of the data". <https://support.beamery.com/hc/en-us/articles/31534861273617-How-to-Generate-AI-Powered-Job-Descriptions>
- **Phenom**: X+ drafts JDs from role requirements, past ideal candidates and high performers. Intake Agent: limits the recruiter sets (JD length, EEO wording, pay bands, location) enforced during intake and checked again before delivery; a recruiter approves every output; everything logged. <https://www.phenom.com/products/intake-agent>
- **Greenhouse**: drafts with OpenAI, "not automatically checked for bias"; inclusion nudge; Textio integration; approvals are fixed chains admins configure. <https://support.greenhouse.io/hc/en-us/articles/36960585376283-Job-post-description-suggestions>, <https://support.greenhouse.io/hc/en-us/articles/360062257351-Configure-job-approvals>
- **Lightcast**: 220k+ sources, two-step dedupe (up to 80% removed), standard titles and skills, advertised salaries only; "postings are not necessarily the same as job vacancies". Free Skills API (34.6k skills), Job Posting Optimizer, Skills Agent (Aug 2025, on the SAP and Workday stores) "identifies, recommends, and justifies skills for job profiles". <https://kb.lightcast.io/en/articles/6957446-job-posting-analytics-jpa-methodology>, <https://lightcast.io/resources/blog/skills-agent-press-release-2025-08-12>
- **Adzuna**: search results carry only a snippet of each description; salaries may be predicted; aggregation and "commercial analysis" need written consent or a licence. <https://developer.adzuna.com/docs/terms_of_service>
- **Open source** (stars on 3 Dec 2026), all demos, none with approvals or dedupe:
  - crewAIInc/crewAI-examples job posting (6.2k, archived): researcher → writer → review and editing specialist; no postings data.
  - skandvj/HR-Buddy-AI-Assistant-for-Recruitment (LangGraph, 1): clarifying questions, then JD and hiring plan.
  - PriyaKumari2002/job-market-intelligence-agent (LangGraph, 0): Adzuna postings → LLM extracts skills → gap report.
  - Raghavendra1422/job-market-analyzer (CrewAI, 1): web search → skills and salary analyst → report.
  - Parts: nestauk/ojd_daps_skills (162) maps skills to ESCO or Lightcast; lovedaybrooke/gender-decoder (244) flags gender-coded words.

Lessons:
- Hard checks in code, AI on top (Phenom).
- Approvals: rules set the minimum, the AI may only add escalations; no product found where an AI decides an approval.
- Changing requirements changes screening (SuccessFactors matching, SmartRecruiters scores, LinkedIn sorting): re-check skills after every edit.
- Enrich can inflate requirements: posting frequency says nothing about what works; warn when requirement count or seniority goes up. <https://www.library.hbs.edu/working-knowledge/breaking-through-the-self-doubt-that-keeps-talented-women-from-leading>
- Adzuna snippets will miss responsibilities: dedupe, show sample size and dates; Lightcast sells skills already extracted.
- Map skills to one taxonomy before counting: Nesta's and Lightcast's extractors shared no skills for 40% of adverts. <https://nestauk.github.io/ojd_daps_skills/pipeline_summary>
- Inclusive-wording rewrites: advisory; ~300k postings showed gendered wording had "no effects that matter in practice". Checking the manager's prompt matters more. <https://mitsloan.mit.edu/centers-initiatives/institute-work-and-employment-research/gendered-language-job-postings-has-little-effect-applicant-behavior-new-research-finds>
- Pay rules keep changing (EU deadline 7 Jun 2026; Italy and Ireland want the range in the ad): pay from compensation data, never from the LLM or Adzuna. <https://www.jacksonlewis.com/insights/eu-pay-transparency-uneven-member-state-adoption-four-points-multinational-employers>
- Not verified: any vendor study on requirement count vs applicants; any bias check in Beamery's or Workday's JD tools.

## LangGraph patterns and SAP

- **G1**: evaluator-optimizer fits (clear evaluation criteria) [1]. Reviewer on a different model: LLM judges favour their own output [12]. Give the reviewer outside facts; self-critique without them helps little [9][11]. A separate fix node gets only flagged sections: fewer tokens, can't touch passed sections [2]. Planner plus per-section writers is worth it only if output time dominates; needs one joint review [1][2]. Bound the loop: round counter, explicit `recursion_limit` (docs now say 10,000 by default) [3][4], deadline in state, per-node `timeout=` (≥1.2) [5]. Stop when the same issues come back.
- **G3**: map-reduce with one `Send` per batch, `operator.add`, `max_concurrency` [2][3]. If one branch raises, the whole super-step's updates are dropped: catch per branch [3][5]. Widening is routing, not an agent [1][2][10]. Dedupe in code before any LLM reads; exact keys, then embeddings [13][14]. One LLM call for themes while the phrases fit; check every returned posting ID [15][16][17].
- **G4**: a routing workflow: diff in code, one JSON-schema LLM call. Agents are for when you "can't hardcode a fixed path"; a tool that's always called only adds a call and the risk the model skips it [1]. Next level on timeout, filter block or invalid output; absolute rules in code; JD text is untrusted; log policy version, model and diff hash.
- **Approvals that take days**: keep them in CAP/HANA. `interrupt()` needs a checkpointer, re-runs the node on resume [7], breaks if a deploy renames the node [4], and doesn't record who approved [32].
- **Production**: BTP Job Scheduling with an idempotent job, status in HANA (Agent Server self-hosting needs a licence) [31]; checkpointer optional (Postgres official, HANA community only) [6]. Streaming: `stream_mode=["updates","custom"]` with `get_stream_writer`, since direct SDK calls aren't LangChain chat models [8]. `RetryPolicy` by default retries most exceptions, so `OrchestrationError` (content filter blocks) gets retried: set `retry_on`, and don't stack it on the SDK's `run_with_retries` (429/5xx up to 10 times) [5][23]. Structured output: `ResponseFormatJsonSchema` + Pydantic, re-ask once, then fail safe [22]. Evaluation: seeded defects, G4 agreement with HR labels, extraction accuracy; `agentevals` without LangSmith [20]; SAP AI Core evaluations [26]; calibrate judges against human labels [12]. Traces: OTLP to SAP Cloud Logging [18][19].
- **SAP**: `sap-ai-sdk-gen` 7.5.0 (27 Nov 2026) [25]; use `gen_ai_hub.orchestration_v2` [21][22]; no agent loop in the SDK [22]. The Python LangChain classes seem to bypass orchestration, so call `OrchestrationService` from the nodes [24][25][30]. A fallback list in `modules` could put the reviewer on the writer's model [23]. Prompt Registry versions templates [27]. Models depend on the region (SAP Note 3437766) [28]. SAP Architecture Center lists LangGraph on Cloud Foundry or Kyma [28]; CodeJam LangGraph track [29].
- Not verified: no Python LangChain class for orchestration; the proxy bypass; `error_handler=` with a failed super-step; OTel-only mode without a LangSmith key; Cloud Logging details; the recursion-limit default; latency estimates.

Sources:
[1] <https://www.anthropic.com/engineering/building-effective-agents>
[2] <https://docs.langchain.com/oss/python/langgraph/workflows-agents>
[3] <https://docs.langchain.com/oss/python/langgraph/graph-api-control-flow>
[4] <https://docs.langchain.com/oss/python/langgraph/graph-api>
[5] <https://docs.langchain.com/oss/python/langgraph/fault-tolerance>
[6] <https://docs.langchain.com/oss/python/langgraph/checkpointers>
[7] <https://docs.langchain.com/oss/python/langgraph/interrupts>
[8] <https://docs.langchain.com/oss/python/langgraph/streaming>
[9] <https://www.langchain.com/blog/reflection-agents>
[10] <https://www.langchain.com/blog/how-to-think-about-agent-frameworks>
[11] <https://arxiv.org/abs/2310.01798>
[12] <https://arxiv.org/abs/2306.05685>
[13] <https://cros.ec.europa.eu/book-page/results-web-intelligence-online-job-advertisement-oja-deduplication-challenge>
[14] <https://arxiv.org/abs/2406.13695>
[15] <https://arxiv.org/html/2412.13678v1>
[16] <https://maartengr.github.io/BERTopic/getting_started/representation/llm.html>
[17] <https://arxiv.org/abs/2403.12173>
[18] <https://docs.langchain.com/langsmith/trace-with-opentelemetry>
[19] <https://help.sap.com/docs/cloud-logging/cloud-logging/ingest-via-opentelemetry-api-endpoint>
[20] <https://github.com/langchain-ai/agentevals>
[21] <https://help.sap.com/doc/generative-ai-hub-sdk/CLOUD/en-US/index.html>
[22] <https://help.sap.com/doc/generative-ai-hub-sdk/CLOUD/en-US/_reference/orchestration-service2.html>
[23] <https://help.sap.com/doc/generative-ai-hub-sdk/CLOUD/en-US/_api_doc/gen_ai_hub.orchestration_v2.html>
[24] <https://help.sap.com/doc/generative-ai-hub-sdk/CLOUD/en-US/_reference/gen_ai_hub.html>
[25] <https://pypi.org/project/sap-ai-sdk-gen/>
[26] <https://help.sap.com/doc/generative-ai-hub-sdk/CLOUD/en-US/_reference/evaluations.html>
[27] <https://help.sap.com/doc/generative-ai-hub-sdk/CLOUD/en-US/_reference/prompt-registry.html>
[28] <https://architecture.learning.sap.com/docs/golden-path/ai-golden-path/build-and-deliver/build-ai-agents>
[29] <https://github.com/SAP-samples/codejam-code-based-agents>
[30] <https://sap.github.io/ai-sdk/docs/js/langchain/orchestration>
[31] <https://docs.langchain.com/langsmith/deploy-standalone-server>
[32] <https://forum.langchain.com/t/interrupt-records-that-a-human-resumed-not-which-human/4966>
