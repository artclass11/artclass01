# Gatherwell

**Make room for everyone.**

Gatherwell helps small community-event hosts write a clear, practical access
brief before guests arrive. It turns known details about the entrance, route,
seating, facilities, sound, and host contact into one easy-to-share page.

> **Working product name:** Gatherwell. Brand, domain, and trademark clearance
> have not been completed. This is a research-backed MVP hypothesis, not a claim
> that the problem or product is legally unique.

## Why this project

The gap is not another venue rating directory. It is the event-specific,
host-authored context that a directory or ticket page may not capture: which
entrance to use for this event, what the route is like today, where the quiet
space is, and who can answer a question.

This is especially relevant to independent community spaces and volunteer
organizers, who may not have an accessibility coordinator or a web team.
Gatherwell is designed to work without an account, AI service, analytics, or
server-side storage.

## Try it locally

```bash
python -m venv .venv
. .venv/bin/activate
pip install -e '.[test]'
uvicorn app.main:app --reload
```

Open [http://127.0.0.1:8000](http://127.0.0.1:8000). Drafts stay in the current
browser. Sharing encodes the brief in the URL fragment; it is not uploaded to a
Gatherwell server, but anyone with the link can read its contents. Avoid putting
private or sensitive information in a shared brief.

## Product surfaces

- **Web app:** responsive access-brief builder, live preview, print, local save,
  and shareable self-contained link.
- **API:** FastAPI checklist and validation endpoints. The API does not save or
  publish submitted brief data.
- **MCP:** run `python -m gatherwell_mcp.server` for checklist and validation
  tools. The tools do not publish or store information.
- **Research:** dated evidence, competitive notes, assumptions, and validation
  plan in [`docs/RESEARCH.md`](docs/RESEARCH.md).

## Safety and inclusion

- Host-reported observations are not an accessibility rating or certification.
- Unknown details remain explicitly unknown; never infer that a venue is
  accessible.
- Guests should be able to contact a real organizer to ask about their needs.
- No disability or medical information is requested.
- Review the page with disabled guests and local accessibility advocates before
  relying on it for real events.

## Validation before commercialization

The current opportunity is a hypothesis. Interview at least 8 organizers and 8
attendees, test the brief with assistive technology users, and compare the
workflow with ticketing-platform fields and existing venue-access guides.
Measure completion time, missing-detail reduction, and attendee confidence.
Do not make legal-compliance claims.

## Commercial inquiry

[Buy or license Gatherwell](https://www.instagram.com/amormagics/)

The source is publicly visible, but is proprietary. Use, copying,
redistribution, or derivative works require written permission; see
[`LICENSE`](LICENSE). Public visibility cannot technically prevent copying.
