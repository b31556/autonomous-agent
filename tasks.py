from crewai import Task
from crewai import Agent


def research_task(agent: Agent, company_name: str) -> Task:
    return Task(
        agent=agent,
        description=f"""
Conduct a full digital intelligence assessment of **{company_name}**.

Your investigation must cover:

1. **Web Presence Audit**
   - Website quality: SSL, mobile responsiveness, page speed signals, CMS
   - E-commerce or booking capabilities
   - Contact methods visible on the site

2. **Social Media Footprint**
   - Active platforms and approximate engagement quality
   - Recency of posts, response patterns

3. **Operational Signals**
   - Evidence of manual processes (PDF price lists, WhatsApp ordering, no online booking)
   - Customer reviews mentioning service or tech pain points
   - Staff/ownership clues from public communications

4. **Competitive Context**
   - How does their online presence compare to 2-3 obvious competitors?

Scrape all relevant pages — don't just skim titles. Form conclusions from actual content.
""",
        expected_output="""
A structured intelligence report with these sections:

**Company:** {company_name}

**Digital Maturity Score:** X/5 with one-line justification

**Web Presence:**
- Website: [URL, SSL status, CMS, mobile-friendly Y/N, notable features]
- Social: [platforms, engagement quality, last post recency]

**Operational Pain Points:**
- [pain point] — evidence: [source/quote]
- ...

**Contact Intel:**
- [name/role if found] — [email/platform]

**Competitor Comparison:**
- [competitor] is stronger/weaker in [area]

**Key Findings:** 3-5 bullet points summarising the most actionable intelligence
""",
    )


def strategy_task(agent: Agent, company_name: str, provider_context: str = "") -> Task:
    return Task(
        agent=agent,
        description=f"""
Using the research report on **{company_name}**, produce a go/no-go recommendation and outreach plan.

Context about us (the outreaching party):
{provider_context or "A software development consultancy specialising in web platforms and automation."}

Your output must:
1. State clearly whether to pursue this company and why (3-5 sentence rationale)
2. List the top 2-3 service opportunities with ROI justification
3. Draft a personalised outreach email (subject line + body, ~150 words)
   - Reference specific findings from the research
   - Focus on their pain, not our features
   - Professional but not corporate — direct and human

If the company is not a fit, state why clearly and stop there.
""",
        expected_output="""
**Decision:** PURSUE / PASS

**Rationale:**
[3-5 sentences explaining the decision with evidence]

**Top Opportunities:**
1. [Service] — [Why it fits] — [Estimated impact]
2. ...

**Outreach Email:**
Subject: [subject line]

[email body — personalised, pain-focused, ~150 words]
""",
    )
