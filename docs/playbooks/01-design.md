# Playbook 01 — Design

**Project:** po-abhi.github.io — Professional Resume Site · **Domain:** public professional profile / personal-brand digital product

## 1. Purpose

Turn elicited requirements (Playbook 02) into an approved, buildable,
secure and operable design for the resume site — before significant build cost
is committed. At big-organisation scale, design is where most downstream
cost, risk and rework is decided: integration choices, data ownership,
security posture and NFRs are cheap to change on paper and expensive in
production. This playbook covers discovery-to-design, solution / technical /
data / security design, architecture decision records (ADRs), design
reviews, and the approvals and controls that make a design trustworthy.

Context: a plain HTML/CSS personal resume site (no build step) published via GitHub Pages from the `main` branch root, presenting Abhinav Kumar as Senior Product Owner, ANZ Bank, Melbourne, with neumorphism styling, accordions, skill bars and a downloadable synced 2-page PDF — treated in this playbook series as a small public-facing digital product delivered with big-organisation discipline. Primary users: hiring managers, recruiters and professional contacts evaluating a senior product/analytics leader; the site owner as content author.

## 2. Inputs

- Signed-off requirements baseline and traceability matrix (Playbook 02, G1)
- Business capability map, current-state architecture and integration catalogue
- Enterprise architecture principles, approved technology radar, standards
- Data classification, privacy impact assessment (PIA) triggers, regulatory obligations
- NFR catalogue (performance, availability, scalability, security, accessibility)
- Constraints: budget, timeline, vendor contracts, platform capacity
- Project artefacts: Content inventory (every claim on the page and its evidence source); Design tokens / style guide (neumorphism palette, type scale, spacing); Privacy checklist (fields that must never appear publicly); PDF sync record (site ↔ downloadable resume parity check)

## 3. Outputs / artefacts

| Artefact | Owner | Stored |
|---|---|---|
| Solution design document (context, components, integrations, sequence flows) | Solution architect | `docs/design/` in repo (versioned) |
| ADRs — one per significant decision (context, options, decision, consequences) | Tech lead / architect | `docs/adr/NNNN-title.md` |
| Data design (models, contracts, lineage, retention, classification) | Data architect | `docs/design/data.md` |
| Security design + threat model (STRIDE), control mapping | Security architect | `docs/design/security.md` |
| NFR specification with measurable targets and test approach | Product Owner + architect | Design doc §NFR |
| Interface contracts (APIs, events, file/data contracts) with versioning rules | Integration lead | Repo `contracts/` |
| Design review record + conditions/actions | ARB chair | Decision log |
| Updated traceability matrix (requirement → design element) | Business analyst | Playbook 02 artefact |

## 4. Step-by-step process

### Step 1 — Discovery-to-design framing (week 0–1)
1. Confirm problem, outcomes and scope boundaries from the G1 baseline;
   list explicit non-goals to prevent design creep.
2. Map current state: systems, data flows, pain points, integration points.
   For the resume site, start from the existing codebase (Plain HTML/CSS, GitHub Pages, GA4, Python PDF builder (`tools/build_resume.py`)) and
   document what is reused, replaced or retired.
3. Identify design drivers: the 3–5 quality attributes that matter most
   (e.g. correctness, privacy, reliability) and rank them — trade-offs are
   decided against this ranking, not by opinion.
4. Stakeholder design workshop: walk through candidate approaches
   (e.g. adding a Selected Projects section, updating role/title, or refreshing the design system) with users, operations and risk partners present.

### Step 2 — Solution design
1. Context diagram: actors, systems, trust boundaries, data classifications.
2. Component design: responsibilities, interfaces, failure modes per component.
3. Integration design: synchronous vs event-driven, idempotency, retries,
   ordering, back-pressure, contract versioning and consumer-driven tests.
4. UX / service design: journeys, accessibility (WCAG 2.2 AA), content
   design, error states, empty states, offline/degraded behaviour.
5. Options analysis: at least two viable options for major choices, scored
   against design drivers, cost (build + run), risk and time.

### Step 3 — Technical & data design
1. Data models, ownership (system of record per entity), lineage and quality rules.
2. Storage, caching, search, analytics separation (operational vs reporting).
3. Environments and platform design: accounts/subscriptions, networking,
   identity, secrets, observability hooks designed in — not bolted on.
4. Migration design if replacing existing capability: dual-run, cutover,
   rollback of data, reconciliation.
5. Cost design: unit economics at expected scale, guardrails/alerts
   (for this project: see risks table — cost blow-outs are a design defect).

### Step 4 — Security & privacy design
1. Threat model (STRIDE) per trust boundary; abuse cases alongside use cases.
2. Authentication/authorisation model, least privilege, segregation of duties.
3. Encryption in transit/at rest, key management, secrets handling.
4. Privacy by design: data minimisation, purpose limitation, retention and
   deletion, PIA where personal information is involved.
5. Audit logging design: who did what, when — sufficient for audit evidence
   without logging sensitive payloads.

### Step 5 — NFRs made measurable
| NFR | Target (example pattern) | Verified by |
|---|---|---|
| Availability | 99.9% monthly for user-facing paths | SLO dashboards, error budget |
| Performance | p95 response within agreed budget at peak load | Performance test (Playbook 03) |
| Scalability | 3× current peak without redesign | Load test + capacity model |
| Security | Zero critical findings at release | SAST/DAST/dependency scan gates |
| Accessibility | WCAG 2.2 AA | Automated + manual audit |
| Recoverability | RTO/RPO agreed per data class | Restore drill evidence |

Replace example targets with project-agreed values at G2; unmeasurable NFRs
("fast", "secure") are rejected at design review.

### Step 6 — ADRs
Write an ADR for every decision that is expensive to reverse: platform,
data store, integration style, build-vs-buy, security model. Template:

```markdown
# ADR-NNNN: Title
Status: proposed | accepted | superseded by ADR-XXXX
Context: forces at play, constraints, design drivers
Options considered: A / B / C with trade-offs
Decision: chosen option and why
Consequences: positive, negative, follow-up actions
```

### Step 7 — Design reviews & approval (G2)
1. Internal peer review (architect + tech lead + QA + operations).
2. Security/privacy review; risk partner review where regulated.
3. Architecture review board (ARB): approve, approve with conditions, or
   reject with remediation. Conditions get owners and dates.
4. Record decision, dissent and risk acceptances in the decision log.

## 5. Roles / RACI

| Activity | Responsible | Accountable | Consulted | Informed |
|---|---|---|---|---|
| Solution design | Solution architect | Lead architect | Product Owner, engineers, operations | Steering committee |
| Security & privacy design | Security architect | CISO delegate | Privacy, risk, engineering | ARB |
| Data design & contracts | Data architect/engineer | Data owner | Consumers, analytics, audit | Product council |
| ADRs | Tech lead | Lead architect | Delivery teams | All engineers |
| Design approval (G2) | ARB chair | Executive sponsor (risk acceptance) | Risk/compliance, delivery lead | Steering committee |

## 6. Governance & controls

- **No build before G2** for material change; spikes/prototypes allowed with
  time-box and throwaway-or-harden decision recorded.
- Design artefacts versioned in git; changes via pull request with architect review.
- Standards compliance: deviations require a waiver (owner, expiry, compensating control).
- Project controls:
  - Every publish is a reviewed commit on `main`; no direct unreviewed edits to `index.html` in a big-org adaptation (PR + checks)
  - Privacy gate: automated scan for phone-number/address patterns before merge
  - Site and PDF released together; parity verified before the release is called done
  - Analytics changes reviewed for consent/privacy; no tracking beyond stated purpose
- Independent assurance: internal audit may sample design evidence at any gate.
- Vendor/third-party designs reviewed to the same standard; no black boxes
  for critical paths without exit strategy and data-return clauses.

## 7. Quality gates / definition of done (design)

- [ ] Requirements traceability: every in-scope requirement maps to a design element
- [ ] Options analysis present for major decisions; ADRs accepted
- [ ] Threat model + PIA (if triggered) reviewed by security/privacy
- [ ] NFRs measurable, with test approach per NFR
- [ ] Interface/data contracts versioned and consumer-reviewed
- [ ] Operability: monitoring, alerting, runbooks, support model designed
- [ ] Cost model reviewed (build + run at scale); guardrails specified
- [ ] ARB approval recorded; conditions owned and dated

## 8. Risks & mitigations

| Risk | Impact | Mitigation |
|---|---|---|
| Private data published (mobile, address, internal ANZ detail) | High | Privacy checklist gate, pre-publish diff review, no secrets/private fields in repo |
| Inaccurate or overstated claims damaging credibility | High | Claims-evidence inventory, peer review, keep titles consistent with LinkedIn |
| Site/PDF drift (two versions of the truth) | Medium | Single-source content, `tools/build_resume.py` sync step in release checklist |
| Accessibility or mobile rendering failure | Medium | WCAG checks, device matrix testing, performance budget |
| Broken publish taking the site offline | Low | GitHub Pages preview, revert-by-commit rollback, link checking in CI |
| Over-engineering for hypothetical scale | Medium | Design drivers ranked; YAGNI with explicit scale triggers |
| Design by committee / decision paralysis | Medium | Single accountable architect; time-boxed reviews; dissent recorded, decision stands |
| Shadow architecture (teams bypassing ARB) | High | Pipeline checks for standards; architecture fitness functions in CI |

## 9. Metrics / KPIs

- Design rework rate: % of build stories reopened for design gaps (target <10%)
- ADR cycle time and % decisions with recorded options analysis
- Gate first-pass rate at G2; conditions closed on time
- NFR defect escapes to production (target zero Sev-1)
- Visits, PDF downloads and contact click-through (GA4)
- Lighthouse performance/accessibility scores (target 90+)
- Content freshness: days since last verified update
- Broken links / publish failures (target zero)
- Recruiter feedback quality (qualitative)

## 10. Templates & checklists

**Design review checklist:** context diagram current · trust boundaries marked ·
data classification per flow · failure modes per component · NFR targets +
tests · cost guardrails · operability/runbooks · rollback/migration ·
accessibility · traceability updated.

**Spike charter:** question · time-box · success criteria · decision it informs ·
throwaway vs harden.

Next: [Requirements elicitation](02-requirements-elicitation.md) ·
[Agile/DevOps](03-agile-dev-test-devops.md) · [Release](04-release-to-production.md)


## 11. Worked example — po-abhi.github.io — Professional Resume Site

Scenario: e.g. adding a Selected Projects section, updating role/title, or refreshing the design system. Walked through this playbook, that means
a worked design decision, recorded as an ADR, with options scored against the ranked design drivers; the losing options and their trade-offs stay in the record so future teams understand why, not just what. Concretely for the resume site:

1. **Frame it.** State the outcome in one sentence, name the business owner,
   and list what is explicitly out of scope. Link the relevant project
   artefacts: Content inventory (every claim on the page and its evidence source); Design tokens / style guide (neumorphism palette, type scale, spacing); Privacy checklist (fields that must never appear publicly); PDF sync record (site ↔ downloadable resume parity check).
2. **Evidence before opinion.** Bring data — current metrics, user evidence,
   incident/support history — to the first working session. Decisions made
   without evidence are recorded as assumptions with an owner and a date to
   validate them.
3. **Options, not a single path.** Present at least two viable approaches
   with cost (build + run), risk, time and reversibility. Score them against
   the ranked design drivers / WSJF, and record dissent.
4. **Controls in-line.** Apply the project controls as you go, not at the end:
   - Every publish is a reviewed commit on `main`; no direct unreviewed edits to `index.html` in a big-org adaptation (PR + checks)
   - Privacy gate: automated scan for phone-number/address patterns before merge
   - Site and PDF released together; parity verified before the release is called done
   - Analytics changes reviewed for consent/privacy; no tracking beyond stated purpose
5. **Gate it.** Take the output through the relevant stage gate (see
   [index](README.md)) with an evidence pack, not a slide deck. Conditions
   from the gate become dated, owned actions tracked to closure.
6. **Measure it.** Baseline the metrics before the change and report against
   them after: Visits, PDF downloads and contact click-through (GA4); Lighthouse performance/accessibility scores (target 90+); Content freshness: days since last verified update.

## 12. Anti-patterns (what good looks like by contrast)

| Anti-pattern | Why it hurts at scale | Do this instead |
|---|---|---|
| Heroics and tribal knowledge | Single points of failure; unauditable | Playbooks, runbooks, pairing, evidence in git |
| Big-bang scope / release | Risk concentrated; rollback impossible | Thin slices, progressive delivery, feature flags |
| Approvals by inbox | No audit trail; segregation of duties unenforceable | Workflow/toolchain approvals with identity |
| Testing as a phase at the end | Defects found when cheapest to fix has passed | Shift-left: tests and controls in the pipeline |
| Metrics as theatre | Gaming, vanity numbers, no learning | Outcome metrics + DORA, reviewed with context |
| Silent risk acceptance | Risk owned by nobody until it materialises | Named, time-boxed risk acceptance at a gate |
| Copy-paste from another project | Wrong constraints imported unnoticed | Tailor explicitly (below) and record decisions |

## 13. Tailoring this playbook

- **Small change** (config, content, minor enhancement): light-touch path —
  delta requirements, ADR only if architecture changes, standard pipeline,
  standard change. Record the tailoring in the change record.
- **Material change** (new capability, integration, data, regulated
  activity): full playbook, all gates, independent security/risk review.
- **Emergency fix:** expedited path with retrospective evidence and PIR —
  speed is allowed, invisibility is not.
- Tailoring decisions are approved by the delivery lead at G1 (or in the
  change record for small changes) and revisited at the PIR. If a control
  is tailored out, name the compensating control.

## 14. References & related artefacts

- [Playbook index, governance model and stage gates](README.md)
- [Solution design — architecture, network, security perimeter and infrastructure diagrams](../solution-design.md)
- Project artefacts: Content inventory (every claim on the page and its evidence source); Design tokens / style guide (neumorphism palette, type scale, spacing); Privacy checklist (fields that must never appear publicly); PDF sync record (site ↔ downloadable resume parity check)
- Technology context: Plain HTML/CSS, GitHub Pages, GA4, Python PDF builder (`tools/build_resume.py`)
- Release context: continuous publish on merge to `main` via GitHub Pages, with the PDF rebuilt and verified in the same release
- Enterprise standards to align with (adapt names to your organisation):
  architecture principles, secure SDLC, change management policy, records
  retention, privacy and data classification standards.
