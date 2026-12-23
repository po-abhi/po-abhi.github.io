# Playbook 04 — Release to Production

**Project:** po-abhi.github.io — Professional Resume Site · **Domain:** public professional profile / personal-brand digital product

## 1. Purpose

Move an approved increment of the resume site into production safely,
reversibly and auditably — with formal change management, progressive
delivery, a rehearsed rollback, hypercare, and a post-implementation review
that turns every release into organisational learning. At big-organisation
scale, release is a controlled business event, not a deployment command:
users, support, risk and regulators may all be affected.

Release context: continuous publish on merge to `main` via GitHub Pages, with the PDF rebuilt and verified in the same release. Context: a plain HTML/CSS personal resume site (no build step) published via GitHub Pages from the `main` branch root, presenting Abhinav Kumar as Senior Product Owner, ANZ Bank, Melbourne, with neumorphism styling, accordions, skill bars and a downloadable synced 2-page PDF — treated in this playbook series as a small public-facing digital product delivered with big-organisation discipline.

## 2. Inputs

- Release candidate + G3 evidence pack (Playbook 03): test/UAT sign-off,
  security scan results, artefact version/SBOM
- Change record with impact, risk, implementation and rollback plans
- Communications plan (users, support, stakeholders), training if needed
- Release window, freeze calendar (e.g. finance close, peak periods), CAB schedule

## 3. Outputs / artefacts

| Artefact | Owner |
|---|---|
| Approved change record (CAB decision, conditions) | Change manager |
| Release plan (sequence, timings, owners, checkpoints, abort criteria) | Release manager |
| Go/no-go record (signed, with dissent/risk acceptances) | Product Owner + service owner |
| Deployment log + verification results (smoke tests, metrics) | Release engineer |
| Hypercare report (incidents, user feedback, metric watch) | Service owner |
| Post-implementation review (PIR) with actions | Delivery lead |
| Updated runbooks, support knowledge, traceability (release ↔ stories) | Team |

## 4. Step-by-step process

### Step 1 — Release planning (T-2 to T-4 weeks)
1. Confirm scope freeze for the release; late scope = next release or
   formal change with steering approval.
2. Sequence dependencies (data migration, config, third parties, comms).
3. Choose delivery pattern (below) and define abort/rollback triggers
   *before* release day — numeric thresholds, not vibes.
4. Book window avoiding freezes/peaks; confirm support/on-call coverage.

### Step 2 — Change management & CAB
1. Raise change record: description, impact, risk assessment, test evidence,
   rollback plan, implementation steps, verification steps.
2. CAB review: standard (pre-approved, low-risk, repeatable), normal
   (CAB approval), or emergency (eCAB, retrospective record within 24h).
3. Conditions from CAB tracked to closure before go/no-go.

### Step 3 — Progressive delivery patterns
| Pattern | Use when | Rollback |
|---|---|---|
| Feature flag | Behaviour change, gradual user exposure | Flag off (seconds) |
| Canary (1% → 10% → 50% → 100%) | High-traffic / high-risk change | Halt + revert cohort |
| Blue-green | Platform/infra change, instant cutover needed | Switch traffic back |
| Ring / pilot group | Custom stakeholder cohorts (e.g. adding a Selected Projects section, updating role/title, or refreshing the design system) | Pilot opts out, fix forward |
| Big-bang (exception) | Regulatory date, unavoidable cutover | Rehearsed back-out plan, steering risk acceptance |

Database/data changes: expand-and-contract (backward-compatible first,
contract later) so rollback never requires data loss.

### Step 4 — Go / no-go (G3, T-1 day and T-0)
Checklist (all must be green or risk-accepted by name):
- [ ] UAT + business sign-off; Sev-1/2 defects zero or waived with workaround
- [ ] Security/privacy gates green; no critical vulnerabilities
- [ ] Performance at NFR targets; capacity headroom confirmed
- [ ] Rollback rehearsed in pre-prod; abort triggers agreed
- [ ] Monitoring/alerts live; dashboards watched by named humans
- [ ] Support briefed, knowledge articles ready, comms sent/scheduled
- [ ] CAB approval current; window/freeze compliance confirmed
- [ ] Data backup/snapshot taken where applicable; restore path known

### Step 5 — Deployment & verification
1. Execute release plan step-by-step with a single release commander;
   comms channel open; decision log timestamped.
2. Smoke tests on critical journeys immediately; compare key metrics
   (errors, latency, business KPIs) against baseline for each canary step.
3. Abort on trigger breach — rollback first, diagnose second. No heroics.
4. Confirm release complete; update change record, status page/comms.

### Step 6 — Hypercare (typically 1–2 weeks)
Heightened monitoring, daily triage with PO/service owner/support, fast-track
fix path (still change-controlled), user feedback channel monitored,
success metrics vs baseline reported to steering.

### Step 7 — Incident & problem management (if things go wrong)
- Incident: restore service first (rollback/flag-off), severity-based
  comms, incident commander, timeline kept.
- Problem: root-cause analysis (5 Whys / fault tree), corrective actions
  into backlog with owners; repeat incidents escalated to steering.
- Regulatory/notification obligations assessed with risk/legal immediately.

### Step 8 — Post-implementation review (PIR, within 2 weeks)
What was planned vs happened, metrics vs baseline, incidents, gate
effectiveness, actions (owned, dated) into Playbooks 01–03. PIR summary to
steering; benefits tracking continues to G4.

## 5. Roles / RACI

| Activity | Responsible | Accountable | Consulted | Informed |
|---|---|---|---|---|
| Release planning | Release manager | Product Owner | Delivery, support, risk | Stakeholders |
| Change approval (CAB) | Change manager | CAB chair | Service owner, security | Delivery teams |
| Go/no-go decision | Product Owner + service owner | Executive sponsor (risk acceptance) | QA, security, support | Steering committee |
| Deployment execution | Release engineer | Release commander | Platform, DBA/data, vendors | Support / comms |
| Hypercare & incident response | Service owner / on-call | Service owner | Delivery teams, support | Users, steering |
| PIR & benefits (G4) | Delivery lead | Steering committee | PO, finance, risk | All stakeholders |

## 6. Governance & controls

- No production change without an approved change record (emergency path
  still creates one retrospectively within 24 hours).
- Segregation of duties: developer ≠ approver ≠ production deployer where
  scale permits; break-glass access logged and reviewed.
- Project controls:
  - Every publish is a reviewed commit on `main`; no direct unreviewed edits to `index.html` in a big-org adaptation (PR + checks)
  - Privacy gate: automated scan for phone-number/address patterns before merge
  - Site and PDF released together; parity verified before the release is called done
  - Analytics changes reviewed for consent/privacy; no tracking beyond stated purpose
- Audit evidence pack per release: change record, approvals, test evidence,
  deployment log, verification, hypercare/PIR — retained per policy.
- Freeze compliance and segregation from conflicting changes (release calendar).
- Third-party/vendor releases into the estate follow this same playbook.

## 7. Quality gates / definition of done (release)

- [ ] G3 go decision recorded with evidence pack
- [ ] Deployment verified (smoke + metrics) at each progressive step
- [ ] Rollback path proven available until hypercare exit
- [ ] Hypercare exit criteria met (incident rate, KPIs, support volume normal)
- [ ] PIR completed, actions owned; benefits baseline updated (G4)
- [ ] Traceability closed: stories ↔ change ↔ release ↔ outcomes

## 8. Risks & mitigations

| Risk | Impact | Mitigation |
|---|---|---|
| Private data published (mobile, address, internal ANZ detail) | High | Privacy checklist gate, pre-publish diff review, no secrets/private fields in repo |
| Inaccurate or overstated claims damaging credibility | High | Claims-evidence inventory, peer review, keep titles consistent with LinkedIn |
| Site/PDF drift (two versions of the truth) | Medium | Single-source content, `tools/build_resume.py` sync step in release checklist |
| Accessibility or mobile rendering failure | Medium | WCAG checks, device matrix testing, performance budget |
| Broken publish taking the site offline | Low | GitHub Pages preview, revert-by-commit rollback, link checking in CI |
| Rollback fails / data incompatibility | High | Expand-and-contract, rehearsal, backup + restore test |
| Release-day decision chaos | Medium | Single commander, pre-agreed abort triggers, decision log |
| User/support surprise | Medium | Comms plan, training, knowledge articles before go-live |
| Change collision with other releases | Medium | Central release calendar, CAB sequencing |

## 9. Metrics / KPIs

- Change-failure rate, deployment frequency, lead time, MTTR (DORA)
- Release predictability: planned vs actual window/scope
- Hypercare incidents and support contacts per release
- Benefits realised vs business case (G4)
- Visits, PDF downloads and contact click-through (GA4)
- Lighthouse performance/accessibility scores (target 90+)
- Content freshness: days since last verified update
- Broken links / publish failures (target zero)
- Recruiter feedback quality (qualitative)

## 10. Templates & checklists

**Change record:** title · type (standard/normal/emergency) · impact ·
risk · test evidence · implementation steps · verification · rollback ·
comms · approvals.

**Release-day run sheet:** T-minus timeline · owner per step · checkpoint
metrics · abort triggers · comms templates (start / success / rollback).

**PIR template:** planned vs actual · metrics · incidents · what worked ·
what didn't · actions (owner/date) · playbook updates proposed.

Back to: [Playbook index](README.md) · [Design](01-design.md) ·
[Requirements](02-requirements-elicitation.md) · [Agile/DevOps](03-agile-dev-test-devops.md)


## 11. Worked example — po-abhi.github.io — Professional Resume Site

Scenario: e.g. adding a Selected Projects section, updating role/title, or refreshing the design system. Walked through this playbook, that means
a progressive release with pre-agreed abort triggers: canary metrics compared to baseline at each step, comms at each checkpoint, and a rehearsed rollback that was tested before it was needed. Concretely for the resume site:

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
- Project artefacts: Content inventory (every claim on the page and its evidence source); Design tokens / style guide (neumorphism palette, type scale, spacing); Privacy checklist (fields that must never appear publicly); PDF sync record (site ↔ downloadable resume parity check)
- Technology context: Plain HTML/CSS, GitHub Pages, GA4, Python PDF builder (`tools/build_resume.py`)
- Release context: continuous publish on merge to `main` via GitHub Pages, with the PDF rebuilt and verified in the same release
- Enterprise standards to align with (adapt names to your organisation):
  architecture principles, secure SDLC, change management policy, records
  retention, privacy and data classification standards.
