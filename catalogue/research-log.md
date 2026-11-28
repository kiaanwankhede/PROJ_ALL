# Research log: GenAI and agent projects built by individuals

Research date: 21 November 2026. Every cited link was re-fetched on 2026-11-21 and each row's quote was matched against the live page.

## Result

- Unique projects: **91**
- Tab 1 · HCM: 24 (original target 40; below target, explained in the tab notes)
- Tab 2 · SAP AI Core on BTP: 2 (original target 30; below target, explained in the tab notes)
- Tab 3 · Joule: 1 (original target 50; below target, explained in the tab notes)
- Tab 4 · Other domains: 64 (original target 80; below target, explained in the tab notes)
- Evidence levels: Open source with adoption 60, Unnamed client + numbers 13, Builder's own write-up 10, Named customer + numbers 5, Announced only 3

## Why this version exists

The first pass (15 Nov 2026, see `research-log-first-pass.md`) included SAP-delivered Joule agents, startups, consultancies and companies' in-house teams. On 21 Nov the user asked for projects built by individuals only and chose the strictest reading: solo developers, freelancers, solo founders and open-source projects started by an individual. First-pass rows removed for that reason: SAP-delivered 145, Consultancy / SAP partner 141, Startup 122, Mid-size company 72. Rows from the first pass built by individuals were kept and re-checked.

## Rules applied

Built by one person (freelancer, independent developer, solo founder) or an open-source project started by an individual · used for real: a client, the builder's own business, real users, or real adoption (about 100+ GitHub stars or published download counts) · at least one source opened and its quote matched on the live page · no SAP-delivered items, company or startup teams, consultancies, tutorials, demos, generic productivity connectors or support/FAQ chatbots.

Judgement calls: open-source projects started by one person that later grew a community (career-ops, AIHawk, K8sGPT, GPT Researcher) are kept and noted; GitHub handles whose owner could not be named are kept only with real adoption and a note; generic productivity connectors (Notion, Airtable, Google Workspace, Excel, Word, Slack, Docker, SSH) were rejected as integration utilities rather than business use cases; projects under roughly 100 GitHub stars were kept only with published download counts or a described client.

## Method

1. Kept the 34 first-pass rows built by individuals (one, Rechat's Lucy, was later dropped because it was built by a company team with a consultant).
2. Six discovery agents searched in parallel: HCM freelancers and open source; SAP AI Core builders on GitHub and npm; Joule builders; freelancer client work in other domains; individual-led open source for business systems; MCP registries and curated lists. Each opened at least one page per lead.
3. Leads were deduplicated against each other and the kept rows; a script pre-fetched every source and built excerpt dossiers; extraction agents applied the rules and filled every column with verbatim quotes.
4. A script re-fetched every cited URL on 21 Nov 2026 (HTTP status, quote match); GitHub repos were checked through the GitHub API; npm figures for the SAP rows were re-checked against the npm downloads API.
5. The validator (0 errors) and a headless-browser test (all checks passed, no console errors) ran on the final page.

## Access limits

- community.sap.com and medium.com return a Cloudflare bot check to automated clients and were not opened; no attempt was made to get around it.
- github.com web pages are not reachable from this session; repositories were verified through the GitHub search API and raw README files.

## Search queries run (this pass)

**solo:hcm** (29 queries)

- `WebSearch: dev.to "I built" AI recruiting agent for a client freelance screening candidates`
- `WebSearch: BambooHR MCP server github`
- `WebSearch: open source AI interviewer github voice interview agent stars`
- `WebSearch: indiehackers solo founder AI recruiting tool paying customers MRR resume screening`
- `WebSearch: contra.com case study AI agent HR onboarding automation client n8n`
- `WebSearch: "Show HN" AI interviewer OR "AI recruiter" open source I built hiring`
- `WebSearch: dev.to "staffing agency" OR "recruitment agency" AI agent I built for client LangGraph OR n8n candidates results`
- `WebSearch: freelancer case study AI agent payroll OR timesheet automation client "hours saved" LLM 2025 OR 2026`
- `WebSearch: reddit r/SideProject AI resume screening tool recruiters using it users built solo`
- `WebSearch: hashnode OR substack "for a client" AI agent recruiting OR HR OR onboarding production lessons freelance engineer 2026`
- `WebSearch: open source AI-powered applicant tracking system github self-hosted LLM resume ranking created by`
- `WebSearch: sliday resume-job-matcher github Stas Kulesh`
- `WebSearch: AIHawk creator Federico Elia auto job applier interview`
- `WebSearch: "case study" freelance AI engineer built resume screening agent for recruiting firm client results portfolio`
- `WebSearch: dev.to I built AI interview scheduling OR onboarding agent for my company HR team in production months`
- `WebSearch: portfolio case study "recruitment agency" AI agent client "I built" OR "I designed" CV parsing LangChain OR OpenAI results vercel.app OR netlify.app`
- `WebSearch: "Workday" OR "SuccessFactors" OR "BambooHR" MCP server open source individual developer used by HR team production blog`
- `WebSearch: "my client" recruitment OR staffing agency AI agent built dev.to OR hashnode candidates hours saved WhatsApp OR email screening 2026`
- `WebSearch: indie developer built AI HR tool "employees" small business leave OR payroll OR onboarding Slack agent users launched revenue solo founder 2026`
- `WebSearch: recruiter founder of my own recruiting agency built AI sourcing agent myself Claude Code OR LangGraph placements blog`
- `WebSearch: dev.to built HR agent leave requests OR employee onboarding Slack bot for client company workflow approvals LangGraph OR n8n "in production"`
- `WebSearch: bootstrapped solo founder AI interviewer OR AI screening product "customers" OR "companies use" recruiting 2026 interview with founder built alone`
- `WebSearch: "I built" AI agent for a recruiting agency client OR "staffing firm" freelance write-up results "per week" candidates screened LangGraph OR "Claude" OR "n8n" -course`
- `gh search/repositories: repo:FoloUp/FoloUp, IliaLarchenko/Interviewer, evrimalacan/mcp-bamboohr, encoreshao/bamboohr-mcp, feder-cr/Jobs_Applier_AI_Agent_AIHawk, santifer/career-ops, stickerdaniel/linkedin-mcp-server, leopu00/jobpilot`
- `gh search/repositories: AIHawk in:name; career-ops in:name; mcp-bamboohr in:name; resume screening llm stars:>100; ai interviewer stars:>100; workday mcp stars:>20; greenhouse mcp stars:>10; personio mcp; recruiter agent stars:>100`
- `gh search/repositories: greenhouse mcp in:name; workday mcp in:name; ashby mcp in:name; hibob mcp in:name; gusto mcp in:name; applicant tracking llm stars:>100; resume parser llm stars:>200; hr agent stars:>150; job application agent stars:>500; interview copilot stars:>500; hiring agent stars:>100; resume ai stars:>1000`
- `gh search/repositories: candidate screening stars:>50; recruitment ai stars:>200; hr mcp stars:>30; hrms ai agent stars:>50; onboarding agent employee stars:>30; payroll llm stars:>30; resume shortlisting stars:>50; talent sourcing agent stars:>50; frappe hrms ai; odoo recruitment ai stars:>10`
- `gh search/repositories: recruiter in:description stars:>100; hiring manager in:description stars:>80; resumes in:description rank stars:>100; interview in:description voice agent stars:>100; linkedin mcp stars:>100; jobspy mcp; jsonresume mcp; hr assistant llm stars:>100`
- `HN Algolia API (Show HN since 2025-01-01): resume screening; AI recruiter; AI interviewer; HR agent; hiring agent; onboarding employees AI`

**solo:aicore** (37 queries)

- `gh search/repositories: 'sap ai core' (sort stars)`
- `gh search/repositories: 'aicore llm'`
- `gh search/repositories: 'sap-ai-sdk'`
- `gh search/repositories: 'generative ai hub sap'`
- `gh search/repositories: 'sap ai core proxy'`
- `gh search/repositories: 'sap ai core claude'`
- `gh search/repositories: 'sap mcp server'`
- `gh search/repositories: 'sap btp mcp'`
- `gh search/repositories: 'litellm sap'`
- `gh search/repositories: 'n8n sap ai core'`
- `gh search/repositories: 'aicore langchain'`
- `gh search/repositories: 'sap ai core opencode'`
- `gh search/repositories: 'sap ai core copilot'`
- `gh search/repositories: 'abap ai'`
- `gh search/code: '"@sap-ai-sdk/orchestration" filename:package.json'`
- `gh search/code: '"@sap-ai-sdk/langchain" filename:package.json'`
- `gh search/code: '"generative-ai-hub-sdk" filename:requirements.txt'`
- `gh search/code: '"sap-ai-sdk-gen" filename:pyproject.toml'`
- `npm registry search: 'sap ai core'`
- `npm registry search: 'aicore'`
- `npm registry search: 'sap mcp'`
- `npm registry search: 'abap mcp'`
- `npm registry search: 'sap btp ai'`
- `gh search/repositories: 'aicore anthropic', 'sap ai core opencode provider', 'ai core sap litellm', 'sap genai hub', 'sap ai launchpad', 'sap aicore mcp', 'sap ai core agent', 'joule mcp'`
- `gh search/repositories: '"AI Core" in:readme stars:>20', '"generative AI hub" in:readme stars:>10', '"AICORE_SERVICE_KEY" in:readme', '"sap-ai-sdk" in:readme stars:>10', 'aicore in:name stars:>5'`
- `gh search/repositories: 'joule studio', 'sap joule agent', 'sap a2a agent', 'sap btp ai agent', 'cap llm plugin', 'sap successfactors ai', 'sap fiori ai mcp', 'sap datasphere mcp', 'sap cpi mcp', 'sap ariba ai'`
- `gh search/repositories: '"claude code" "sap ai core" in:readme', '"opencode" "sap ai core" in:readme', '"cline" "sap ai core" in:readme', '"langgraph" "sap ai core" in:readme', '"langchain" "generative ai hub" in:readme', 'sap ai core vscode extension'`
- `gh search/repositories: 'successfactors mcp', 'successfactors llm', 'successfactors agent', 'sap hcm ai', 'sap btp genai', 'cap ai plugin', 'ui5 ai', 'sap ai sdk python langchain'`
- `dev.to API: articles?tag=sap (pages 1-2, filtered for AI/agent/MCP/Joule titles)`
- `WebSearch: freelance SAP BTP developer generative AI hub client project blog`
- `WebSearch: dev.to "SAP AI Core" built agent production customer`
- `WebSearch: "generative AI hub" "my client" SAP BTP linkedin pulse`
- `WebSearch: "SAP AI Core" OR "generative AI hub" freelance consultant case study client built 2026`
- `WebSearch: contra.com OR upwork.com "SAP BTP" "AI Core" project agent built for client`
- `WebSearch: "I built" "SAP AI Core" OR "Generative AI Hub" blog independent developer`
- `WebSearch: "SAP AI Core" site:dev.to`
- `WebSearch: SAP BTP freelancer blog "orchestration service" OR "document grounding" customer project lessons learned gen AI hub`

**solo:joule** (26 queries)

- `WebSearch: "Joule Studio" freelance SAP consultant built agent for client`
- `WebSearch: "I built" Joule agent SAP "Joule Studio" blog 2026`
- `WebSearch: Joule Studio agent built production client (dev.to, hashnode, substack, linkedin)`
- `WebSearch: "Joule" MCP server SAP Joule Studio github open source developer connects Joule agent`
- `WebSearch: linkedin pulse "Joule Studio" custom agent "for a client" OR "for our customer" OR "go-live" freelance SAP consultant`
- `WebSearch: Joule A2A pro-code agent LangGraph independent developer blog "Joule" agent deployed BTP 2026`
- `WebSearch: "SAP Inside Track" 2026 session Joule Studio agent MCP freelancer talk`
- `WebSearch: Joule Studio MCP Erfahrungsbericht freiberuflicher SAP Berater Agent Kunde Blog`
- `WebSearch: "built a Joule agent" OR "built a custom Joule skill" OR "my first Joule agent in production" SAP`
- `WebSearch: SAP Stammtisch OR "SAP Community Day" 2026 Vortrag Joule Studio Agent Praxis meetup`
- `WebSearch (extended): "Joule Studio" agent "my customer" OR "my client" OR "for a customer" independent SAP developer blog MCP A2A`
- `WebSearch: freelance case study SAP S/4HANA AI agent built for client LLM "case study" independent consultant portfolio 2026`
- `WebSearch: SAP Joule OR "Joule Studio" OR "SAP AI Core" project case study freelancer (contra, upwork, malt, freelancermap, gulp)`
- `WebSearch: "agente Joule" OR "agent Joule" OR "Joule-Agent" desarrollé OR "j'ai développé" OR "habe ich entwickelt" cliente SAP Joule Studio blog`
- `WebSearch: "Joule Studio" "customer project" OR "Kundenprojekt" OR "real project" lessons learned blog independent consultant`
- `WebSearch: independent SuccessFactors consultant built custom Joule skill OR Joule agent for client HR onboarding OR recruiting "Joule Studio"`
- `WebSearch: "Tech Envo" AURA Joule HR agent SuccessFactors founder`
- `WebSearch: "Joule Studio" MCP server open source "npm" OR "pypi" community developer SAP S/4HANA tools connect custom agent destination`
- `gh search/repositories: joule studio | joule agent | joule skill | joule mcp | joule a2a | sap joule`
- `gh search/repositories: sap mcp | btp mcp | abap mcp | cap mcp | sap docs mcp | successfactors mcp | s4hana mcp | sap agent | sap ai core agent`
- `gh search/repositories: topic:joule | topic:sap-joule | topic:joule-studio | joule in:readme sap mcp | joule in:readme a2a | joule in:readme successfactors agent | joule studio in:readme mcp server`
- `gh search/repositories: "Joule Studio" in:readme | "Joule" "MCP" in:readme sap | joule in:description`
- `gh search/repositories: sap notes mcp | a2a sap | sap btp agent | successfactors ai | sap ariba ai agent | sap concur ai | s4hana ai agent | user:oisee`
- `npm registry search: joule sap; npm downloads API for hana-mcp-server and arc-1; pypistats for sap-datasphere-mcp`
- `VS Code Marketplace extension query: joule | sap ai core | sap mcp`
- `Index page parsed: marianfoo/sap-ai-mcp-servers README (entries with 90+ stars); skills.cloud.sap catalogue (rendered)`

**solo:other_freelance** (29 queries)

- `dev.to "I built" AI agent for a client insurance freelance`
- `freelance AI engineer case study agent built for real estate brokerage client LangGraph`
- `"for a client" logistics AI agent freight quotes emails built freelancer blog 2025`
- `"Show HN" solo founder AI agent bookkeeping accountants paying customers`
- `indiehackers solo founder AI agent legal contract review MRR paying customers`
- `dev.to "my client" AI agent "accounts payable" OR "invoice" OR "reconciliation" built production freelance 2026`
- `hashnode freelance "built for a client" LangGraph agent production lessons`
- `independent AI consultant case study "law firm" agent intake built n8n OR LangChain client results hours saved blog`
- `dev.to I built an AI agent for my client's e-commerce store Shopify orders returns production`
- `"solo developer" OR "one-person" AI agent SaaS invoices "paying customers" 2026 blog built with LLM extraction accounting firms`
- `freelance developer built AI agent medical billing OR prior authorization clinic client case study dev.to OR substack`
- `"I built" AI agent for my client trucking OR freight broker load booking emails production write-up`
- `contra.com/p AI agent built for client insurance agency OR brokerage OR logistics results`
- `substack freelance AI engineer "a client" agent I built accounting firm OR CPA firm month-end close lessons`
- `"Firefly III" AI categorize transactions LLM github OR "actual-ai" Actual Budget LLM categorization`
- `Nevo David Postiz solo founder MRR agent open source`
- `dev.to freelance "my client" insurance broker AI agent quotes policy documents extraction production built`
- `"I built" AI agent "for a" "property management" company client maintenance requests work orders freelancer blog`
- `news.ycombinator.com "Show HN" solo AI agent for law firms OR accountants OR insurance agents "customers" 2026`
- `personal site case study freelance "LangGraph" OR "CrewAI" agent client "procurement" OR "supply chain" OR "e-commerce" results deployed 2025 2026 -upwork -fiverr`
- `[dev.to] built AI agent for a client in production months results freelance logistics OR insurance OR accounting OR legal`
- `[dev.to, hashnode.dev, substack.com] case study client AI agent I built saved hours week real estate OR ecommerce OR recruiting agency OR accounting firm OR logistics company`
- `[linkedin.com] freelance AI engineer article how I built an AI agent for a client invoices OR claims OR freight OR contracts results production`
- `Arvid Kahl Podscan LLM transcripts brand mentions alerts customers MRR solo founder`
- `[contra.com] AI agent built for client results hours saved accounting OR logistics OR insurance OR real estate OR e-commerce n8n OR LangGraph OR Claude`
- `[dev.to, hashnode.dev, indiehackers.com] I built ticket triage AI agent for an MSP client OR municipality client ConnectWise OR Jira production results`
- `"I built" AI agent for my family's OR "my dad's" OR "my wife's" business trucking OR accounting OR insurance OR real estate OR shop running in production`
- `[dev.to, hashnode.dev, substack.com, indiehackers.com] built for a freight forwarder OR 3PL OR insurance agency client LLM agent emails extraction TMS OR AMS production freelance`
- `[indiehackers.com, dev.to] solo founder AI agent for realtors OR property managers OR insurance agents "paying customers" OR MRR indie hackers 2026 built alone`

**solo:other_oss** (23 queries)

- `github MCP server QuickBooks Online open source stars individual developer`
- `github Odoo MCP server community "mcp-odoo" stars`
- `github HubSpot MCP server open source community individual`
- `Xero MCP server github community open source not official individual`
- `Business Central MCP server github MVP open source AL telemetry`
- `WooCommerce MCP server github open source stars developer`
- `Zoho CRM OR Zoho Books MCP server github community open source`
- `open source AI contract review github self-hosted LLM legal repository stars solo developer`
- `"MCP server" legal OR contracts OR "court" github open source lawyer built stars 2025 2026`
- `open source AI agent invoices accounts payable github self-hosted LLM invoice extraction project popular`
- `open source LLM beancount OR hledger OR ledger transaction categorization github importer AI`
- `github open source AI agent Shopify store automation LLM repository maintained by developer stars`
- `github MCP server ERPNext OR Dolibarr OR Odoo OR "Invoice Ninja" OR Akaunting popular individual maintainer`
- `NetSuite MCP server github open source community developer SuiteQL`
- `"awesome-mcp-servers" finance accounting fintech list github QuickBooks Xero Plaid ledger individual repos`
- `solo developer open source AI agent procurement OR purchase orders OR RFP OR tender github stars self-hosted`
- `Jordy Meow AI Engine WordPress plugin MCP solo developer active installations`
- `open source AI SRE agent incident root cause github created by independent developer kubernetes alerts LLM`
- `github self-hosted receipt invoice scanner LLM open source app stars Firefly OR Paperless OR "expense" individual developer`
- `Shopify MCP server community github most stars alternative to official, Magento OR PrestaShop OR BigCommerce MCP individual`
- `github open-source legal AI tool by a lawyer-developer stars contract drafting OR redlining OR clause extraction 2025 2026 "stars"`
- `[index page opened] https://raw.githubusercontent.com/tolkonepiu/best-of-mcp-servers/HEAD/README.md (Finance, Monitoring, Support, Workplace, Cloud, Databases sections)`
- `[gh star checks] about 60 repos checked with gh search/repositories repo:owner/name`

**solo:registries** (31 queries)

- `QuickBooks Online MCP server open source GitHub community built by developer`
- `HubSpot MCP server community open source github stars individual developer`
- `NetSuite MCP server open source github SuiteQL Claude`
- `SAP MCP server github community developer ABAP RFC S/4HANA Claude open source stars`
- `ERPNext OR Odoo MCP server github open source stars community -official`
- `career-ops santifer Claude Code job search system github stars`
- `n8n creator profile top creator AI agent templates freelancer clients most used templates`
- `open source AI recruiter resume screening self-hosted LLM github stars solo developer HR teams`
- `PulseMCP most popular MCP servers finance accounting ERP community-built`
- `awesome-langgraph github list community projects built with LangGraph`
- `Smithery top MCP servers CRM e-commerce WooCommerce Amazon seller community developer popular`
- `Starter Story solo founder AI agent SaaS for accountants bookkeeping revenue per month built alone`
- `Indie Hackers solo founder AI recruiting tool resume screening MRR customers built it myself 2025`
- `Arvid Kahl Podscan solo founder LLM podcast monitoring customers revenue`
- `legal MCP server open source contract review case law individual developer github stars CourtListener`
- `TrustMRR verified revenue AI agent startup solo founder one person B2B`
- `SAP AI Core generative AI hub proxy Claude Code OpenAI-compatible github open source community project`
- `thebootstrappedfounder.com Podscan LLM transcription GPUs solo founder customers (domains: thebootstrappedfounder.com, podscan.fm, tighten.com)`
- `"Show HN" I built AI agent for small businesses accounting invoices solo developer paying customers 2026`
- `n8n creator profile "templates" independent automation consultant AI agent workflows thousands of views clients invoice CRM (domain: n8n.io)`
- `self-hosted AI receipt invoice scanning LLM open source github selfhosted popular project maintainer`
- `open source AI agent for Shopify merchants github stars self-hosted e-commerce operations individual developer`
- `ERPNext Frappe AI agent app open source github LLM community developer stars`
- `open source Joule A2A agent OR "Joule Studio" MCP github individual developer community project stars SAP BTP`
- `ClawHub most downloaded OpenClaw skills business CRM invoicing accounting downloads author`
- `SuccessFactors MCP server github open source developer OData Employee Central AI agent`
- `contra.com project LangGraph AI agent built for client freelance case study results recruiting OR ERP OR logistics (domain: contra.com)`
- `contra.com AI agent built for client recruiting agency candidate screening resume hours saved freelance (domain: contra.com)`
- `[registry scan, not WebSearch] cached awesome-mcp-servers README: E-Commerce, Finance (non-crypto), Legal, Real Estate, Support, Customer Data Platforms, Jobs, Marketing and Workplace sections; ~830 repos star-checked with gh search/repositories, filtered to user-owned repos with roughly 100+ stars`
- `[registry scan, not WebSearch] marianfoo/sap-ai-mcp-servers curated SAP MCP list: 86 non-SAP repos star-checked with gh`
- `[registry scan, not WebSearch] von-development/awesome-LangGraph: 90 community repos star-checked with gh`

## Cited URLs with HTTP status (checked 21 Nov 2026)

- 200 https://androidexperto.com/claude-code-and-a-custom-erp-how-a-family-car-wash-firm-uses-ai-agents/
- 200 https://api.npmjs.org/downloads/point/last-month/@jerome-benoit/sap-ai-provider
- 200 https://api.npmjs.org/downloads/point/last-month/@mcp-abap-adt/sap-aicore-llm
- 200 https://blog.zeis.de/posts/2026-05-08-arc-1-joule-studio-clean-core/
- 200 https://ca.unraid.net/apps/paperless-gpt-1mti1dc1ugmd5g
- 200 https://community.acumatica.com/ai-ml-325/mcp4acumatica-an-open-source-mcp-server-version-0-31-1-35625?fid=288&tid=35625
- 200 https://contra.com/community/5IqlApBd-case-study-production-grade-autonomous-lead
- 200 https://contra.com/community/L4uoXxOw-automating-resume-screening-with-ai-i
- 200 https://contra.com/p/LgbU6Rrc-law-firm-workflow-optimization-project
- 200 https://contra.com/p/NkqeQ76N-ai-driven-recruitment-automation-for-agency
- 200 https://contra.com/p/QO7NNlB7-hr-processes-automation-tool-using-n8-n-and-slack-bolt
- 200 https://contra.com/p/kRF2ll3L-automated-invoice-processing-n8n-ai-agent-for-accounting-firm
- 200 https://contra.com/p/rlqelbeq-ai-candidate-sourcing-pipeline-with-cursor-claude-code-and-clay
- 200 https://dev.co/ai/frameworks/sparrow
- 200 https://dev.to/allrox/lex-sentinel-what-i-learned-taking-an-ai-legal-monitor-from-its-first-client-to-its-second-lbl
- 200 https://dev.to/automate-archit/i-built-a-claude-code-sub-agent-that-processes-2000-invoices-a-day-heres-the-exact-setup-30dp
- 200 https://dev.to/billkhiz/i-built-an-ai-bookkeeping-agent-that-reached-the-aws-semifinals-from-10000-entries-2mcc
- 200 https://dev.to/frankdotdev/case-study-saving-20-hours-a-week-for-a-real-estate-agency-with-ai-agents-33b9
- 200 https://dev.to/nevodavid/i-did-it-my-open-source-company-now-makes-142k-monthly-as-a-single-developer-1179
- 200 https://dev.to/paolo_bruschi_37212b5c9b1/how-a-self-improving-ai-loop-increased-our-sdr-first-touch-volume-by-139-eem
- 200 https://dev.to/romiteld/i-turned-temperature-up-to-save-my-extractions-the-3-node-langgraph-that-trades-variance-for-truth-2e1i
- 200 https://dev.to/setas/i-run-a-solo-company-with-ai-agent-departments-50nf
- 200 https://dev.to/srbhr/creating-a-game-changer-in-job-search-an-open-source-ats-resume-matcher-31g9
- 200 https://dev.to/tallyassistant/how-i-built-an-ai-bookkeeping-saas-as-a-solo-developer-and-what-id-do-differently-je9
- 200 https://dev.to/tandemmedia/-i-built-a-legal-os-for-a-zimbabwean-law-firm-heres-what-ai-assisted-legal-research-actually-22pl
- 200 https://dev.to/tatelyman/i-automated-a-law-firms-client-intake-in-48-hours-heres-how-27oa
- 200 https://dev.to/vadym_shramko_eafa79e6ca9/i-got-tired-of-reviewing-300-cvs-so-i-built-an-ai-agent-to-do-first-round-interviews-gg
- 200 https://dev.to/velumal09/how-i-built-an-autonomous-incident-investigation-agent-that-reduced-mttr-by-65-42ae
- 200 https://docs.arc-1-mcp.com/
- 200 https://docs.assistantcore.cloud
- 200 https://docs.gptr.dev/
- 200 https://docs.gptr.dev/docs/gpt-researcher/multi_agents/langgraph
- 200 https://github.com/Flux159/mcp-server-kubernetes
- 200 https://github.com/FoloUp/FoloUp
- 200 https://github.com/GeLi2001/shopify-mcp
- 200 https://github.com/HatriGt/hana-mcp-server
- 200 https://github.com/Open-Source-Legal/OpenContracts
- 200 https://github.com/Tiberriver256/mcp-server-azure-devops
- 200 https://github.com/ai-job-search-dev/ai-job-search
- 200 https://github.com/arc-mcp/arc-1
- 200 https://github.com/assafelovic/gpt-researcher
- 200 https://github.com/bahuma20/firefly-iii-ai-categorize
- 200 https://github.com/buildswithpaul/Frappe_Assistant_Core
- 200 https://github.com/career-ops-hq/career-ops
- 200 https://github.com/clusterzx/paperless-ai
- 200 https://github.com/dhananjay1405/tally-mcp-server
- 200 https://github.com/dhananjay1405/tally-mcp-server/blob/HEAD/docs/CHANGELOG.md
- 200 https://github.com/dnic-dev/bw-modeling-mcp
- 200 https://github.com/elie222/inbox-zero
- 200 https://github.com/enoch3712/ExtractThinker
- 200 https://github.com/eracle/OpenOutreach
- 200 https://github.com/evolsb/claude-legal-skill
- 200 https://github.com/feiskyer/kube-copilot
- 200 https://github.com/filip-michalsky/SalesGPT
- 200 https://github.com/fr0ster/llm-agent
- 200 https://github.com/fr0ster/mcp-abap-adt
- 200 https://github.com/gitroomhq/postiz-app
- 200 https://github.com/hallboys/MCP4Acumatica
- 200 https://github.com/icereed/paperless-gpt
- 200 https://github.com/ivnvxd/mcp-server-odoo
- 200 https://github.com/jerome-benoit/sap-ai-provider
- 200 https://github.com/k8sgpt-ai/k8sgpt
- 200 https://github.com/katanaml/sparrow
- 200 https://github.com/lemaiwo/btp-sap-odata-to-mcp-server
- 200 https://github.com/marcellourbani/vscode_abap_remote_fs
- 200 https://github.com/marianfoo/mcp-sap-docs
- 200 https://github.com/mario-andreschak/mcp-abap-adt
- 200 https://github.com/mpeirone/zabbix-mcp-server
- 200 https://github.com/nickchecan/zjoule
- 200 https://github.com/nwiizo/tfmcp
- 200 https://github.com/oisee/odata_mcp_go
- 200 https://github.com/oisee/vibing-steampunk
- 200 https://github.com/pab1it0/prometheus-mcp-server
- 200 https://github.com/pjq/sap-ai-core-llm-proxy
- 200 https://github.com/rakeshgangwar/erpnext-mcp-server
- 200 https://github.com/rohitg00/kubectl-mcp-server
- 200 https://github.com/sakowicz/actual-ai
- 200 https://github.com/secondsky/sap-skills
- 200 https://github.com/smn2gnt/MCP-Salesforce
- 200 https://github.com/sooperset/mcp-atlassian
- 200 https://github.com/srbhr/Resume-Matcher
- 200 https://github.com/stickerdaniel/linkedin-mcp-server
- 200 https://github.com/strowk/mcp-k8s-go
- 200 https://github.com/tsmztech/mcp-server-salesforce
- 200 https://github.com/vas3k/TaxHacker
- 200 https://github.com/virattt/dexter
- 200 https://github.com/weibaohui/k8m
- 200 https://github.com/winor30/mcp-server-datadog
- 200 https://glama.ai/mcp/servers/DassianInc/dassian-adt
- 200 https://hamel.dev/blog/posts/evals/
- 200 https://hashnode.com/posts/langgraph-tutorial-how-i-build-production-ai-agents-with-it/69d1b8ec02af0558a47b8211
- 200 https://jahanzaibai.hashnode.dev/langgraph-tutorial-how-i-build-production-ai-agents-with-it
- 200 https://jobops.app
- 200 https://marcellourbani.github.io/vscode_abap_remote_fs/
- 200 https://marketplace.visualstudio.com/items?itemName=harieprasad.abap-mcp
- 200 https://mcp-atlassian.soomiles.com
- 200 https://mehdi-portfolio-lime.vercel.app/case-studies/automating-talent-screening-with-ai
- 200 https://misterjohn.substack.com/p/what-67-hours-of-saved-time-actually
- 200 https://newreleases.io/project/github/icereed/paperless-gpt/release/v0.26.0
- 200 https://news.ycombinator.com/item?id=42988651
- 200 https://openoutreach.app
- 200 https://podscan.fm
- 200 https://pypi.org/project/autopilot-jobhunt/
- 200 https://pypi.org/project/mcp-sap-gui/
- 200 https://pypi.org/project/sap-datasphere-mcp/
- 200 https://raw.githubusercontent.com/DaKheera47/job-ops/HEAD/README.md
- 200 https://raw.githubusercontent.com/DanielPan12/JobHuntBot/HEAD/README.md
- 200 https://raw.githubusercontent.com/Gixsy95/abap_wiki/HEAD/README.md
- 200 https://raw.githubusercontent.com/Gsync/jobsync/HEAD/README.md
- 200 https://raw.githubusercontent.com/IliaLarchenko/Interviewer/HEAD/README.md
- 200 https://raw.githubusercontent.com/ai-job-search-dev/ai-job-search/HEAD/README.md
- 200 https://raw.githubusercontent.com/can4hou6joeng4/boss-agent-cli/HEAD/README.md
- 200 https://raw.githubusercontent.com/dnic-dev/bw-modeling-mcp/HEAD/README.md
- 200 https://raw.githubusercontent.com/elie222/inbox-zero/HEAD/README.md
- 200 https://raw.githubusercontent.com/enoch3712/ExtractThinker/HEAD/README.md
- 200 https://raw.githubusercontent.com/feder-cr/Jobs_Applier_AI_Agent/HEAD/README.md
- 200 https://raw.githubusercontent.com/mario-andreschak/mcp-sap-gui/HEAD/README.md
- 200 https://raw.githubusercontent.com/mpeirone/zabbix-mcp-server/HEAD/README.md
- 200 https://raw.githubusercontent.com/nickchecan/zjoule/HEAD/README.md
- 200 https://raw.githubusercontent.com/oisee/odata_mcp_go/HEAD/README.md
- 200 https://raw.githubusercontent.com/olyaiy/resume-lm/HEAD/README.md
- 200 https://raw.githubusercontent.com/pjq/sap-ai-core-llm-proxy/HEAD/README.md
- 200 https://raw.githubusercontent.com/rohitg00/kubectl-mcp-server/HEAD/README.md
- 200 https://raw.githubusercontent.com/santifer/career-ops/HEAD/README.md
- 200 https://raw.githubusercontent.com/sliday/resume-job-matcher/HEAD/readme.md
- 200 https://raw.githubusercontent.com/tarunlnmiit/autopilot-jobhunt/HEAD/README.md
- 200 https://raw.githubusercontent.com/winor30/mcp-server-datadog/HEAD/README.md
- 200 https://santifer.io/about
- 200 https://sap-ai-skills.com
- 200 https://selfhostyourself.com/services/taxhacker
- 200 https://tallyassistant.com
- 200 https://thebootstrappedfounder.com/about-me/
- 200 https://thebootstrappedfounder.com/podscan-2-months-and-1k-mrr-in/
- 200 https://tighten.com/insights/bol-ep21-arvid-kahl-podscan/
- 200 https://www.aol.com/articles/free-ai-tool-help-apply-110301118.html
- 200 https://www.cncf.io/blog/2024/06/07/generative-ai-for-kubernetes-meet-k8sgpt-open-source-project/
- 200 https://www.cncf.io/projects/k8sgpt/
- 200 https://www.indiehackers.com/post/tech/hitting-3-3k-mrr-in-two-months-while-working-a-full-time-job-eb5timbPqFlDFWZjha9i
- 200 https://www.jahanzaib.ai/blog/langgraph-tutorial-build-production-ai-agents
- 200 https://www.skool.com/the-ai-entrepreneur-circle-5658/how-i-built-an-ai-agent-that-scrapes-new-linkedin-jobs-247-finds-the-hiring-managers?p=5ae08a80
- 200 https://www.starterstory.com/recroo-ai-breakdown

## Rejected candidates (this pass)

### Tab 1 · HCM: 27

| Candidate | Builder | Reason | URL |
|---|---|---|---|
| AI Interview and Hiring Agent (micro-SaaS listing, $28,000 ARR, 6 customers, sold) |  | Strong numbers and a single ex-DoorDash founder, but the listing does not name the founder, so the builder is not identifiable. Check by hand. | https://www.microns.io/startup-listings/ai-interview-and-hiring-agent |
| AI Resume Screener Workflow (n8n, resale pitch) | Adam_Mchaigui (n8n Community) | Promotional template and resale pitch. It never says the HR team he spoke to actually adopted it, and the '80%' figure is unsupported. | https://community.n8n.io/t/how-i-built-a-resume-screening-workflow-that-saves-hr-teams-80-of-their-time-and-how-you-can-resell-it/154373 |
| AI-Powered Recruitment Automation Platform (Caisel Cove Advisors) | Syeda Zehra Taqvi (Contra) | Team project ('The collaboration and commitment of our team'). Builder was tech lead, not solo. 2024. | https://contra.com/p/kYPsWlLN-ai-powered-recruitment-automation-platform |
| AICVScreening.com | Igor (Indie Hackers) | Launch post only. No users or customers stated. | https://www.indiehackers.com/post/the-23-hour-build-ai-cv-screening-post-mortem-5ed17eac9d |
| Ashby / Greenhouse / Workday / Personio / HiBob / Gusto community MCP servers (thnico/mcp-ashby, benmonopoli/open-greenhouse-mcp, krishnagutta/Workday-studio-mcp, chrischall/workday-mcp, gyopiazza/personio-mcp) |  | All under 20 stars (16, 5, 8, 1, 0). No real adoption. | https://github.com/thnico/mcp-ashby |
| autonomous-hr-chatbot | stepanogil | HR-policy Q&A chatbot (excluded category). Created 2023. | https://github.com/stepanogil/autonomous-hr-chatbot |
| BambooHR MCP servers (acalder-techpm/bamboohr-mcp, encoreshao/bamboohr-mcp, keithballdotnet, evrimalacan/mcp-bamboohr) |  | Individual-built but tiny adoption (15 and 4 stars). evrimalacan repo was not found by the GitHub search API. No named adopters. | https://github.com/acalder-techpm/bamboohr-mcp |
| Blue Castle Agency Claude sourcing system | Curtis Key (CEO, Blue Castle Agency) | Agency with staff (company in-house use), not a solo builder. Not opened. | https://zapier.com/blog/blue-castle-agency-zapier-mcp/ |
| boss-agent-cli / boss_batch_push (BOSS Zhipin job-seeker agents, 2,286 and 865 stars) |  | Not opened (budget). Handles only, Chinese job-seeker tools. Check by hand if wanted. | https://github.com/can4hou6joeng4/boss-agent-cli |
| Codebridge RecruitAI, Yellow.systems pre-screening agent, HatchWorks Recruitics, 4Spot Consulting, RTS Labs, Scand, SmartDev |  | Consultancies and companies, not individuals. | https://www.codebridge.tech/projects/recruitai-engineering-hiring-automation-platform |
| Deploying Autonomous AI Agents at a Recruiting Agency | Afzaal Muhammad (dev.to, cross-posted from article.aiinak.com) | Vendor platform marketing guide (free-trial call to action). No identifiable client build. | https://dev.to/afzaal_a/deploying-autonomous-ai-agents-at-a-recruiting-agency-4m5c |
| DocPilot AI resume scorer | Clarence Odaro | Solo founder, but no paying customer yet ('First paying customer (coming soon)'). | https://dev.to/clarrydaro/i-built-an-ai-resume-scorer-as-a-22-year-old-solo-founder-from-lagos-nigeria-46o8 |
| GPTInterviewer (266 stars) | jiatastic | Not opened (budget). Last push 2024-04 (stale). | https://github.com/jiatastic/GPTInterviewer |
| HireScreen resume screening for small businesses | jestrada (Indie Hackers) | Launch post. 'No idea what's going to happen'. No users. | https://www.indiehackers.com/post/i-built-a-resume-screening-tool-for-small-businesses-ccc056c717 |
| hiring-agent (resume evaluation agent) | interviewstreet (HackerRank) | Company project (HackerRank), not solo. | https://github.com/interviewstreet/hiring-agent |
| Interview copilots (Natively, meetingly-ai, InterviewCopilot.ai) |  | Live in-interview answer assistants: some are org-owned, and they are ethically questionable as a rebuild. Not pursued. | https://github.com/iskandaryv/meetingly-ai |
| Jobric AI job matching ($3.3k MRR) | Erik Chavez | Not opened (budget). Search summary says the founder uses fractional advisors, so it may not be solo. Job-seeker side. | https://www.indiehackers.com/post/eb5timbPqFlDFWZjha9i |
| magic-resume (AI resume editor, 11.5k stars) | JOYCEQL | Not opened (budget). Not confirmed as a GenAI agent or who built it. Check by hand. | https://github.com/JOYCEQL/magic-resume |
| MintHCM | minthcm (organization) | Company-started open-source HCM, not an individual. | https://github.com/minthcm/minthcm |
| Recruiter OS (Claude Code recruiting pipeline) | Zuni Ali | Only source is LinkedIn, which returned status 999 (not openable here). | https://ee.linkedin.com/in/zuni-ali |
| RecruitOps campus job-search agent | 849879772 (GitHub) | 152 stars, but the numeric handle has no identifiable person and no stated users. | https://github.com/849879772/recruitops-agent |
| Resume-Screening-RAG-Pipeline | Hungreeee | 189 stars, but the README says it is part of 'the author's graduating thesis' (academic POC with synthetic data). | https://github.com/Hungreeee/Resume-Screening-RAG-Pipeline |
| ResumeSkills (Claude Code resume skills pack) | Paramchoudhary | 3,283 stars, but it is a pack of markdown prompt skills, not a running agent, with no stated users or own-use story. | https://github.com/Paramchoudhary/ResumeSkills |
| RucRut AI recruitment platform | Omar Nouih | Internship project (PFA internship at 3D Smart Factory, 'From Zero to Demo'), written as 'we'. Demo, not production. | https://omarnouih.github.io/Portfolio/case-rucrut.html |
| Show HN recruiting products (HireCade, InterviewFlowAI, CandiScreen, Applisights, FilterResumes, vkncy ELO leaderboard) |  | Launch posts with 1-7 points and no stated users or customers. | https://hn.algolia.com/api/v1/search?query=resume%20screening&tags=show_hn |
| Stateful Multi-Agent Recruitment CRM case study | Muthu Raj (Contra) | Reads as an analysis of another product's positioning ('Metrics They Lead With', 'What You Should Copy', 'vs RudraStack'), not his own client build. | https://contra.com/community/MpOxGjGE-stateful-multi-agent-recruitment-crm-case |
| TalentSprout.ai AI recruiter (voice/video first-round interviews) | Matthew Stewart | Solo founder and engineer, but no users, customers or revenue are stated (only 'opened global demand'). | https://dev.to/matthew-talentsprout/how-i-built-an-ai-recruiter-that-automates-first-round-interviews-gch |

### Tab 2 · SAP AI Core on BTP: 28

| Candidate | Builder | Reason | URL |
|---|---|---|---|
| @ai-foundry/sap-aicore-provider / sap-aicore-nano-sdk | adrianhdezm | Thin adoption (0 stars, ~543 and ~390 npm downloads a month) and no users described. | https://github.com/adrianhdezm/sap-aicore-utils |
| @mymediset/sap-ai-provider (original SAP AI Core provider for Vercel AI SDK) | BITASIA org / mymediset (publisher shashwatjain511) | Owned by a company GitHub organisation (BITASIA/mymediset), so not solo. It is also the original of the already-catalogued Jerome Benoit fork. | https://github.com/BITASIA/sap-ai-provider |
| @viveka10/cap-ai-token-optimizer (CAP plugin to cut SAP AI Core token use) | vivek.buvana (viveka10) | Thin adoption (0 stars, ~473 npm downloads a month) and no users described. | https://github.com/viveka10/npm_token_optimizer |
| abap-mcp-adt-powerup | babamba2 | 11 stars. It appears to be a derivative 'powerup' of an existing ABAP ADT MCP server (not verified), and no users are described. Its 3,185 npm downloads a month alone are not enough. | https://github.com/babamba2/abap-mcp-adt-powerup |
| abap-skills / cpi-mcp-server / arc-draw / sap_analytics_cloud_mcp | likweitan; Vadim Klimov; etosin; JumenEngels | Below the adoption bar (74, 27, 36 and 22 stars), with no users or client stated. READMEs not opened. | https://github.com/vadimklimov/cpi-mcp-server |
| bw-modeling-mcp (SAP BW/4HANA MCP server) | David Nicolay (dnic-dev) / NextLytics | Built and run inside the consultancy NextLytics: the company blog says 'we', describes company-wide operation and two NextLytics customer projects. That makes it consultancy work, not solo. 86 stars, 1,329 npm downloads a month. | https://www.nextlytics.com/blog/agentic-ai-in-practice-mcp-server-for-sap-bw/4hana |
| Fiverr gig: plan, design and build SAP AI agents with BTP and Joule | emartineztech | A sales gig listing with no specific client project described. Not opened. | https://fiverr.com/emartineztech/plan-design-and-build-sap-ai-agents-with-btp-and-joule |
| mcp-abap-abap-adt-api | Mario Andreschak | Treated as a duplicate: same builder and same purpose (ABAP ADT MCP server) as the catalogued mario-andreschak/mcp-abap-adt. | https://github.com/mario-andreschak/mcp-abap-abap-adt-api |
| Merbin J Anselm freelance profile and @mi8y/cap-agents-aicore-vectorstore | Merbin J Anselm (anselm94) | The profile cites only 'reference AI Agent implementations' with no client project described. The related npm package has ~65 downloads a month, which is too thin. | https://www.freelancermap.com/profile/sap-btp-solution-architect-ai-consultant |
| Metadata-First AI agent for SAP OData | Gabriel Sant'Ana | Architecture write-up of an AWS Bedrock AgentCore build with no client, users or production use stated. Not SAP AI Core. | https://dev.to/santanagabriel/the-metadata-first-pattern-how-i-built-a-reliable-ai-agent-for-sap-1nka |
| n8n-nodes-sap-ai-core / n8n-nodes-sap-ai-core-orchestration | pondev1; Theo Rossetto (fork) | Thin adoption (4 and 1 stars; ~105 and ~198 npm downloads a month) and no users described. | https://github.com/pondev1/n8n-nodes-sap-ai-core |
| Nova / vcp-code-2.0 (coding agent) | Derstedt | A rebranded fork of a company-built coding agent (Kilo/Cline lineage) whose README markets a commercial platform. Not solo work, and not SAP-specific. | https://github.com/Derstedt/vcp-code-2.0 |
| pi-sap-aicore (SAP AI Core provider for the pi coding agent) | Tim Pearson (ttiimmaahh) | Thin adoption (2 stars, ~875 npm downloads a month) and no users or client described. | https://github.com/ttiimmaahh/pi-sap-aicore |
| pi_agent_rust | Dicklesworthstone | Its README (HEAD) does not mention SAP AI Core. It is a general coding agent with no SAP or business use case, so it is off-angle. | https://github.com/Dicklesworthstone/pi_agent_rust |
| ROSA - Released Objects Search Assistant (MCP) | Clement Ringot | Thin adoption: 28 stars, ~574 npm downloads a month, and the README says the public hosted instance 'has been retired'. | https://github.com/ClementRingot/ROSA |
| sail-proxy (SAP AI Core local LLM gateway) | st-gr | Adoption unproven: 0 stars, GitHub repo created 2026-11-09, about 3.7k npm downloads in all of 2026, anonymous handle, and no users or client described. | https://github.com/st-gr/sail-proxy |
| SAP AI Core proxies: aicore-proxy, SAP_AI_Core_Proxy, sap-ai-core-proxy, omp-aicore | yunxiaozhao; rahulsethi; kaimerklein; abinashstack / lakshmikanth-goud | 0-2 stars each, with no users or downloads stated. pjq's similar proxy is already catalogued. | https://github.com/yunxiaozhao/aicore-proxy |
| SAP AI Lab: Joule to Azure AI Foundry A2A agent | frankgg (SAP AI Lab) | Two people ('two PhD students behind SAP AI Lab'), so not solo. It is also a lab demo with no client. | https://dev.to/frankgg/we-wired-sap-joule-to-an-azure-ai-foundry-agent-the-protocol-was-the-easy-part-p24 |
| SAP AI MCP Servers list (marianfoo/sap-ai-mcp-servers) | Marian Zeis | A curated awesome-list of SAP MCP servers and skills (584 stars), not a project. His real projects (ARC-1, mcp-sap-docs) are listed as leads. | https://github.com/marianfoo/sap-ai-mcp-servers |
| SAP AI Proxy (LinkedIn) | Denis Langer | The search snippet describes it as a 'we' team effort, so not solo. Found only via a LinkedIn profile snippet; not opened. | https://de.linkedin.com/in/denis-langer1 |
| sap-ai-core LLM Proxy Server | pjq (individual developer, GitHub) | Below the adoption bar (36 GitHub stars); generic proxy with no client or user evidence | https://github.com/pjq/sap-ai-core-llm-proxy |
| sap-joule-ai-plugin (Joule procurement copilot reference implementation) | kalyanjanumpally | Self-described reference implementation with 2 stars and no client. Not opened. | https://github.com/kalyanjanumpally/sap-joule-ai-plugin |
| Smart Leave Advisor A2A agent (HR) | Sanjana111222 | Portfolio project (0 stars, 'Built an ...' description) with no users or client. Not opened. | https://github.com/Sanjana111222/Smart-Leave-Advisor-A2A-Agent |
| SuccessFactors MCP server (sf-mcp) | aiadiguru2025 | HCM-relevant, but adoption is thin (17 stars) and no users, client or downloads are stated, only a self-description as 'production-grade'. | https://github.com/aiadiguru2025/sf-mcp |
| ui5-ai-features / btp-dynamic-multiagent-app | Wouter Lemaire | Sample/demo repos (16 and 14 stars) with no client stated. The builder is already in the catalogue for btp-sap-odata-to-mcp-server. | https://github.com/lemaiwo/ui5-ai-features |
| yaai - ABAP AI tools (multi-provider incl. SAP AI Core) | Christian Jianelli | Below the adoption bar (34 stars), with no users, client or download figures stated in the README. | https://github.com/christianjianelli/yaai |
| zJoule: ABAP Copilot for Eclipse | Nick Checan (nickchecan, individual developer) | Below the adoption bar (57 GitHub stars) and the README says the plugin is currently unavailable | https://raw.githubusercontent.com/nickchecan/zjoule/HEAD/README.md |
| ZLLM: LangChain-lite for ABAP | oisee | 72 stars, no stated users, and no SAP AI Core support (Azure/OpenAI/Ollama only). The builder is already in the catalogue for vibing-steampunk. | https://github.com/oisee/zllm |

### Tab 3 · Joule: 28

| Candidate | Builder | Reason | URL |
|---|---|---|---|
| aiadiguru2025/sf-mcp (SuccessFactors MCP server, 43 HR tools) | aiadiguru2025 | 17 stars (gh only), with no users or client stated. | https://github.com/aiadiguru2025/sf-mcp |
| Anonymous Mannheim freelancermap profile (SAP AI / Joule / SAP Agent) |  | Anonymous profile (builder not identifiable), with Joule Studio listed only as hands-on experience and no specific project. Seen only in a search snippet. | https://www.freelancermap.de/profil/sap-abap-crm-aif-hybris-billing-entwickler |
| arnavdeore25/SAP-joule-agents | arnavdeore25 | Competition submission, 1 star (from the gh description). | https://github.com/arnavdeore25/SAP-joule-agents |
| babamba2/superclaude-for-sap (Claude Code plugin for S/4HANA ABAP) | paek seunghyun (babamba2) | 80 stars with no download counts, below the bar. It is for Claude Code, not Joule. | https://github.com/babamba2/superclaude-for-sap |
| Boyanna di Marinova LinkedIn post (sales and finance agents built in a Joule Studio session) | Boyanna di Marinova | Hands-on session at SAP Labs Bulgaria building demo agents, with no client deployment (search snippet). | https://bg.linkedin.com/in/boyanna-di-marinova- |
| CAP Pilot VS Code extension (AI code assistance for SAP CAP) | CAP Pilot (publisher) | 1,880 installs, but the publisher's identity is not stated and may be a company, so solo status cannot be confirmed. | https://marketplace.visualstudio.com/items?itemName=CAP-Pilot.cap-pilot |
| Celso Armas LinkedIn post: home-built SAP AI agent | Celso Armas | Home-built demo. The author says he would not deploy it at a client yet (search snippet). | https://pe.linkedin.com/in/celso-armas |
| Creating a 'Hello World' Joule Agent | Christian Wittmann (chrwittm) | Tutorial, no client or production use (search snippet). | https://chrwittm.github.io/posts/2026-02-11-joule-agent-hello-world/index.html |
| dnic-dev/bw-modeling-mcp (SAP BW/4HANA modeling MCP) | dnic-dev | 86 stars with no published download counts, and the README names no person. | https://github.com/dnic-dev/bw-modeling-mcp |
| Emartineztech (Edgar) Fiverr gig: plan, design and build SAP AI agents with BTP and Joule | Edgar (Fiverr seller emartineztech) | Service listing only ($750 discovery package). It describes no client project, and no reviews or orders are shown. | https://www.fiverr.com/emartineztech/plan-design-and-build-sap-ai-agents-with-btp-and-joule |
| Jose Erickson freelancermap profile (RAG and agentic AI on SAP data) | Jose Erickson (Heralding Systems GmbH, independent) | A generic CV with no specific GenAI project described and no Joule work. | https://www.freelancermap.com/profile/jose-erickson |
| joule-myfranchise-mcp (Joule Studio MCP server for 'RunMyFranchise') | marcelofiorito | 0 stars. The README only lists tools and Cloud Foundry deploy steps, with no client, users or production use stated. | https://github.com/marcelofiorito/joule-myfranchise-mcp |
| JouleOps (Python MCP server exposing HANA Cloud operations to Joule) | nilansh-07 | Seen only on a Glama listing in search. No adoption or client evidence, and not opened. | https://glama.ai/mcp/servers/nilansh-07/jouleops |
| kts982/mcp-sap-gui (52-tool SAP GUI MCP) | kts982 | 55 stars with no download counts (gh only), below the bar. | https://github.com/kts982/mcp-sap-gui |
| lemaiwo/joule-pro-code-a2a | Wouter Lemaire | Sample repo for a blog post (1 star), and the blog itself is on SAP Community. The builder's btp-sap-odata-to-mcp-server is already in the catalogue. | https://github.com/lemaiwo/joule-pro-code-a2a |
| lemaiwo/odata-mcp-proxy | Wouter Lemaire | 33 stars and no download counts checked. The builder is already in the catalogue with a similar project. | https://github.com/lemaiwo/odata-mcp-proxy |
| likweitan/abap-skills (agent skills for ABAP developers) | likweitan | 74 stars (gh only), below the bar, and no Joule connection confirmed. | https://github.com/likweitan/abap-skills |
| marianfoo/mcp-sap-notes (SAP Notes MCP server) | Marian Zeis | 58 stars with no download counts checked, below the adoption bar. | https://github.com/marianfoo/mcp-sap-notes |
| marianfoo/sap-ai-mcp-servers (list of SAP MCP servers and skills, 584 stars) | Marian Zeis | An index or awesome list, not a project, and already in the known list. I used it only to find leads; its Joule entries are all SAP-owned. | https://github.com/marianfoo/sap-ai-mcp-servers |
| nexageapps Joule Studio agent exports (Career Coach, PO Follow-up) | nexageapps | Demo exports that run on 'DEMOCO mock data', 1 star each, with no client or users. | https://github.com/nexageapps/joule-career-coach-agent |
| Paul Oesterwitz freelancermap profile (GenAI initiatives in tax advisory and automotive) | Paul Oesterwitz | Seen only in a search snippet. The CV line 'Project Lead for multiple Generative AI initiatives' names no project, and the work looks like it was done as a consultancy employee. | https://www.freelancermap.de/profil/senior-manager-und-sap-consultant-mit-expertise-in-data-science-und-erp-systemen |
| Pawel Szczepanik freelancermap profile (Joule Studio agents, A2A, SAP AI Core, LangGraph) | Pawel Szczepanik (freelancer, Wroclaw) | A CV-style profile. It lists Joule Studio agent work and A2A integration as skills, but describes no specific project, client or result. | https://www.freelancermap.com/profile/pawel-szczepanik |
| SAP AI Lab: 'We Wired SAP Joule to an Azure AI Foundry Agent' | frankgg (SAP AI Lab, two-person) | Already in another agent's known list, and the team has two people (not solo). | https://dev.to/frankgg/we-wired-sap-joule-to-an-azure-ai-foundry-agent-the-protocol-was-the-easy-part-p24 |
| SAP AI Skills Library catalogue (skills.cloud.sap) | SAP | I checked it for individual-built Joule skills. All 93 listed entries are SAP-owned (SAP SE, SAP CAP Team, Kyma, LeanIX). | https://skills.cloud.sap/ |
| sovanta purchasing-anomaly Joule agent / Uniper Joule Studio procurement agent / Capgemini P2P MVP | sovanta AG / SAP / Capgemini | Companies and consultancies, not individuals, so excluded in solo mode. | https://community.sap.com/t5/technology-blog-posts-by-members/beyond-poc-how-sovanta-detects-purchasing-anomalies-with-a-custom-joule/ba-p/14257926 |
| Tech Envo LLC AURA Joule HR Agent for SAP SuccessFactors (100+ custom Joule skills) | Tech Envo LLC | A company (LLC) with a portfolio of products (AURA, JUNO, ASTRA, archival tools), and no evidence of a solo founder. The sap.com page returned only navigation text (the render was 403), so the content could not be confirmed. | https://www.sap.com/netherlands/products/hcm/partners/tech-envo-llc-aura-joule-hr-agent-for-sap-successfactors-hcm.html |
| vadimklimov/cpi-mcp-server (SAP Cloud Integration MCP) | Vadim Klimov | 27 stars (gh only), below the bar. | https://github.com/vadimklimov/cpi-mcp-server |
| Werkbank (open-source rebuild of the Joule Work Desktop idea) | Marian Zeis | Self-described one- or two-day vibe-coded rebuild with no signed installer, and no users or adoption stated. | https://blog.zeis.de/posts/2026-08-11-joule-work-desktop/ |

### Tab 4 · Other domains: 91

| Candidate | Builder | Reason | URL |
|---|---|---|---|
| abap-mcp-server (marianfoo) | Marian Zeis | 99 stars; it is a variant of mcp-sap-docs (same codebase), covered by that lead. | https://github.com/marianfoo/abap-mcp-server |
| Agentlink (CPA firm AI agents) | Agentlink | Not opened. The search summary lists 3 staff, so it is not solo. | https://founderreports.com/?p=4849 |
| AI agent that found $81,000 in sponsorship deals | Mike Holp | Generic marketing article (with a consultation-call pitch). No build details or stack, and the result is unverifiable. | https://beremote.substack.com/p/i-built-an-ai-agent-to-find-81000 |
| AI agent that runs my six businesses | Derek Bullis | 3-minute teaser about a morning brief. No build details or measurable use. | https://hashnode.com/posts/i-built-an-ai-agent-that-runs-my-businesses-while-i-walk-my-kids/69d2ad6a43d99656c443f99d |
| AI Bank Statement Document Automation | johnsonhk88 | 635 stars, but a personal-finance demo with no users or clients stated (README not opened). | https://github.com/johnsonhk88/AI-Bank-Statement-Document-Automation-By-LLM-And-Personal-Finanical-Analysis-Prediction |
| AI Engine for WordPress (MCP) | Jordy Meow / Meow Apps | A review describes Meow Apps as a small team, so it is not clearly solo. The plugin is also mainly a chatbot. Not opened. | https://wordpress.org/plugins/ai-engine/ |
| AI Resume Intelligence & Job Matching Agent (Contra) | Mahesh Yadav | Opened: a portfolio description with no client, users or results. | https://contra.com/community/k1ZbJgBq-ai-resume-intelligence-and-job-matching |
| ai-hedge-fund | virattt | 64.8k stars, but it is a trading-simulation multi-agent demo with no business or client use stated (README not opened); Dexter kept instead. | https://github.com/virattt/ai-hedge-fund |
| airtable-mcp-server | domdomegg | Generic integration utility, not a business use case | https://github.com/domdomegg/airtable-mcp-server |
| Autonomous insurance claims agent | Aniket Hingane (exploredataaiml) | Not opened. The search summary describes a simulated personal project on mock claims, with no client. | https://dev.to/exploredataaiml/i-built-an-autonomous-insurance-claims-agent-because-i-hate-paperwork-fkj |
| BC Telemetry Buddy | waldo (waldo1001, Microsoft MVP) | Below the adoption bar: 44 stars. An individual builder, though, so the user may still want it. | https://github.com/waldo1001/waldo.BCTelemetryBuddy |
| BizGenius (TrustMRR listing) | Axior Labs (sole trader) | Opened: 'custom AI chat widgets for businesses to enhance customer service' (excluded category: support chatbots); founder not named. | https://trustmrr.com/startup/bizgenius |
| BudgetLens receipt scanner | 1oannis | Below the adoption bar: 20 stars. | https://github.com/1oannis/budget-lens |
| Business Central MCP (WebUI protocol) | SShadowS | Below the adoption bar: 49 stars. | https://github.com/SShadowS/business-central-mcp |
| bw-modeling-mcp: MCP server for SAP BW/4HANA | dnic-dev (individual GitHub account; owner's real name not identifiable from the dossier) | Below the adoption bar (86 GitHub stars) and solo status unconfirmed (README points to a consultancy blog) | https://github.com/dnic-dev/bw-modeling-mcp |
| Ceedar.ai AI bookkeeping | Connor Turland and co-founder | Not solo: 'me and my co-founder of Cedar, who's my wife'. | https://thebootstrappedfounder.com/connor-turland-pioneering-the-future-of-bookkeeping-with-ceedar-ai/ |
| changAI (AI for ERPNext) | ERPGulf (organization) | Company/org-built (84 stars), not solo. | https://github.com/ERPGulf/changai |
| company-research-agent | guy-hartstein | 2,323 stars, but the README describes a reference app built on Tavily, with no client, users or production use stated; likely a vendor showcase. | https://github.com/guy-hartstein/company-research-agent |
| Corvane Specialty Care prior-auth agent | Bacancy Technology | Built by a company (Bacancy), not an individual. | https://www.bacancytechnology.com/case-study/ai-ml/corvane-specialty-care |
| CourtListener MCP servers (community) | cyanheads, blakeox, khizar-anjum | 3-16 stars; an official Free Law Project MCP now exists; no adoption. | https://github.com/blakeox/courtlistener-mcp |
| Docker MCP server | ckreiling | Generic integration utility, not a business use case | https://github.com/ckreiling/mcp-server-docker |
| Dolibarr MCP | latinogino | Below the adoption bar: 23 stars. | https://github.com/latinogino/dolibarr-mcp |
| erpnext_copilot / frappe-agent | ameenmari / Dkm0315 | 12 and 27 stars; no adoption. | https://github.com/ameenmari/erpnext_copilot |
| Excel MCP Server | Haris Musa | Generic integration utility, not a business use case | https://github.com/haris-musa/excel-mcp-server |
| Firefly III AI categorization | bahuma20 | README says 'This project is not maintained anymore' (220 stars). actual-ai covers the same pattern and is active. | https://github.com/bahuma20/firefly-iii-ai-categorize |
| firefly-iii-ai-categorize | bahuma20 | 220 stars; same idea as Actual AI (kept), older (2023), personal finance; not opened. | https://github.com/bahuma20/firefly-iii-ai-categorize |
| Frappe MCP server | vyogotech | Organization account and only 3 stars. | https://github.com/vyogotech/frappe-mcp-server |
| Frihet AI-native ERP | Frihet | The 'built solo' blog page returns 404, and the site shows a hiring/team page, so solo status is not confirmed. | https://www.frihet.io/blog/why-i-built-frihet-solo |
| Google Ads MCP | Ernesto Cohnen (ixigo) | Company-affiliated: README contact is ernesto@ixigo.com with an 'About ixigo' section. Built at a company, not as a solo project. | https://github.com/cohnen/mcp-google-ads |
| Google Workspace MCP Server | taylorwilsdon | Generic integration utility, not a business use case | https://github.com/taylorwilsdon/google_workspace_mcp |
| HackerRank hiring-agent | HackerRank (InterviewStreet org) | Company-built, not solo. | https://dev.to/ayushhardeniya/exploring-hackerranks-open-source-ai-hiring-agent-a-hands-on-walkthrough-guide-1g71 |
| HubSpot MCP | shinzo-labs | Organization account, not an individual, and only 35 stars. | https://github.com/shinzo-labs/hubspot-mcp |
| hubspot-mcp | Shameerpc5029 | 0 stars; no adoption. | https://github.com/Shameerpc5029/hubspot-mcp |
| Insurance AI Agent (CrewAI + FastAPI) | Emmanuel Ezeokeke | Portfolio/GitHub project with no client, users or adoption stated. | https://contra.com/community/oZ6Okrgg-i-built-a-production-insurance-ai |
| KeiRouter | mydisha (GitHub handle) | Generic integration utility, not a business use case: an LLM gateway/router for AI coding tools (SAP Generative AI Hub is only one of many providers). | https://github.com/mydisha/keirouter |
| kubectl-ai (sozercan) | Sertac Ozercan | Only gh stars checked (1,194). Last push 2025-01-27, so stale, and the README was not opened. | https://github.com/sozercan/kubectl-ai |
| KubeIntellect AI SRE | MSKazemi | Below the adoption bar: 39 stars. | https://github.com/MSKazemi/kubeintellect |
| kubernetes-mcp-server | containers org (originally started by manusa / Marc Nuri) | Now owned by an Organization account (containers), so it is company/org-maintained rather than an individual's repo. 2,270 stars. Not opened. | https://github.com/containers/kubernetes-mcp-server |
| Law firm client onboarding with n8n | Zachariah Mi | No GenAI component (Typeform/n8n/Clio/PandaDoc/Stripe only). Tagged tutorial, with savings given as typical-firm estimates. | https://dev.to/zachariahm1/i-automated-a-law-firms-client-onboarding-with-n8n-heres-the-exact-25pm |
| lawglance | lawglance | 343 stars, but it is a RAG legal Q&A chatbot (excluded category: knowledge/FAQ chat). | https://github.com/lawglance/lawglance |
| LegalDeep AI contract review | Unknown (Indie Hackers post) | Not opened. The search summary says the MRR claim conflicts with 'free during beta', so it is unreliable. | https://indiehackers.com/post/7e9ac36d9b |
| LegalMCP (US case law, Clio) | Mahender22 | Below the adoption bar: 70 stars. | https://github.com/Mahender22/legal-mcp |
| LLM-Aided OCR | Dicklesworthstone | Generic OCR-correction utility with no specific business process or client; not tied to a business system | https://github.com/Dicklesworthstone/llm_aided_ocr |
| Logistics tech firm quote automation (Toptal case study) | Toptal | No individual named. It is a Toptal-branded engagement ('partnered with Toptal'), so the builder is a firm, not a solo freelancer. | https://www.toptal.com/case-study/logistics-tech-firm-automates-quotes-with-ai-agents |
| Lucy, Rechat's real-estate AI assistant | Hamel Husain (independent AI consultant) with the Rechat team | Not a solo build: Lucy was built by the Rechat product team with an outside evals consultant | https://hamel.dev/blog/posts/evals/ |
| mcp-cn-commerce | TonyWang-hub | 102 stars, but the README says every SDK's live_verified is false and real-merchant acceptance is not completed. | https://github.com/TonyWang-hub/mcp-cn-commerce |
| mcp-hubspot | peakmojo | Org-owned account (gh lookup did not return it as a user repo); about 72 stars per a third-party review; not confirmed solo. | https://github.com/peakmojo/mcp-hubspot |
| mcp-odoo | tuanle96 | Repo no longer reachable: the raw README returns 404 and GitHub search says it does not exist. A directory listed about 328 stars in mid-2026. | https://github.com/tuanle96/mcp-odoo |
| metatrader-mcp-server / investor-agent / yfinance-mcp | ariadng / ferdousbhai / narumiruna | Personal trading/market-data connectors; no business or client use. | https://github.com/ariadng/metatrader-mcp-server |
| Mike (open-source alternative to Harvey/Legora) | willchen96 (per OpenAlternative listing) | Builder and repo could not be confirmed: willchen96/mike returns 404 for the raw README and GitHub search says it does not exist. OpenAlternative shows about 4,501 stars. Worth checking by hand. | https://openalternative.co/mike |
| Monarch Money MCP Server | robcerda | Personal-finance tool for Monarch Money users, not a business workflow. 435 stars. Not opened. | https://github.com/robcerda/monarch-mcp-server |
| n8n + OpenAI healthcare billing automation (Operation Talon) | Operation Talon (dev.to handle) | Post is tagged tutorial and sells an 'AI Automation Agency Starter Kit'; builder is an unidentifiable handle, clinics unnamed, results unverifiable. | https://dev.to/talon8575/how-i-automated-my-entire-healthcare-billing-operation-with-ai-33k0 |
| n8n creator profiles (Agent Studio, Evervise, Derek Cheung, etc.) | various | Template authors with no published usage counts or client cases found; Agent Studio is a studio, not one person. | https://n8n.io/creators/agentstudio/ |
| n8n lead processing pipeline | Mirza Umer (Contra) | No LLM/GenAI component: webhooks, enrichment APIs, Postgres and Slack only. | https://contra.com/community/Agvx2YEE-the-client-was-losing-high-value-business |
| n8n LinkedIn job scraper + decision-maker finder + Apollo enricher | Julian Reeves (AI automation builder; 'my AI agency'; team size not stated, writes in first person) | Weak evidence: truncated paid-community post with no metrics, and "my AI agency" may mean more than one person | https://www.skool.com/the-ai-entrepreneur-circle-5658/how-i-built-an-ai-agent-that-scrapes-new-linkedin-jobs-247-finds-the-hiring-managers?p=5ae08a80 |
| n8n-MCP | Romuald Członkowski | Generic integration utility, not a business use case (an MCP server for building n8n automation workflows; generic workflow tooling). | https://github.com/czlonkowski/n8n-mcp |
| netsuite-mcp-server | dsvantien | 22 stars, no stated users; below the adoption bar. | https://github.com/dsvantien/netsuite-mcp-server |
| Notion MCP Server | suekou | Generic integration utility, not a business use case | https://github.com/suekou/mcp-notion-server |
| Odoo MCP servers (sameeroz, pandeussilvae, alberto-re) | various individuals | Below the adoption bar: 7, 8 and 2 stars. | https://github.com/sameeroz/odoo-mcp-server |
| Odoo MCP servers (sameeroz, rosenvladimirov, deeprunnerai, twtrubiks) | various | 0-7 stars, or org-owned (deeprunnerai); the only adopted Odoo server (ivnvxd) is already catalogued. | https://github.com/sameeroz/odoo-mcp-server |
| Office Word MCP Server | GongRzhe | Generic integration utility, not a business use case | https://github.com/GongRzhe/Office-Word-MCP-Server |
| Opsmate AI SRE assistant | opsmate-ai | Organization account; 122 stars; last push 2025-05. | https://github.com/opsmate-ai/opsmate |
| Other individual IT-ops MCP servers not opened (aws-mcp by RafalWilinski, 296 stars; k8s-mcp-server by alexei-led, 211; ProxmoxMCP by canvrno, 300; kubectl-ai by sozercan, 1,194; k8s-mcp-server by reza-gholizade, 190; mcp-k8s by silenceper, 151) | various individuals | Not verified: I ran out of page opens, and they would duplicate the Kubernetes and ops leads above. aws-mcp (last push 2025-05) and ProxmoxMCP (last push 2025-02) look stale. | https://github.com/RafalWilinski/aws-mcp |
| Pharmacy back-office AI agent (Elena Revicheva) | Elena Revicheva | Page returns 404, so it could not be verified. | https://dev.to/elenarevicheva/ai-automation-for-small-business-what-ships-vs-what-dies-in-slides-31al |
| Pipedrive MCP Server | WillDent | Below the adoption bar: 60 stars, and no other adoption evidence found. | https://github.com/WillDent/pipedrive-mcp-server |
| Podscan | Arvid Kahl (solo bootstrapped founder) | Duplicate of the Podscan.fm row (same product, same founder) | https://tighten.com/insights/bol-ep21-arvid-kahl-podscan/ |
| QuickBooks MCP | laf-rge | Below the adoption bar: 13 stars. | https://github.com/laf-rge/quickbooks-mcp |
| QuickBooks Online MCP Server (official) | Intuit | Vendor-built by Intuit (Fortune 500), not an individual. | https://github.com/intuit/quickbooks-online-mcp-server |
| quickbooks-mcp (bookkeeper-focused) | laf-rge | Individual, but only 13 stars (gh) and no users or clients stated. | https://github.com/laf-rge/quickbooks-mcp |
| RAG-Challenge-2 | IlyaRice | Competition entry (Enterprise RAG Challenge winner); excluded like hackathon demos. | https://github.com/IlyaRice/RAG-Challenge-2 |
| ReconcileIQ / CodeIQ / LedgerIQ | Jack Franklyn (accountant, solo founder) | No user or customer numbers, and the post asks for feedback. The GenAI part (transaction coding) is described only in general terms. Borderline; recheck if bankreconciler.app shows customers. | https://www.indiehackers.com/post/from-6-000-paypal-transactions-to-an-ai-bookkeeper-what-actually-works-5ac804cea2 |
| ReturnLift e-commerce return recovery | yulian (solo founder) | Results come from 8 test scenarios. In early access, onboarding first users manually, with no real users or revenue. | https://dev.to/yulian/i-built-an-ai-that-recovered-734-from-8-return-requests-in-one-day-1dfk |
| sap-rfc-mcp-server | thupalo | 15 stars; no adoption. | https://github.com/thupalo/sap-rfc-mcp-server |
| Search Console MCP | saurabhsharma2u | Generic integration utility, not a business use case | https://github.com/saurabhsharma2u/search-console-mcp |
| secondhand-mcp | jlsookiki | Consumer marketplace search; no business use. | https://github.com/jlsookiki/secondhand-mcp |
| ServiceNow MCP | echelon-ai-labs | Organization account, not an individual. | https://github.com/echelon-ai-labs/servicenow-mcp |
| SF-MCP (SAP SuccessFactors MCP server) | aiadiguru2025 | HCM + SAP match, but only 17 stars and no users or clients stated. | https://github.com/aiadiguru2025/sf-mcp |
| Show HN: Autonomous Bookkeeping and CFO Agent (layernext.ai) | layernext | Company/startup, early access only; no solo builder; not opened. | https://hn.svelte.dev/item/45840860 |
| Slack MCP Server | korotovsky | Generic integration utility, not a business use case | https://github.com/korotovsky/slack-mcp-server |
| SRE-agent (LangGraph + MCP) | martinimarcello00 | Below the adoption bar: 26 stars. | https://github.com/martinimarcello00/SRE-agent |
| SSH MCP Server | tufantunc | Generic integration utility, not a business use case | https://github.com/tufantunc/ssh-mcp |
| superclaude-for-sap | babamba2 | 80 stars; plugin/skill pack with no stated users or clients. | https://github.com/babamba2/superclaude-for-sap |
| SurfSense | MODSetter | 16.9k stars, but it is a NotebookLM-style research/knowledge chat (excluded category). | https://github.com/MODSetter/SurfSense |
| Vekt (open-source CV screener) | Not stated | Brand-new Product Hunt launch (2 followers); no adoption; not opened. | https://www.producthunt.com/products/vekt-3 |
| WooCommerce MCP (101 tools) | AmitGurbani | Below the adoption bar: 2 stars. | https://github.com/AmitGurbani/mcp-server-woocommerce |
| WooCommerce MCP Server | techspawn | Techspawn is a software agency (the README promotes its other company product, the WooCommerce ChatGPT App), not an individual. 106 stars. | https://github.com/techspawn/woocommerce-mcp-server |
| Workopia MCP / openaccountants | workopia / openaccountants (organizations) | Org-owned repos (313 and 501 stars); not confirmed solo. | https://github.com/openaccountants/openaccountants |
| Xero MCP (community) | john-zhang-dev | Below the adoption bar: 22 stars. | https://github.com/john-zhang-dev/xero-mcp |
| Xero MCP Server (official) | XeroAPI | Vendor-built (Xero), not an individual. | https://github.com/XeroAPI/xero-mcp-server |
| ynab-mcp-server | calebl | 171 stars, but a consumer personal-budget connector with no business use. | https://github.com/calebl/ynab-mcp-server |
| zoho-mcp / wave_mcp / mcp-server-ledger / beanquery-mcp | kkeeling, vinnividivicci and others | Accounting MCP servers listed at 9-45 stars in the review; below the adoption bar. | https://chatforest.hashnode.dev/accounting-bookkeeping-mcp-servers-review |
