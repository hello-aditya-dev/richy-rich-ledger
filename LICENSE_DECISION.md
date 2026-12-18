# LICENSE_DECISION.md

> Licensing analysis for a **public but commercial** repository. No licence
> file is applied until the owner makes an explicit choice. This document is
> the reference for that decision (pending decision, `pending-approval`
> label).

## 1. Public visibility is not open source

A GitHub repository being public only means people can *read* it. Copyright
law still applies to everything in it. With **no `LICENSE` file**, the
repository defaults to **"all rights reserved"**: readers may view and fork
for reading on GitHub, but they have no legal right to copy, modify,
redistribute or reuse the content commercially. That is a valid, deliberate
state for the planning material of a commercial product.

## 2. What is in this repository, commercially

- Product strategy, feature specifications, roadmaps and business models —
  commercially sensitive strategy even though intentionally published.
- Architecture and database design — substantial creative/engineering work.
- Research with curated sources.
- No application source code yet (see D-002).

The owner's stated intent is a **legitimate commercial product**. Nothing in
the directive requires granting reuse rights to third parties.

## 3. Options considered

| Option | Grant to the public | Commercial impact | Notes |
| --- | --- | --- | --- |
| **No licence (all rights reserved)** — current state | View only; no reuse rights | Maximum protection; no obligations | Default copyright applies automatically; needs no file |
| MIT | Nearly unrestricted reuse, even commercial | Gives away the blueprint; weak patent grant | Only sensible if community contribution becomes a goal |
| Apache-2.0 | As MIT plus explicit patent licence | Same as MIT plus defensive patent provisions | Heavier legal machinery |
| BSL 1.1 / Polyform (source-available) | Non-production or non-commercial use, converts to a licence after a change date | Complex to manage for docs-only repo | Designed for source code, not plans |
| Dual licensing | Community under OSS; commercial under separate terms | Meaningful mainly with source code published | Premature now |

## 4. Copyright considerations

- Under copyright law (including India's Copyright Act, 1957, and the Berne
  Convention), literary and artistic works — which includes these documents
  and diagrams — are protected automatically on creation; no registration is
  needed to hold rights.
- Authorship and ownership should stay with the project owner. Contributors
  are asked (via `CONTRIBUTING.md`) to accept that the owner retains full
  commercial ownership of the material.
- The **future application source code** will need its own licensing
  decision (proprietary by default, given the commercial intent). That
  decision is separate and should not be pre-empted here.

## 5. Recommendation

**Remain unlicensed (all rights reserved) for now.** Add a short licence
notice to the README only if the owner wants the position to be explicit
(e.g. "© 2026 Richy Rich project owner. All rights reserved."). Revisit when:
(a) the application repository is created, (b) community contribution of
documentation is desired, or (c) legal counsel advises otherwise.

## 6. What requires the owner's explicit approval

Adding **any** `LICENSE` file to this repository — including MIT, Apache-2.0,
or a proprietary EULA — requires explicit owner authorisation recorded in
`DECISIONS.md` (currently D-004, status: proposed). No agent may add one
autonomously.
