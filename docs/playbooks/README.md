# Delivery Playbooks — po-abhi.github.io — Professional Resume Site

End-to-end delivery playbook series for **po-abhi.github.io — Professional Resume Site**: a plain HTML/CSS personal resume site (no build step) published via GitHub Pages from the `main` branch root, presenting Abhinav Kumar as Senior Product Owner, ANZ Bank, Melbourne, with neumorphism styling, accordions, skill bars and a downloadable synced 2-page PDF — treated in this playbook series as a small public-facing digital product delivered with big-organisation discipline.

These playbooks describe how the resume site would be delivered **at scale in a
large organisation** — multiple teams, formal governance, segregation of
duties, audit evidence — while staying true to what this project actually is.
They are written for product owners, delivery leads, engineers, architects,
risk/compliance partners and executives who need one consistent way of
working from first idea to production and beyond.

## The playbooks

| # | Playbook | Question it answers | Primary output |
|---|---|---|---|
| 01 | [Design](01-design.md) | What are we building, and is the design sound, secure and buildable? | Approved solution design + ADRs |
| 02 | [Requirements elicitation](02-requirements-elicitation.md) | What does each stakeholder actually need — custom, not assumed? | Signed-off, traceable backlog |
| 03 | [Agile delivery, testing & DevOps](03-agile-dev-test-devops.md) | How do teams build, test and ship safely at cadence? | Working software in pre-prod, evidence pack |
| 04 | [Release to production](04-release-to-production.md) | How does change reach production without harming users? | Released change + hypercare + PIR |

The current-state and target-state architecture these playbooks govern is documented in the [solution design](../solution-design.md), including network topology, security perimeter and infrastructure diagrams.

Read them in order for a new initiative; use them individually for a change
of that type (e.g. adding a Selected Projects section, updating role/title, or refreshing the design system).

## End-to-end delivery map

```
Discover ──► Elicit ──► Design ──► Build/Test ──► Release ──► Operate/Improve
 (02)        (02)       (01)        (03)           (04)         (04 + 03)
   │           │          │           │              │              │
   └─ G0 ──────┴── G1 ────┴── G2 ─────┴──── G3 ──────┴──── G4 ──────┘
        stage gates: no gate, no progression (see below)
```

1. **Discover & elicit (Playbook 02).** Stakeholder mapping, workshops,
   shadowing/process mining, custom requirements, prioritisation.
2. **Design (Playbook 01).** Solution, technical, data and security design;
   architecture decision records (ADRs); NFRs; design authority approval.
3. **Build, test, DevOps (Playbook 03).** Agile cadence at scale, CI/CD,
   test strategy, environments, observability, controls in the pipeline.
4. **Release (Playbook 04).** Change management, progressive delivery,
   rollback, go/no-go, hypercare, post-implementation review (PIR).
5. **Operate & improve.** Incident/problem management, metrics review,
   backlog re-prioritisation — feeding the next discovery cycle.

## Governance model (big-organisation)

| Forum | Cadence | Chair | Decisions it owns |
|---|---|---|---|
| Steering committee | Monthly (fortnightly near release) | Executive sponsor | Funding, scope trade-offs, go/no-go escalation, benefits |
| Product council | Fortnightly | Product Owner | Roadmap, prioritisation (WSJF), release scope |
| Architecture review board (ARB) | Weekly / on demand | Chief/lead architect | Design approval, ADR ratification, tech-debt exceptions |
| Risk & compliance forum | Monthly + gate reviews | Risk partner | Regulatory, privacy, security risk acceptance |
| Change advisory board (CAB) | Weekly (emergency CAB on call) | Change manager | Production change approval, release windows |
| Delivery sync (scrum of scrums / PI sync) | Weekly | Delivery lead / RTE | Dependencies, impediments, integration readiness |

**Principles.** (1) Decisions at the lowest competent level; escalate only
risk, cost or scope beyond delegated authority. (2) Every gate produces
*evidence*, not just a meeting. (3) Segregation of duties: author ≠ approver
for design, code, requirements sign-off and production release.
(4) Risk acceptance is explicit, time-boxed and owned by name — never silent.
(5) Audit trail by default: decisions, approvals and artefacts are versioned
in git / the delivery toolchain, not in inboxes.

## Stage gates

| Gate | Entry evidence | Approver | Exit criteria |
|---|---|---|---|
| G0 — Idea / intake | Problem statement, sponsor, rough sizing | Product council | Worth discovery; funded for elicitation |
| G1 — Requirements baseline | Elicited requirements, traceability matrix, prioritised backlog | Product Owner + business owner | Signed-off scope; change control active |
| G2 — Design approval | Solution design, ADRs, NFRs, threat model | ARB + security | Design approved; build may start |
| G3 — Release readiness | Test evidence, UAT sign-off, rollback plan, runbooks | CAB + Product Owner | Go decision recorded |
| G4 — Benefits / PIR | Hypercare report, metrics vs baseline, PIR actions | Steering committee | Benefits tracked; lessons into backlog |

A gate may be passed *with conditions* (dated, owned actions) or failed with
a remediation plan. Skipping a gate requires steering-committee risk
acceptance recorded in the decision log.

## RACI at scale

| Role | Accountable for |
|---|---|
| Site owner / product owner | Owns content accuracy, positioning and every publish decision |
| Content reviewer (trusted peer/mentor) | Challenges claims, tone and readability before major updates |
| Design / front-end | Owns neumorphism design system, responsiveness and accessibility |
| Privacy reviewer | Ensures no private data (mobile number, home address) is ever published |
| Analytics owner | Owns GA4 measurement, consent and reporting on visits/downloads |
| Platform (GitHub Pages) | Owns hosting, TLS, custom domain/DNS if added, and availability |

Detailed RACI tables live in each playbook. At scale, add: release train
engineer (RTE), scrum masters, QA lead, DevOps/platform team, service
owner (run), vendor manager (if third parties deliver), and internal audit
as independent assurance (informed, never responsible — independence).

## Project-specific artefacts (all playbooks reference these)

- Content inventory (every claim on the page and its evidence source)
- Design tokens / style guide (neumorphism palette, type scale, spacing)
- Privacy checklist (fields that must never appear publicly)
- PDF sync record (site ↔ downloadable resume parity check)

## Controls that apply everywhere

- Every publish is a reviewed commit on `main`; no direct unreviewed edits to `index.html` in a big-org adaptation (PR + checks)
- Privacy gate: automated scan for phone-number/address patterns before merge
- Site and PDF released together; parity verified before the release is called done
- Analytics changes reviewed for consent/privacy; no tracking beyond stated purpose
- Branch protection, mandatory peer review and CI checks on every repo;
  no direct commits to the default branch in the scaled model.
- Secrets never in git; secret scanning in CI; credentials via vault /
  workload identity, rotated on exposure.
- Every production change traceable: requirement → design → code → test →
  change record → release (see traceability in Playbook 02).

## Metrics that matter

- Visits, PDF downloads and contact click-through (GA4)
- Lighthouse performance/accessibility scores (target 90+)
- Content freshness: days since last verified update
- Broken links / publish failures (target zero)
- Recruiter feedback quality (qualitative)
- Delivery flow: lead time, deployment frequency, change-failure rate,
  mean time to restore (DORA), escaped defects per release.

## How to use this series

- **New initiative:** start at Playbook 02, gate by gate.
- **Enhancement:** light-touch path — confirm requirements delta (02),
  design delta/ADR if architecture changes (01), normal pipeline (03),
  standard change (04).
- **Incident-driven fix:** Playbook 04 emergency change path, PIR mandatory.
- Tailor, don't copy-paste: record tailoring decisions in the project
  delivery plan and have the delivery lead approve them at G1.

*Australian English. Technology context: Plain HTML/CSS, GitHub Pages, GA4, Python PDF builder (`tools/build_resume.py`). Release context:
continuous publish on merge to `main` via GitHub Pages, with the PDF rebuilt and verified in the same release.*


## Worked end-to-end example

Take a typical change for the resume site — e.g. adding a Selected Projects section, updating role/title, or refreshing the design system — and run it
through the gates: elicited with the stakeholders who live with the outcome
(02), designed with options and ADRs (01), built in thin slices behind
pipeline controls (03), released progressively with abort triggers and
hypercare (04), then measured against the baseline at G4. Each gate's
evidence pack is small because the toolchain produced it as a by-product:
traceability matrix, ADRs, PR/test records, change record, PIR.

## Anti-patterns this series is designed to prevent

- Building the wrong thing well (skipping elicitation), designing in a vacuum
  (no operability/security), big-bang integration, release-day heroics, and
  silent risk acceptance. Each playbook names its local anti-patterns and
  the compensating practice.

## Tailoring

Small, low-risk changes take the light-touch path in each playbook;
material or regulated changes take the full path. Tailoring is recorded and
approved — never assumed. See §13 of each playbook.
