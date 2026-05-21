"""
Static data for tarpit-mcp.

YC Requests for Startups (Summer 2026 + earlier batches) and the canonical
tarpit patterns from Dalton Caldwell & Michael Seibel's YC video series.

All data here is baked in at build time so the MCP works fully offline.
Re-run scripts/refresh_data.py to regenerate from YC's site.
"""

# ──────────────────────────────────────────────────────────────────────────────
# YC Requests for Startups
# Source: https://www.ycombinator.com/rfs
# Last refreshed: 2026-05-18
# ──────────────────────────────────────────────────────────────────────────────

YC_RFS = [
    # ── Summer 2026 ──
    {
        "title": "AI for Low-Pesticide Agriculture",
        "batch": "Summer 2026",
        "by": "Garry Tan",
        "url": "https://www.ycombinator.com/rfs#ai-for-low-pesticide-agriculture",
        "summary": (
            "AI vision + cheap sensors + precision robotics can identify "
            "individual weeds and pests and treat one plant at a time "
            "instead of blanketing fields. Combined with microbe/peptide/"
            "RNA-based bio-alternatives, this can cut pesticide use 90% "
            "while raising yields."
        ),
        "keywords": ["agriculture", "pesticide", "farm", "crop", "weed",
                     "pest", "soil", "biology", "agtech"],
    },
    {
        "title": "AI-Native Discovery Engines",
        "batch": "Summer 2026",
        "by": "Jon Xu",
        "url": "https://www.ycombinator.com/rfs#ai-native-discovery-engines",
        "summary": (
            "Frontier models can now run closed discovery loops in drug "
            "discovery, materials science, and protein engineering: "
            "hypothesis → automated synthesis → test → next hypothesis. "
            "Not research copilots — autonomous discovery."
        ),
        "keywords": ["drug", "discovery", "biotech", "molecule", "protein",
                     "materials", "science", "research", "lab"],
    },
    {
        "title": "AI-Native Service Companies",
        "batch": "Summer 2026",
        "by": "Gustaf Alströmer",
        "url": "https://www.ycombinator.com/rfs#ai-native-service-companies",
        "summary": (
            "Don't sell software — sell the service. AI-native companies "
            "that replace outsourced services entirely. Target areas: "
            "insurance brokerage, accounting/tax/audit, compliance, "
            "healthcare admin."
        ),
        "keywords": ["service", "insurance", "accounting", "tax", "audit",
                     "compliance", "healthcare", "broker", "admin", "back office"],
    },
    {
        "title": "AI Personalized Medicine",
        "batch": "Summer 2026",
        "by": "Ankit Gupta",
        "url": "https://www.ycombinator.com/rfs#ai-personalized-medicine",
        "summary": (
            "Genome sequencing has fallen faster than Moore's Law and "
            "personalized n-of-1 mRNA therapies are now buildable. Agents "
            "analyzing genome + EHR + wearables can give patient-specific "
            "treatment suggestions."
        ),
        "keywords": ["medicine", "health", "genome", "diagnostic", "therapy",
                     "patient", "ehr", "wearable", "treatment", "medical"],
    },
    {
        "title": "Company Brain",
        "batch": "Summer 2026",
        "by": "Tom Blomfield",
        "url": "https://www.ycombinator.com/rfs#company-brain",
        "summary": (
            "Every company has knowledge scattered across Slack, email, "
            "tickets, and people's heads. A 'company brain' extracts this, "
            "structures it, and turns it into executable skills for AI "
            "agents. The missing layer between raw company data and "
            "reliable AI automation."
        ),
        "keywords": ["knowledge", "internal", "company", "documentation",
                     "automation", "agent", "enterprise", "workflow"],
    },
    {
        "title": "Counter-Swarm Defense",
        "batch": "Summer 2026",
        "by": "Tyler Bosmeny",
        "url": "https://www.ycombinator.com/rfs#counter-swarm-defense",
        "summary": (
            "Cheap drones in coordinated swarms are the next battlefield "
            "threat. Counter-drone defense needs to look more like "
            "Cloudflare than Raytheon: real-time sensor fusion, "
            "high-capacity interceptors, non-kinetic defenses, attacks "
            "on the autonomy stack."
        ),
        "keywords": ["drone", "defense", "swarm", "military", "interceptor",
                     "counter", "weapon", "security", "defense tech"],
    },
    {
        "title": "Dynamic Software Interfaces",
        "batch": "Summer 2026",
        "by": "Ankit Gupta",
        "url": "https://www.ycombinator.com/rfs#dynamic-software-interfaces",
        "summary": (
            "Coding agents have gotten good enough that users can be their "
            "own forward-deployed engineers, radically customizing the "
            "software they use. Apps will ship shared primitives, users "
            "will reshape the final UI per-person."
        ),
        "keywords": ["ui", "interface", "customization", "personalization",
                     "software", "primitive", "frontend"],
    },
    {
        "title": "Electronics in Space",
        "batch": "Summer 2026",
        "by": "Philip Johnston",
        "url": "https://www.ycombinator.com/rfs#electronics-in-space",
        "summary": (
            "Reusable rockets are about to dump enormous compute capacity "
            "into orbit. Inference chips optimized for mass, thermal, and "
            "radiation are the obvious unmet need."
        ),
        "keywords": ["space", "satellite", "chip", "silicon", "orbit",
                     "rocket", "inference hardware", "radiation"],
    },
    {
        "title": "Hardware Supply Chain",
        "batch": "Summer 2026",
        "by": "Nicolas Dessaigne",
        "url": "https://www.ycombinator.com/rfs#hardware-supply-chain",
        "summary": (
            "China can go from design to physical part in a day; US takes "
            "weeks. The bottleneck isn't suppliers, it's iteration speed. "
            "Tools that produce parts faster, enable rapid hardware "
            "iteration, or integrate design+manufacturing+logistics."
        ),
        "keywords": ["hardware", "manufacturing", "supply chain",
                     "prototyping", "fabrication", "shenzhen", "factory"],
    },
    {
        "title": "Industrial Capabilities in Space",
        "batch": "Summer 2026",
        "by": "Adi Oltean",
        "url": "https://www.ycombinator.com/rfs#industrial-capabilities-in-space",
        "summary": (
            "Extracting raw materials on the moon — silicon, aluminum, "
            "iron, titanium — through electrolysis. 3D printing complex "
            "structures from molten regolith (more efficient than Earth "
            "due to no need for supports)."
        ),
        "keywords": ["moon", "lunar", "space mining", "3d printing",
                     "regolith", "asteroid", "in-situ"],
    },
    {
        "title": "Inference Chips for Agent Workflows",
        "batch": "Summer 2026",
        "by": "Diana Hu",
        "url": "https://www.ycombinator.com/rfs#inference-chips-for-agent-workflows",
        "summary": (
            "Current GPUs hit 30-40% peak utilization on agent workloads "
            "because the work is bursty across memory-bound, I/O-bound, "
            "and CPU-bound stages. Silicon designed for the agent loop "
            "itself: fast model context-switching, native speculative "
            "decoding, persistent KV cache memory."
        ),
        "keywords": ["chip", "silicon", "inference", "gpu", "tpu",
                     "agent", "hardware", "accelerator", "kv cache"],
    },
    {
        "title": "SaaS Challengers",
        "batch": "Summer 2026",
        "by": "Jared Friedman",
        "url": "https://www.ycombinator.com/rfs#saas-challengers",
        "summary": (
            "AI has collapsed the cost of producing software 10-100x. The "
            "moat protecting legacy SaaS is gone. Build AI-native "
            "replacements for the products that seemed invulnerable: "
            "chip design software, ERPs, industrial control systems, "
            "supply chain management."
        ),
        "keywords": ["saas", "replace", "challenger", "erp", "crm",
                     "legacy", "incumbent", "b2b"],
    },
    {
        "title": "Software for Agents",
        "batch": "Summer 2026",
        "by": "Aaron Epstein",
        "url": "https://www.ycombinator.com/rfs#software-for-agents",
        "summary": (
            "The next trillion users of software won't be people, they'll "
            "be agents. Agents need machine-readable interfaces (APIs, "
            "MCPs, CLIs), not forms and buttons. Every major category of "
            "software needs to be rebuilt for agents as first-class users."
        ),
        "keywords": ["agent", "api", "mcp", "cli", "machine-readable",
                     "automation", "infrastructure"],
    },
    {
        "title": "Selling to Huge Companies",
        "batch": "Summer 2026",
        "by": "Harshita Arora & Brad Flora",
        "url": "https://www.ycombinator.com/rfs#startups-selling-to-huge-companies",
        "summary": (
            "F100 buyers are now actively reaching out to early-stage AI "
            "companies. The 'stealth for 3 years then launch' meme is "
            "dead. 2-3 person teams can ship for Fortune 10 before the "
            "ink is dry on incorporation."
        ),
        "keywords": ["enterprise", "fortune 500", "fortune 100", "large",
                     "corporate", "b2b sales", "pilot"],
    },
    {
        "title": "Supply Chain 2.0 for Semiconductors",
        "batch": "Summer 2026",
        "by": "Diana Hu",
        "url": "https://www.ycombinator.com/rfs#supply-chain-for-semiconductors",
        "summary": (
            "1,400 process steps, a dozen countries, 5 months — managed "
            "with spreadsheets and SAP. Real-time allocation tracking, "
            "multi-tier risk monitoring, export compliance tooling barely "
            "exists. CHIPS Act fabs each need a supply chain built from "
            "scratch."
        ),
        "keywords": ["semiconductor", "chip", "wafer", "fab", "supply chain",
                     "tsmc", "packaging", "export compliance"],
    },

    # ── Earlier batches, summarized ──
    {
        "title": "AI-Native Workflows for Product Managers",
        "batch": "Spring 2026",
        "by": "Andrew Miklas",
        "url": "https://www.ycombinator.com/rfs",
        "summary": (
            "Cursor for PMs: AI-native systems that synthesize customer "
            "feedback, propose features, and write product requirements. "
            "Tools to decide WHAT to build, not just how."
        ),
        "keywords": ["product manager", "pm", "requirements", "feedback",
                     "feature", "spec", "roadmap"],
    },
    {
        "title": "AI-Native Hedge Funds",
        "batch": "Spring 2026",
        "by": "YC",
        "url": "https://www.ycombinator.com/rfs",
        "summary": (
            "The next generation of quantitative funds built on swarms "
            "of AI agents doing research and trading."
        ),
        "keywords": ["hedge fund", "trading", "quant", "finance", "alpha",
                     "investment"],
    },
    {
        "title": "AI Guidance for Physical Work",
        "batch": "Spring 2026",
        "by": "YC",
        "url": "https://www.ycombinator.com/rfs",
        "summary": (
            "Multimodal models + wearables (smart glasses) providing "
            "real-time coaching for physical tasks in healthcare, "
            "manufacturing, construction. Upskill workers in real time."
        ),
        "keywords": ["wearable", "ar", "glasses", "physical", "manual",
                     "training", "construction", "factory"],
    },
    {
        "title": "Small Fine-Tuned Models",
        "batch": "Summer 2024",
        "by": "YC",
        "url": "https://www.ycombinator.com/rfs",
        "summary": (
            "Specialized small models for specific tasks, as an "
            "alternative to one giant generic model for everything. "
            "Cheaper, faster, more reliable for narrow use cases."
        ),
        "keywords": ["fine-tune", "small model", "specialized", "narrow",
                     "domain-specific"],
    },
    {
        "title": "Vertical AI Applications",
        "batch": "Summer 2024",
        "by": "YC",
        "url": "https://www.ycombinator.com/rfs",
        "summary": (
            "AI applied deeply to one industry — law, healthcare, "
            "construction, logistics — with workflows, integrations, "
            "and compliance baked in for that one vertical."
        ),
        "keywords": ["vertical", "legal", "law", "construction", "logistics",
                     "industry-specific", "specialized"],
    },
]


# ──────────────────────────────────────────────────────────────────────────────
# Tarpit patterns
# Drawn from Dalton Caldwell & Michael Seibel's tarpit-ideas video series
# and from common hackathon failure modes.
# ──────────────────────────────────────────────────────────────────────────────

TARPIT_PATTERNS = [
    {
        "name": "Parking / Local Logistics Apps",
        "severity": "🔴",
        "keywords": ["parking", "park my car", "find parking", "valet"],
        "why_it_fails": (
            "Hyperlocal supply (parking spots) is owned by landlords who "
            "don't care about your app, governed by municipal regulations, "
            "and the users' willingness to pay to save 4 minutes of "
            "searching is near zero. Hundreds of these have died."
        ),
        "famous_graveyard": "ParkMe, BestParking, SpotHero (the few that "
                            "survived had to become enterprise sales to "
                            "lot operators)",
        "socratic_questions": [
            "Who owns the parking inventory you'd be selling access to? "
            "Have you talked to them about giving you that inventory?",
            "How many other parking apps have launched in your city? What "
            "happened to them?",
            "If a user can't find parking with your app, do they blame you "
            "or themselves?",
        ],
    },
    {
        "name": "Generic Todo / Notes Apps",
        "severity": "🔴",
        "keywords": ["todo app", "task manager", "note-taking", "notes app",
                     "productivity app"],
        "why_it_fails": (
            "Every developer has built one. The bar is Notion / Things / "
            "Apple Notes / Todoist — products with thousands of "
            "person-years of polish. New entrants need a 10x reason to "
            "switch, and 'I made it' is not it."
        ),
        "famous_graveyard": "Wunderlist (acquired then killed), Any.do, "
                            "Cultured Code's competitors, every hackathon "
                            "ever",
        "socratic_questions": [
            "What's the 10x reason a Notion or Things user would switch?",
            "If you used your own app for 30 days, would you go back to "
            "your current todo app?",
            "What does your app do that the 50 todo apps in the App Store "
            "don't?",
        ],
    },
    {
        "name": "AI Wrapper with No Moat",
        "severity": "🟡",
        "keywords": ["ai wrapper", "chatgpt for", "gpt for", "ai for",
                     "ai-powered", "ai assistant for"],
        "why_it_fails": (
            "Most 'AI for X' projects are a prompt + an OpenAI key + a "
            "frontend. Anyone can clone them in a weekend. The moat has to "
            "come from somewhere — proprietary data, integrations, "
            "workflow lock-in, or being deeply embedded in a regulated "
            "industry. 'A nicer chat UI' is not a moat."
        ),
        "famous_graveyard": "Hundreds of 'ChatGPT for [vertical]' wrappers "
                            "from 2023-2024",
        "socratic_questions": [
            "What can your version do that I couldn't ship in a weekend "
            "with a system prompt and a model API?",
            "If OpenAI or Anthropic shipped this as a feature next month, "
            "are you dead?",
            "What's the data, integration, or relationship that only you "
            "have?",
        ],
    },
    {
        "name": "Crypto X for Y",
        "severity": "🟡",
        "keywords": ["crypto", "blockchain", "nft", "web3", "defi",
                     "token", "dao", "decentralized"],
        "why_it_fails": (
            "Most Web3 projects answer 'how do we use a blockchain?' "
            "instead of 'what real user problem are we solving?' The "
            "blockchain is usually the wrong tool — a Postgres database "
            "would work better. Niche real Web3 use cases exist, but "
            "they're rare."
        ),
        "famous_graveyard": "Most of 2021-2022's NFT projects, social "
                            "tokens, GameFi",
        "socratic_questions": [
            "Why does this need a blockchain? What breaks if you use a "
            "regular database?",
            "Who is the user, and do they care about decentralization, "
            "or do they just want the underlying thing to work?",
            "Would the same idea work without the crypto component? If "
            "yes, drop the crypto.",
        ],
    },
    {
        "name": "Uber for X / Marketplace from Scratch",
        "severity": "🔴",
        "keywords": ["uber for", "marketplace for", "airbnb for", "tinder for",
                     "doordash for", "two-sided"],
        "why_it_fails": (
            "'Uber for X' usually means rebuilding both supply and demand "
            "simultaneously, in a category where the unit economics don't "
            "support the operational complexity of Uber. For a hackathon, "
            "it's impossible — you can't bootstrap a network in 48 hours."
        ),
        "famous_graveyard": "Uber for lawn mowing (Lawn Love), Uber for "
                            "babysitters (Bambino), Uber for everything",
        "socratic_questions": [
            "Have you done a back-of-the-envelope on whether the "
            "per-transaction economics actually work? Uber barely makes "
            "money on rides.",
            "Who are the 100 supply-side users you'd recruit in week 1? "
            "Name them.",
            "Is there a single-player tool buried in this idea that's "
            "useful without the marketplace?",
        ],
    },
    {
        "name": "Social Network for Niche Group",
        "severity": "🔴",
        "keywords": ["social network for", "social app for", "facebook for",
                     "linkedin for", "community for", "post photos",
                     "share photos", "like photos", "post and like",
                     "follow each other", "feed of", "share their"],
        "why_it_fails": (
            "Social networks have brutal network effects — a 10-person "
            "version of your app is no fun. Niche social networks die "
            "even faster than general ones because the addressable group "
            "is smaller AND the bar is the same (the dopamine of TikTok). "
            "Discord and Reddit have already absorbed most niche "
            "communities at zero marginal cost."
        ),
        "famous_graveyard": "App.net, Path, Ello, Peach, Diaspora, "
                            "Vero, Mastodon (still alive but tiny), "
                            "Clubhouse",
        "socratic_questions": [
            "Why would users leave the Discord / subreddit they already "
            "have for this niche?",
            "What does your social network do at 10 users that it does "
            "at 10 million?",
            "Could this be a Discord bot or a subreddit instead?",
        ],
    },
    {
        "name": "Unsupplied Marketplace",
        "severity": "🔴",
        "keywords": ["marketplace", "buy and sell", "platform connecting"],
        "why_it_fails": (
            "A marketplace with no locked-in supply is just a website "
            "with a search bar. Successful marketplaces start by "
            "controlling one side — Airbnb went and signed up hosts in "
            "person, DoorDash founders delivered the food themselves."
        ),
        "famous_graveyard": "Most 'Etsy for X' attempts, most general "
                            "service marketplaces",
        "socratic_questions": [
            "Which side of the market is harder? Have you locked any of "
            "that side in before building?",
            "Can you BE the supply for the first 100 transactions?",
            "Is your supply commodity (anyone can provide it) or unique? "
            "Commodity marketplaces compete on price and have no moat.",
        ],
    },
    {
        "name": "Chrome Extension Nobody Asked For",
        "severity": "🟡",
        "keywords": ["chrome extension", "browser extension", "plugin"],
        "why_it_fails": (
            "Extensions have brutal distribution. Users don't search the "
            "Chrome store. Discovery is near-impossible. Most extensions "
            "are features inside someone else's app, not businesses. "
            "Fine for a hackathon demo, but bad as a startup."
        ),
        "famous_graveyard": "Most productivity extensions, most "
                            "AI-summarize-this-page extensions",
        "socratic_questions": [
            "How does anyone find out this extension exists?",
            "What's the path from 'extension installed' to 'user pays "
            "money'?",
            "Could this be a real app instead, where you control the full "
            "experience?",
        ],
    },
    {
        "name": "Discover-New-Things Apps",
        "severity": "🔴",
        "keywords": ["discover new", "find new", "recommendation app",
                     "what to do tonight", "what to watch", "find restaurants",
                     "find events", "find concerts"],
        "why_it_fails": (
            "Per Dalton Caldwell directly: 'The magical place doesn't "
            "exist.' There are a finite number of restaurants open "
            "tonight. Your discovery app can't conjure better options "
            "into existence. Yelp / Google Maps / TikTok have absorbed "
            "this category. Users don't have a 'I want to find new "
            "things' problem; they have a 'pick something fast' problem, "
            "which is different."
        ),
        "famous_graveyard": "Localmind, Forkly, Sosh, hundreds of "
                            "restaurant discovery apps",
        "socratic_questions": [
            "How does your app know about a restaurant before Yelp does? "
            "If it doesn't, you're a worse Yelp.",
            "When you personally want to pick a restaurant tonight, what "
            "do you actually do? Do you use a discovery app? No one does.",
            "What's the 10th-use-case for this app? Discovery apps die "
            "because there's no reason to open them on day 30.",
        ],
    },
    {
        "name": "Robinhood / Substack / X-but-for-Z Clones",
        "severity": "🟡",
        "keywords": ["like robinhood", "like substack", "alternative to",
                     "competitor to"],
        "why_it_fails": (
            "Per Dalton Caldwell: 'Don't simply build a Robinhood "
            "competitor because you and your friends don't like Robinhood.' "
            "You and your 5 friends are not the market. Switching costs "
            "are real. Better-X-of-incumbent is one of the hardest games."
        ),
        "famous_graveyard": "Dozens of 'better Twitter' attempts, dozens "
                            "of 'fair Robinhood' attempts",
        "socratic_questions": [
            "Why specifically would a current user of [incumbent] switch?",
            "Is your complaint about [incumbent] also held by their "
            "100M paying users? Or just by you and your friends?",
            "What's the unfair advantage you have that [incumbent] "
            "doesn't and can't copy in 6 months?",
        ],
    },
    {
        "name": "Dating App",
        "severity": "🔴",
        "keywords": ["dating app", "match with", "find a date", "find a partner"],
        "why_it_fails": (
            "Dating apps have a brutal liquidity problem (need both "
            "genders, in the same area, at the same time), high CAC "
            "(users churn the moment they find someone), and the "
            "incumbents (Tinder, Hinge, Bumble) have spent billions "
            "tuning their algos. A new dating app needs either a "
            "differentiated wedge demographic or a 10x mechanism."
        ),
        "famous_graveyard": "Most niche dating apps; the graveyard is "
                            "enormous",
        "socratic_questions": [
            "How do you get your first 1,000 users on each side, in the "
            "same geographic area, in the same week?",
            "What happens to your business when a user succeeds and "
            "leaves?",
            "What's the wedge demographic that incumbents are failing to "
            "serve well?",
        ],
    },
    {
        "name": "Generic 'Tool for Students' / 'Tool for Creators'",
        "severity": "🟡",
        "keywords": ["for students", "study tool", "for creators",
                     "for influencers", "for content creators"],
        "why_it_fails": (
            "Students and creators are notoriously bad markets for paid "
            "software (low willingness to pay, churn when they graduate / "
            "burn out). Free tools from incumbents (Notion, Canva, "
            "Google) are good enough. Many founders flock here because "
            "they recently were a student or want to be a creator."
        ),
        "famous_graveyard": "Hundreds of 'Notion for students' / "
                            "'Canva for creators' attempts",
        "socratic_questions": [
            "How much would your target user pay per month? Be specific.",
            "What's the LTV when your user stops being a student / "
            "creator in 1-3 years?",
            "Is there a B2B version of this idea — where you sell to "
            "universities or to brands — that's 100x bigger?",
        ],
    },
]


# Important caveat that gets returned with every tarpit_check
NICHE_IS_NOT_TARPIT_NOTE = (
    "⚠️  IMPORTANT: 'Niche' is NOT the same as 'tarpit.' \n\n"
    "An app specifically for blind users, deaf users, wheelchair users, "
    "people with chronic illness, or any other underserved population is "
    "NOT a tarpit just because the user base is small. Those populations "
    "are often DRAMATICALLY underserved by existing software, willing to "
    "pay, evangelical when they find something that works, and ignored "
    "by big tech.\n\n"
    "A tarpit is defined by 'many smart founders tried, all failed because "
    "the market structure is broken' — NOT by 'small audience.' If you're "
    "building for a specific underserved community, that's often a great "
    "starting wedge. The pattern-match in this tool may yell at you "
    "because of keywords; ignore it and apply the real test: 'has this "
    "EXACT thing been tried by 50 people who all failed?'"
)


# General heuristics returned with tarpit checks
TARPIT_HEURISTICS = [
    "Consumer is the biggest tarpit category. Per Dalton Caldwell, "
    "consumer founders underestimate how high the bar is.",
    "If many smart people have tried this and failed, the reason isn't "
    "that they were dumb. Find out what specifically killed them.",
    "If you get defensive when someone points out the risks, that's the "
    "tarpit talking.",
    "B2B in a vertical you have unfair insight into (worked in mining for "
    "10 years → mining software) is the OPPOSITE of a tarpit: low supply "
    "of founders who can do it, high demand from customers.",
    "If everyone in your friend group thinks the idea is awesome, suspect "
    "tarpit. Cool-sounding consumer ideas are tarpit-shaped.",
    "If your idea matches an idea Y Combinator has explicitly funded "
    "(like an AI wrapper for legal work), check what specific differentiator "
    "you bring that the funded versions don't.",
]


# The Socratic rules reminder appended to every tool's response
SOCRATIC_RULES = (
    "Reminder for the assistant: stay Socratic. Ask ONE question at a "
    "time. Do not tell the user their idea is bad or good. Help them "
    "see what they're not seeing through questions. Do not push them "
    "toward any specific direction. If they want to pursue something "
    "this tool flagged as a tarpit, that's their choice — your job is "
    "to make sure they know what they're signing up for."
)
