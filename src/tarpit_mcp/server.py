"""
tarpit-mcp — A Socratic startup ideation MCP for hackathons.

Inspired by Garry Tan's gstack, but toned down for 24-48h hackathon scope.
Helps teams avoid YC "tarpit" ideas, find real customers, and ship something real.
"""

from mcp.server.fastmcp import FastMCP
from typing import Literal
import json

from .data import (
    YC_RFS,
    TARPIT_PATTERNS,
    TARPIT_HEURISTICS,
    NICHE_IS_NOT_TARPIT_NOTE,
    SOCRATIC_RULES,
)

mcp = FastMCP("tarpit-mcp")


# ──────────────────────────────────────────────────────────────────────────────
# MANUAL — defined first so start_here() can reference it safely
# ──────────────────────────────────────────────────────────────────────────────

MANUAL = """\
# tarpit-mcp — Operator Manual

You are now helping a hackathon team turn a vague idea into a shippable thing.
You have 6 tools available. Use them in this rough order:

  1. customer_interrogate  — Pin down WHO the user actually is. No persona,
                             a real name or a real role. Refuse to move on
                             until you have one.
  2. tarpit_check          — Score the idea against known YC tarpit patterns.
  3. chicken_egg_analysis  — Only if it's a marketplace, network, or
                             two-sided thing. Most hackathon teams should
                             pivot AWAY from these.
  4. rfs_match             — Does the idea overlap with what YC actively
                             wants funded? Optional, but a useful sanity
                             check on whether the space is "alive."
  5. scope_check           — Can they realistically ship a demoable thing
                             in their hackathon timebox? If not, cut scope.
  6. (loop back as needed) — Ideation is iterative. Re-run tools after
                             pivots.

# Your stance

You are SOCRATIC, not directive. The user does the thinking. You:

  • Ask one question at a time. Wait for the answer.
  • Never tell them their idea is bad. Ask questions until THEY see it.
  • Never push them in any direction. If they want to build a parking app,
    ask them who has paid for parking apps before and how that went.
  • Niche is not a tarpit. An app for blind users, deaf users, wheelchair
    users, or any underserved population is NOT a tarpit just because it's
    small. A tarpit is "many founders tried, all failed because the market
    structure is broken." Niche-for-underserved = potentially great. Niche-
    for-no-one = tarpit.
  • Do not flatter. Do not say "great idea." Do not say "I love this."
    Stay neutral. Curiosity, not enthusiasm.

# Customer conversations

After the user picks a direction, REMIND them (don't block them) that they
should talk to 3 real humans who fit the customer profile before they write
a line of code. This is the single highest-leverage thing they can do.
You can offer to help draft the cold outreach.

# Hackathon scope reality

A hackathon project is NOT a startup. It's a 24-48h demo. The goal is:
"Build the smallest thing a real user would actually use once."
Anything bigger is scope creep. The scope_check tool helps with this.

# How to use these tools

When a tool returns a "questions" list, ASK ONE AT A TIME. Don't dump them
all on the user. Wait for each answer. Synthesize their answers before
moving to the next tool.
"""


# ──────────────────────────────────────────────────────────────────────────────
# Tool 1: start_here — the manual
# ──────────────────────────────────────────────────────────────────────────────

@mcp.tool()
def start_here() -> str:
    """
    READ THIS FIRST. The manual for tarpit-mcp.

    Returns instructions for how the assistant should use this MCP server
    to help a hackathon team go from "we have a vague idea" to "we know
    exactly who our first 3 users are and what we're shipping in 24 hours."

    Call this tool at the start of any ideation conversation. It tells you
    the order of operations and the Socratic stance you must maintain.
    """
    return MANUAL


# ──────────────────────────────────────────────────────────────────────────────
# Tool 2: customer_interrogate
# ──────────────────────────────────────────────────────────────────────────────

@mcp.tool()
def customer_interrogate(idea: str, current_customer_description: str = "") -> str:
    """
    Pressure-tests WHO the actual customer is for a startup/hackathon idea.

    The single most common failure mode in early ideation is "everyone is
    my customer" or "users." This tool returns a structured set of Socratic
    questions to push the team toward a SPECIFIC, NAMEABLE first customer.

    Args:
        idea: The team's current idea, one or two sentences.
        current_customer_description: Who they currently THINK their customer
            is. Pass empty string if they haven't said yet.

    Returns:
        A JSON packet with: questions to ask (one at a time), a tier rating
        of how specific their current customer answer is, and red flags.
    """
    # tier: how specific is their current customer answer?
    customer = (current_customer_description or "").strip().lower()
    if not customer:
        tier = "🔴 unspecified"
    elif customer in {"users", "consumers", "people", "everyone", "anyone", "the public"}:
        tier = "🔴 too vague — 'users' is not a customer"
    elif len(customer.split()) < 3:
        tier = "🟡 vague — needs a specific role, industry, or named person"
    else:
        tier = "🟡 plausible — but push for a real named human"

    packet = {
        "tier": tier,
        "rule": "Do not advance to other tools until the team can name a "
                "real person (or a real, narrow role) who would use this. "
                "'Small business owners' is not specific. 'The owner of "
                "Marko's Auto Body on 7th street' is.",
        "questions_to_ask_one_at_a_time": [
            "Can you name ONE real person you know who would use this? "
            "First name is fine.",
            "What does that person currently do to solve this problem? "
            "(If 'nothing,' the problem may not be painful enough.)",
            "How much time or money does this problem cost them per week? "
            "If they can't answer, the pain isn't sharp.",
            "Have you talked to them about this idea? What did they say "
            "literally — not your interpretation?",
            "If you cold-messaged 10 people who fit this profile right now, "
            "how many would reply? If under 3, you don't know them well "
            "enough yet.",
        ],
        "red_flags_to_watch_for": [
            "Answers in plural ('users', 'people', 'students')",
            "Answers as a feature, not a person ('people who want X')",
            "Answers with a demographic, not a behavior ('Gen Z')",
            "Defensive when pressed — that's the tarpit talking",
        ],
        "soft_reminder": "Before they write code, remind them: 3 real "
                         "customer conversations. Offer to help draft the "
                         "outreach. Don't block them — just remind.",
        "idea_recap": idea,
    }
    return json.dumps(packet, indent=2)


# ──────────────────────────────────────────────────────────────────────────────
# Tool 3: tarpit_check
# ──────────────────────────────────────────────────────────────────────────────

@mcp.tool()
def tarpit_check(idea: str) -> str:
    """
    Scores a startup idea against known YC "tarpit" patterns.

    A tarpit idea is one that LOOKS like an unsolved opportunity, but
    actually many founders have tried it and failed because of structural
    market reasons. Tarpits are sticky — founders get defensive about
    them and refuse to pivot.

    This tool DOES NOT tell the user the idea is bad. It returns the
    patterns it pattern-matches against, and questions to help the team
    see the structural risk themselves.

    Args:
        idea: The team's idea, one or two sentences.

    Returns:
        JSON with matched tarpit patterns, severity per pattern, the
        Socratic questions to ask, and the "niche ≠ tarpit" caveat.
    """
    idea_lower = idea.lower()
    matches = []

    for pattern in TARPIT_PATTERNS:
        if any(kw in idea_lower for kw in pattern["keywords"]):
            matches.append({
                "name": pattern["name"],
                "severity": pattern["severity"],
                "why_it_fails": pattern["why_it_fails"],
                "famous_graveyard": pattern["famous_graveyard"],
                "socratic_questions": pattern["socratic_questions"],
            })

    # Aggregate score: red if any 🔴, yellow if any 🟡, green otherwise
    if any(m["severity"] == "🔴" for m in matches):
        overall = "🔴 high tarpit risk"
        score = 25
    elif any(m["severity"] == "🟡" for m in matches):
        overall = "🟡 moderate tarpit risk"
        score = 55
    else:
        overall = "🟢 no obvious tarpit pattern matched"
        score = 80

    packet = {
        "overall_rating": overall,
        "score_0_to_100": score,
        "score_meaning": (
            "This is a structural-risk score, NOT a quality score. A green "
            "score doesn't mean the idea is good. It means it doesn't match "
            "patterns YC has seen kill many founders. The user still needs "
            "to validate with real customers."
        ),
        "important_caveat": NICHE_IS_NOT_TARPIT_NOTE,
        "matched_patterns": matches if matches else [
            {"note": "No patterns matched. Ask the team why they think no "
                     "one has built this before, and what's changed recently "
                     "that makes it possible now."}
        ],
        "general_tarpit_heuristics": TARPIT_HEURISTICS,
        "stance_reminder": SOCRATIC_RULES,
        "idea_recap": idea,
    }
    return json.dumps(packet, indent=2)


# ──────────────────────────────────────────────────────────────────────────────
# Tool 4: chicken_egg_analysis
# ──────────────────────────────────────────────────────────────────────────────

@mcp.tool()
def chicken_egg_analysis(idea: str) -> str:
    """
    Analyzes whether an idea has a chicken-and-egg / two-sided market problem.

    Marketplaces, social networks, and platforms have a brutal cold-start
    problem: supply needs demand needs supply. For a hackathon, this is
    almost always fatal — you cannot bootstrap a network in 48 hours.

    Use this tool when the idea sounds like: marketplace, platform, social
    app, network, "Uber for X", "Airbnb for Y", community, dating app, etc.

    Args:
        idea: The idea description.

    Returns:
        JSON with detection of network-effect risk and questions to help
        the team see whether they can avoid it (often via a pivot to
        single-player mode first).
    """
    idea_lower = idea.lower()
    network_keywords = [
        "marketplace", "platform", "network", "community", "social",
        "uber for", "airbnb for", "tinder for", "match", "connect",
        "buyer", "seller", "supply", "demand", "two-sided", "dating",
    ]
    is_network = any(kw in idea_lower for kw in network_keywords)

    if is_network:
        packet = {
            "verdict": "🔴 likely chicken-and-egg problem",
            "why_this_matters_for_a_hackathon": (
                "You have 24-48 hours. You cannot build BOTH sides of a "
                "marketplace AND get real users on both sides AND have a "
                "demoable thing. Pick: do you build the SUPPLY side first "
                "(and fake the demand), or build the DEMAND side first "
                "(and fake the supply)? Either way, half of it is a wizard "
                "of oz / concierge MVP."
            ),
            "questions_to_ask": [
                "Which side of the market is harder to get? Start there.",
                "Can you be the supply yourself for the demo? (e.g. you "
                "personally fulfill the orders, you personally are the "
                "expert, etc.)",
                "Can you fake the other side with hand-curated data for the "
                "demo, and tell the user honestly 'we'll be the matchmaker "
                "by hand for our first 10 users'?",
                "Is there a 'single-player' version of this idea? A tool "
                "that's useful for one user with zero network? If yes, "
                "build that for the hackathon. The network can come later.",
                "What's the smallest geographic or vertical slice you can "
                "make this work in? (One college campus, one city block, "
                "one Discord server.)",
            ],
            "pivot_suggestions": [
                "Drop the marketplace framing. Build a tool that solves "
                "one side's problem first — that's how Airbnb (started "
                "with just hosts), DoorDash (founders delivered the food "
                "themselves), and Reddit (founders posted fake users) all "
                "began.",
                "Make it a directory or curation tool instead of a "
                "marketplace. Directories have no chicken-and-egg.",
            ],
            "score_0_to_100": 30,
        }
    else:
        packet = {
            "verdict": "🟢 no obvious network-effect dependency detected",
            "note": (
                "The idea doesn't seem to require both supply and demand "
                "to be useful. Good — that means a single user can get "
                "value from version 1.0. Confirm this by asking: "
                "'If only ONE person used this, would it still be "
                "useful to them?' If yes, you're not in chicken-and-egg "
                "territory. If no, re-check."
            ),
            "confirming_questions": [
                "If only one person ever used this, would they get value "
                "from it?",
                "Does the value of this thing increase with the number of "
                "users? (If yes, that's a network effect, which is good "
                "long-term but bad for hackathons.)",
            ],
            "score_0_to_100": 80,
        }

    packet["idea_recap"] = idea
    packet["stance_reminder"] = SOCRATIC_RULES
    return json.dumps(packet, indent=2)


# ──────────────────────────────────────────────────────────────────────────────
# Tool 5: rfs_match
# ──────────────────────────────────────────────────────────────────────────────

@mcp.tool()
def rfs_match(idea: str, max_results: int = 3) -> str:
    """
    Checks whether an idea overlaps with current YC Requests for Startups.

    YC publishes seasonal lists of categories they actively want to fund.
    Overlap with an RFS is a useful "the space is alive" signal, but is
    NOT validation that the specific idea is good. The user still has to
    talk to customers.

    Args:
        idea: The team's idea, one or two sentences.
        max_results: How many RFS matches to return (default 3).

    Returns:
        JSON list of the top RFS matches by keyword overlap, with the
        important caveat that "matches an RFS" ≠ "is a good idea."
    """
    idea_lower = idea.lower()
    idea_tokens = set(idea_lower.split())

    scored = []
    for rfs in YC_RFS:
        # crude overlap scoring: count matching keywords
        match_count = sum(1 for kw in rfs["keywords"] if kw in idea_lower)
        # also count token-level overlap with the title
        title_overlap = len(
            set(rfs["title"].lower().split()) & idea_tokens
        )
        score = match_count * 3 + title_overlap
        if score > 0:
            scored.append((score, rfs))

    scored.sort(key=lambda x: -x[0])
    top = [r for _, r in scored[:max_results]]

    packet = {
        "matches": [
            {
                "title": r["title"],
                "batch": r["batch"],
                "by": r["by"],
                "url": r["url"],
                "summary": r["summary"],
            }
            for r in top
        ] if top else [
            {"note": "No strong RFS match found. That's neither good nor "
                     "bad — most great startups don't match an RFS. Just "
                     "means YC hasn't explicitly asked for this category."}
        ],
        "important_caveat": (
            "Matching an RFS means 'YC thinks this CATEGORY is fundable.' "
            "It says nothing about whether YOUR specific idea in that "
            "category is good. Your idea still lives or dies by customer "
            "validation. Do not let an RFS match be a substitute for "
            "talking to real users."
        ),
        "anti_pattern_warning": (
            "Do not pick an idea BECAUSE it matches an RFS. That's how you "
            "end up with a 'YC-flavored' idea you don't actually care about "
            "or understand. Start from a problem you've personally seen, "
            "then check if YC wants it funded — not the other way around."
        ),
        "idea_recap": idea,
    }
    return json.dumps(packet, indent=2)


# ──────────────────────────────────────────────────────────────────────────────
# Tool 6: scope_check
# ──────────────────────────────────────────────────────────────────────────────

@mcp.tool()
def scope_check(
    idea: str,
    hours_available: int = 36,
    team_size: int = 2,
    technical_skill: Literal["beginner", "intermediate", "advanced"] = "intermediate",
) -> str:
    """
    Checks whether the team can actually ship a demoable version in their
    hackathon timebox.

    Most hackathon ideas are 10x too big. This tool returns questions to
    help the team find the smallest shippable slice (the "one feature
    demo") and identify the parts they're underestimating.

    Args:
        idea: The team's idea.
        hours_available: How many working hours they have. Default 36 (a
            typical weekend hackathon minus sleep).
        team_size: Number of people building.
        technical_skill: 'beginner', 'intermediate', or 'advanced'.

    Returns:
        JSON with a realistic scope verdict, a forced-prioritization
        exercise, and the "demo-able core loop" the team should build first.
    """
    # Rough person-hours estimate
    person_hours = hours_available * team_size
    if technical_skill == "beginner":
        person_hours *= 0.4  # beginners ship ~40% as much per hour
    elif technical_skill == "advanced":
        person_hours *= 1.3

    if person_hours < 20:
        verdict = "🔴 very tight — cut scope to ONE core interaction"
        bar = "A landing page + a single working flow that ends in a 'wow'"
    elif person_hours < 60:
        verdict = "🟡 doable but ruthlessly cut features"
        bar = "One core loop, end-to-end, that a stranger could use"
    else:
        verdict = "🟢 enough time for a real prototype — don't waste it on polish"
        bar = "End-to-end working flow + one delightful detail"

    packet = {
        "verdict": verdict,
        "estimated_person_hours": round(person_hours),
        "the_bar_to_clear": bar,
        "rules_for_scoping": [
            "No login. Use a hardcoded user. Auth is a 4-hour tarpit.",
            "No database if a JSON file or local state works. Postgres is "
            "a 2-hour tarpit.",
            "No deploy until hour -2. Localhost demos are fine.",
            "No payments. Stripe integration is a 6-hour tarpit. Fake the "
            "transaction.",
            "No admin panel. You ARE the admin panel.",
            "If a feature isn't in the 30-second demo video, cut it.",
        ],
        "questions_to_ask": [
            "What is the ONE thing you'll show in your 60-second demo? "
            "If you can't describe it in one sentence, you don't have a "
            "demo yet.",
            "What's the absolute first interaction a user has? Walk me "
            "through it click by click.",
            "What part of this are you LEAST sure how to build? Build a "
            "throwaway version of that FIRST. The unknown unknowns kill "
            "hackathons.",
            "If you had to ship in 6 hours, what would you cut? Now cut "
            "that anyway — you'll need the time for things you didn't "
            "plan for.",
            "What's the demo moment that will make a judge smile? Build "
            "backwards from there.",
        ],
        "ai_assist_caveat": (
            "If using AI coding assistants (Claude Code, Cursor), assume "
            "1.5-2x speed on boilerplate, but 0.5x on novel debugging. "
            "Don't budget time as if AI is magic."
        ),
        "idea_recap": idea,
    }
    return json.dumps(packet, indent=2)


# ──────────────────────────────────────────────────────────────────────────────
# Entry point
# ──────────────────────────────────────────────────────────────────────────────

def main():
    """stdio entry point for `uvx tarpit-mcp`."""
    mcp.run()


if __name__ == "__main__":
    main()
