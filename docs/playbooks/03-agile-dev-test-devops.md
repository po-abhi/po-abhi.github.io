# Playbook 03 — Agile Delivery, Development, Testing & DevOps

**Project:** po-abhi.github.io — Professional Resume Site · **Domain:** public professional profile / personal-brand digital product

## 1. Purpose

Build, test and prepare the resume site for release in small, safe,
evidence-producing increments — at big-organisation scale, where many teams,
shared platforms, segregation of duties and audit obligations apply. This
playbook covers team topology, sprint/PI cadence, branching and code
review, CI/CD, test strategy, environments, observability, and the controls
embedded in the pipeline so quality and compliance are *automated*, not
inspected in afterwards.

Context: a plain HTML/CSS personal resume site (no build step) published via GitHub Pages from the `main` branch root, presenting Abhinav Kumar as Senior Product Owner, ANZ Bank, Melbourne, with neumorphism styling, accordions, skill bars and a downloadable synced 2-page PDF — treated in this playbook series as a small public-facing digital product delivered with big-organisation discipline. Stack: Plain HTML/CSS, GitHub Pages, GA4, Python PDF builder (`tools/build_resume.py`).

## 2. Inputs

- G1 requirements baseline + prioritised backlog (Playbook 02)
- G2 approved design, ADRs, interface/data contracts (Playbook 01)
- Platform standards: branching, CI/CD, environments, observability
- Definition of ready/done, test strategy, release calendar (Playbook 04)

## 3. Outputs / artefacts

| Artefact | Evidence |
|---|---|
| Working software increment per sprint, demoed to stakeholders | Sprint review record |
| Code in git with reviewed PRs, linked to stories | PR history, branch protection logs |
| Automated test suite + reports (unit/integration/e2e/perf/security) | CI artefacts, coverage + quality gates |
| Deployable artefact (versioned, signed, SBOM) | Artefact registry |
| Environments: dev → test → pre-prod (prod-like) with test data | Environment inventory |
| Dashboards/alerts/runbooks for the increment | Observability config in git |
| Updated traceability (story → code → test) | Traceability matrix |

## 4. Step-by-step process

### Step 1 — Team topology at scale
- Stream-aligned teams own end-to-end slices of the resume site (not layers).
- Platform team provides paved-road CI/CD, environments, observability.
- Enabling team (architecture, security, QA coaching) embeds temporarily.
- Complicated-subsystem team only where deep specialisation demands it.
- Team size 5–9, stable membership, single Product Owner per backlog;
  dependencies managed via PI planning and a visible dependency board.

### Step 2 — Cadence
| Ceremony | Cadence | Purpose / output |
|---|---|---|
| PI planning (scaled) | Quarterly (8–12 weeks) | Objectives, dependencies, risks (ROAM) |
| Sprint planning | Fortnightly | Sprint goal + committed stories (ready only) |
| Daily stand-up | Daily, 15 min | Flow, blockers — not status theatre |
| Backlog refinement | Weekly | Stories to definition of ready |
| Sprint review / demo | Fortnightly | Stakeholder feedback on working software |
| Retrospective | Fortnightly | One improvement experiment, owned |
| System demo / inspect & adapt | Per PI | Integrated increment, metrics, adapt plan |

Work-in-progress limits per team; pull, don't push. Unplanned work
(incidents, urgent compliance) capped (e.g. 20% capacity) and made visible.

### Step 3 — Development practices
1. Trunk-based development with short-lived branches (≤2 days); feature
   flags for incomplete work; no long-lived release branches.
2. Pull requests: small, linked to story, description with test evidence;
   **minimum one peer approval** (two for security/data-critical paths);
   author cannot approve/merge own PR (segregation of duties).
3. Coding standards + linters/formatters enforced in CI; architecture
   fitness functions for design rules from Playbook 01.
4. Secure coding: OWASP-aligned, secrets via vault, dependency pinning +
   automated updates with review; no secrets/PII in code, logs or tests.
5. Documentation as code: README, ADRs, runbooks updated in the same PR.

### Step 4 — CI/CD pipeline (controls embedded)
```
commit → build → unit tests → SAST/secret/dependency scan → artefact (signed, SBOM)
       → deploy test env → integration/contract tests → e2e smoke
       → deploy pre-prod → performance/security/UAT → release candidate (Playbook 04)
```
- Quality gates fail the build: coverage floor on changed code, zero
  critical vulnerabilities, contract tests green, accessibility checks.
- Artefacts immutable and promoted environment-to-environment (never rebuilt).
- Pipeline definitions in git, peer-reviewed; pipeline admin ≠ developer.
- Full audit trail: who committed, who approved, what tests ran, what shipped.

### Step 5 — Test strategy
| Layer | Focus for this project | Owner |
|---|---|---|
| Unit | Business logic, calculations, transformations (e.g. adding a Selected Projects section, updating role/title, or refreshing the design system) | Developers |
| Integration / contract | Interfaces, data contracts, external systems (mock/sandbox) | Team + platform |
| End-to-end | Critical user journeys only — thin, stable | QA + developers |
| Performance | NFR targets from Playbook 01 at peak + headroom | Performance engineer |
| Security | SAST, DAST, dependency, pen test for major releases | Security + team |
| Accessibility | WCAG 2.2 AA automated + manual | UX + QA |
| UAT / business acceptance | Stakeholder scenarios vs acceptance criteria | Business owner / PO |
| Exploratory | Charters around risk areas, new custom rules | QA |

Test data: synthetic/masked only — never production personal data in lower
environments. Defects triaged daily in sprint; Sev-1/2 block release (G3).

### Step 6 — Environments & data
Dev (ephemeral) → Test (shared, automated) → Pre-prod (prod-like config,
masked data) → Prod (Playbook 04). Environment config in git (IaC);
drift detection; access least-privilege and logged; data refresh/retention
rules per classification.

### Step 7 — Observability & operability
Logs (structured, no sensitive payloads), metrics, traces; SLOs and error
budgets; alerts tied to user impact with runbook links; dashboards reviewed
at sprint review; on-call roster and escalation defined before release.

## 5. Roles / RACI

| Activity | Responsible | Accountable | Consulted | Informed |
|---|---|---|---|---|
| Sprint delivery | Delivery teams | Delivery lead / RTE | PO, architecture, platform | Steering committee |
| Code review & merge | Peer reviewers | Tech lead | Security (critical paths) | Team |
| Test strategy & quality gates | QA lead + developers | Delivery lead | Business owner (UAT), security | Product council |
| CI/CD platform | Platform/DevOps team | Platform owner | Security, audit | Delivery teams |
| UAT sign-off | Business users | Business owner | PO, BA | CAB (G3 evidence) |
| Production readiness | Service owner | Product Owner | Operations, support | CAB |

## 6. Governance & controls

- Branch protection: required reviews, required status checks, no force-push,
  signed commits where policy requires.
- Segregation of duties: author ≠ approver ≠ production releaser;
  pipeline changes reviewed independently.
- Project controls:
  - Every publish is a reviewed commit on `main`; no direct unreviewed edits to `index.html` in a big-org adaptation (PR + checks)
  - Privacy gate: automated scan for phone-number/address patterns before merge
  - Site and PDF released together; parity verified before the release is called done
  - Analytics changes reviewed for consent/privacy; no tracking beyond stated purpose
- Supply-chain: SBOM per artefact, vulnerability SLA by severity,
  approved base images/dependencies only.
- Evidence retention: CI logs, test reports, approvals retained per audit policy.
- Vendor-delivered code held to identical pipeline gates — no side channels.

## 7. Quality gates / definition of done (story & increment)

**Story done:** acceptance criteria met · peer-reviewed · unit/integration
tests green · docs/ADR updated · observability added · traceability updated ·
no new critical vulnerabilities · demoed or demo-ready.

**Increment done (release candidate):** all stories done · e2e/perf/security/
accessibility gates green · UAT signed · runbooks + rollback tested in
pre-prod · support briefed · G3 evidence pack complete for Playbook 04.

## 8. Risks & mitigations

| Risk | Impact | Mitigation |
|---|---|---|
| Private data published (mobile, address, internal ANZ detail) | High | Privacy checklist gate, pre-publish diff review, no secrets/private fields in repo |
| Inaccurate or overstated claims damaging credibility | High | Claims-evidence inventory, peer review, keep titles consistent with LinkedIn |
| Site/PDF drift (two versions of the truth) | Medium | Single-source content, `tools/build_resume.py` sync step in release checklist |
| Accessibility or mobile rendering failure | Medium | WCAG checks, device matrix testing, performance budget |
| Broken publish taking the site offline | Low | GitHub Pages preview, revert-by-commit rollback, link checking in CI |
| Integration late / big-bang merge | High | Trunk-based, contract tests, system demo per PI |
| Flaky tests eroding trust in CI | Medium | Flaky-test quarantine SLA; fix or delete within a sprint |
| Environment contention at scale | Medium | Ephemeral envs, IaC, booking only for pre-prod/UAT |
| Velocity gaming / story-point inflation | Low | Flow metrics (lead time, throughput), outcomes over output |

## 9. Metrics / KPIs (DORA + quality)

- Deployment frequency, lead time for change, change-failure rate, MTTR
- Escaped defects per release; test gate pass/flaky rates; coverage on changed code
- Sprint predictability and PI objective achievement (trend, with context)
- Visits, PDF downloads and contact click-through (GA4)
- Lighthouse performance/accessibility scores (target 90+)
- Content freshness: days since last verified update
- Broken links / publish failures (target zero)
- Recruiter feedback quality (qualitative)

## 10. Templates & checklists

**PR template:** story link · change summary · test evidence · risk/rollback
notes · docs updated ☐ · security/privacy impact ☐.

**Sprint review checklist:** working software demoed · stakeholder feedback
logged · metrics reviewed · risks/dependencies updated · next sprint goal preview.

**Test charter:** mission · risk areas · data needs · time-box · findings log.

Next: [Release to production](04-release-to-production.md) ·
[Design](01-design.md) · [Requirements](02-requirements-elicitation.md)


## 11. Worked example — po-abhi.github.io — Professional Resume Site

Scenario: e.g. adding a Selected Projects section, updating role/title, or refreshing the design system. Walked through this playbook, that means
one story flowing through refinement, trunk-based development, peer review, CI quality gates, contract/e2e tests and pre-prod verification, with every control producing evidence automatically. Concretely for the resume site:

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
