# Research notes — 4 December 2026

## Executive read

**Candidate:** Gatherwell, an event-specific access brief builder for small
community hosts.

**Why it is worth a test:** accessibility affects a large and diverse population,
while useful access information is often specific to one event, one entrance,
and one date. The product could be simpler than a directory or event-management
suite: a host writes verified details once and shares a portable brief.

**Confidence:** the underlying inclusion need is well supported. The exact
organizer pain, willingness to pay, market size, and low-competition claim are
not yet validated. This is a focused experiment, not a proven business.

## Evidence

1. The [World Health Organization disability fact sheet](https://www.who.int/news-room/fact-sheets/detail/disability-and-health)
   reports that an estimated 1.3 billion people (16% of the world's population)
   experience significant disability. It also notes information and facility
   barriers across health and community participation. This supports the scale
   and importance of inclusion; it does not estimate demand for this product.
2. The [W3C introduction to web accessibility](https://www.w3.org/WAI/fundamentals/accessibility-intro/)
   describes barriers affecting auditory, cognitive, physical, speech, and
   visual access, and says accessibility benefits people in situational
   constraints such as bright light, noise, small screens, and limited
   bandwidth. This supports a broad, plain-language approach rather than a
   wheelchair-only checklist.
3. [W3C's overview of diverse abilities and barriers](https://www.w3.org/WAI/people-use-web/abilities-barriers/)
   emphasizes that abilities, tools, preferences, and needs vary by person and
   circumstance. Gatherwell therefore reports concrete host observations and
   avoids reducing access to a score or binary venue label.
4. The [European Commission's European Accessibility Act overview](https://commission.europa.eu/strategy-and-policy/policies/justice-and-fundamental-rights/disability/european-accessibility-act-eaa_en)
   lists covered products and services including e-commerce, e-books, banking,
   and transport services. This signals wider accessibility attention in
   Europe, but the Act is not evidence that this event-planning prototype is
   compliant or that its customers are covered.
5. The [U.S. Access Board's Section 508 ICT overview](https://www.access-board.gov/ict/)
   describes accessibility standards for federal ICT and electronic documents.
   This is a useful reminder to build the product itself accessibly; it is not
   a legal basis for event-venue claims.

## Alternatives and competitive gap (early scan)

- [AccessAble](https://www.accessable.co.uk/) publishes detailed access guides
  for venues and destinations. That is adjacent evidence that structured
  venue-access information has an established audience. Its guide model is
  not the same as a quick, host-authored brief for a particular event/date.
- Ticketing and event platforms can provide event descriptions and organizer
  contact details. The first-pass search was not reliable enough to verify
  specific field parity across platforms; this must be checked directly during
  customer discovery.
- General event accessibility checklists exist. They are useful guidance, but
  a checklist is not automatically a guest-facing, shareable event access
  profile.

Searches were exploratory, not exhaustive. Search-engine results were noisy and
some provider pages blocked automated retrieval. No defensible competitor count,
market-size estimate, keyword-volume estimate, or low-competition score is
available yet. Do not market the niche as competition-free.

## Working differentiation

1. Event-specific and portable: link the brief from any ticket page, invite, or
   group chat rather than requiring a new venue directory.
2. Host-authored and explicitly unverified: distinguish observation from
   certification.
3. Privacy-first: local draft, no account, analytics, AI API, or server
   persistence in the prototype.
4. Practical, broad access context: entrance, route, seating, toilets, sound,
   quiet space, and a real host contact.

These are product choices, not validated competitive advantages.

## Risks and open questions

- Will small event hosts complete another form, and what would make them reuse
  it?
- Are attendees more confident with measurements and plain description than
  generic labels such as “accessible”?
- How should organizers date and update details when the venue changes?
- The share link includes its contents in the URL fragment. It is not uploaded
  to the service, but users must treat it as public to anyone they share it
  with.
- A host-authored profile can be incomplete or wrong. Gatherwell must not
  imply safety, accessibility certification, or legal compliance.
- Name, trademark, patent, and freedom-to-operate checks have not been done.

## Next research sprint

1. Interview 8 small event organizers and 8 disabled attendees, compensating
   participants where possible.
2. Ask organizers to produce an access description without Gatherwell first;
   record omissions and time.
3. Test the prototype with keyboard-only navigation and screen readers, then
   review it with participants with varied access needs.
4. Compare the same event against at least three event platforms and two
   existing access-guide products.
5. Measure completion time, guest comprehension, trust, and repeated use.
6. Only then decide whether the first paying customer is a venue, recurring
   organizer, ticketing platform, or accessibility consultant.
