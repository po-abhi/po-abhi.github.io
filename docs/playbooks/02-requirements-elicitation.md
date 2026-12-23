# Playbook 02 — Elicitation of Custom Requirements

**Project:** po-abhi.github.io — Professional Resume Site · **Domain:** public professional profile / personal-brand digital product

## 1. Purpose

Discover what stakeholders actually need from the resume site — custom
requirements, not generic assumptions — and convert them into a prioritised,
traceable, signed-off backlog that design (Playbook 01) and delivery
(Playbook 03) can execute against. In a large organisation the failure mode
is rarely "we built it wrong"; it is "we built the wrong thing, for the
wrong stakeholder, with the real constraint discovered at UAT". Elicitation
is the control that prevents that.

Context: a plain HTML/CSS personal resume site (no build step) published via GitHub Pages from the `main` branch root, presenting Abhinav Kumar as Senior Product Owner, ANZ Bank, Melbourne, with neumorphism styling, accordions, skill bars and a downloadable synced 2-page PDF — treated in this playbook series as a small public-facing digital product delivered with big-organisation discipline. Users: hiring managers, recruiters and professional contacts evaluating a senior product/analytics leader; the site owner as content author.

## 2. Inputs

- Sponsor mandate, problem statement, funding envelope (G0)
- Current-state process maps, pain-point data, support/incident history
- Regulatory and policy obligations; enterprise standards
- Existing artefacts: Content inventory (every claim on the page and its evidence source); Design tokens / style guide (neumorphism palette, type scale, spacing); Privacy checklist (fields that must never appear publicly); PDF sync record (site ↔ downloadable resume parity check)
- Analytics/telemetry on current usage; customer research; complaints data

## 3. Outputs / artefacts

| Artefact | Owner | Notes |
|---|---|---|
| Stakeholder map + engagement plan | Business analyst / PO | Power/interest, decision rights, cadence |
| Elicitation record (workshop outputs, interview notes, observations) | BA | Raw evidence retained, not just conclusions |
| Requirements catalogue (functional, NFR, data, reporting, compliance) | BA + PO | Each with ID, source, rationale, priority |
| User stories + acceptance criteria (Given/When/Then) | PO + team | INVEST; testable; examples included |
| Traceability matrix (requirement → design → code → test → release) | BA | Living artefact through delivery |
| Prioritised backlog (MoSCoW + WSJF) with release slicing | PO | Approved at G1 |
| Sign-off record + change-control log | Business owner | Baseline frozen at G1 |

## 4. Step-by-step process

### Step 1 — Stakeholder mapping
1. Identify stakeholders by outcome, not org chart: who benefits, who pays,
   who operates, who regulates, who can stop it. For this project:
   - **Site owner / product owner** — Owns content accuracy, positioning and every publish decision
   - **Content reviewer (trusted peer/mentor)** — Challenges claims, tone and readability before major updates
   - **Design / front-end** — Owns neumorphism design system, responsiveness and accessibility
   - **Privacy reviewer** — Ensures no private data (mobile number, home address) is ever published
   - **Analytics owner** — Owns GA4 measurement, consent and reporting on visits/downloads
   - **Platform (GitHub Pages)** — Owns hosting, TLS, custom domain/DNS if added, and availability
2. Map power/interest; assign engagement: co-design (high/high), consult,
   inform, monitor. Name a single business owner accountable for sign-off.
3. Agree decision rights up front: who can say yes, who can say no, who
   arbitrates conflict (steering committee).

### Step 2 — Elicitation techniques (use at least three)
| Technique | Best for | How it runs at scale |
|---|---|---|
| Facilitated workshops | Alignment, prioritisation, conflict surfacing | Pre-reads, decision log live, parking lot with owners |
| Structured interviews | Depth, constraints, political reality | Guide + notes within 24h; triangulate claims |
| Shadowing / observation | Real work vs documented process | Half-day embeds; capture workarounds = hidden requirements |
| Process mining | Evidence-based current state | Event-log analysis; quantify delays/rework |
| Prototypes / storyboards | Custom UX and workflow needs | Low-fi first; test with real users, record findings |
| Data analysis | Volume, seasonality, exception rates | Size the problem before solutioning |
| Document/regulatory review | Non-negotiable constraints | Obligations register with source citations |

Custom-requirement prompts: "What do you do when the standard path fails?",
"Show me your spreadsheet/workaround", "What would make you refuse to use
this?", "Which report/number do you not trust today, and why?" Worked
examples for this project: e.g. adding a Selected Projects section, updating role/title, or refreshing the design system — elicit the custom
rules behind each (exceptions, thresholds, approvals), not just the headline.

### Step 3 — Analysis & specification
1. Classify: functional, NFR, data, integration, reporting, compliance,
   migration, training/change.
2. Write user stories: *As a [role], I want [capability], so that [outcome]*,
   with acceptance criteria in Given/When/Then and concrete examples
   (including boundary and failure cases).
3. Capture business rules in decision tables where logic branches
   (eligibility, pricing, thresholds, approvals) — testable, unambiguous.
4. Record assumptions, dependencies and open questions with owners/dates;
   an assumption without an owner is a risk (log it as one).

### Step 4 — Prioritisation
- **MoSCoW** for scope conversations: Must / Should / Could / Won't (this release).
- **WSJF** (cost of delay ÷ job size) for sequencing within Must/Should.
- Slice by outcome (thinnest end-to-end value), not by technical layer.
- Explicitly list Won't-haves to protect the release from scope creep.

### Step 5 — Validation
1. Playback sessions: stakeholders confirm stories reflect reality.
2. Prototype/UAT-script walkthrough with end users (not just managers).
3. Feasibility check with architecture (Playbook 01) and delivery (Playbook 03):
   sizing, dependencies, NFR achievability.
4. Compliance/privacy review of requirements that touch regulated activity.

### Step 6 — Baseline & sign-off (G1)
Business owner + Product Owner sign the baseline: scope, priorities,
traceability matrix v1, assumptions. From here, change control applies.

## 5. Roles / RACI

| Activity | Responsible | Accountable | Consulted | Informed |
|---|---|---|---|---|
| Stakeholder mapping & engagement | Business analyst | Product Owner | Business owner, delivery lead | Steering committee |
| Workshops/interviews/shadowing | BA + UX researcher | Product Owner | SMEs, end users, operations | Product council |
| Stories & acceptance criteria | Product Owner + BA | Product Owner | Engineers, QA, compliance | Delivery teams |
| Prioritisation (MoSCoW/WSJF) | Product Owner | Business owner | Architecture, delivery, risk | Steering committee |
| Baseline sign-off (G1) | Business owner | Executive sponsor | PO, architect, risk | All stakeholders |
| Scope change control | Product Owner | Steering committee (material) | BA, delivery lead, finance | Delivery teams |

## 6. Governance & controls

- **Change control:** post-G1 scope changes via change request — impact on
  cost/time/risk/benefits assessed, PO approves minor, steering approves
  material; baseline and traceability updated in the same change.
- **Traceability:** every requirement has ID, source stakeholder, rationale,
  priority, and links forward to design/test/release; orphan requirements
  and orphan tests are defects.
- **Segregation of duties:** requester ≠ approver for scope/funding changes.
- Project controls:
  - Every publish is a reviewed commit on `main`; no direct unreviewed edits to `index.html` in a big-org adaptation (PR + checks)
  - Privacy gate: automated scan for phone-number/address patterns before merge
  - Site and PDF released together; parity verified before the release is called done
  - Analytics changes reviewed for consent/privacy; no tracking beyond stated purpose
- Evidence retention: elicitation records retained per records policy —
  audit can reconstruct *why* a requirement exists.
- Privacy: interview/shadowing data handled per privacy obligations;
  consent for recording; no personal data in the backlog.

## 7. Quality gates / definition of done (requirements)

- [ ] Stakeholder map complete; business owner named; decision rights agreed
- [ ] ≥3 elicitation techniques used; raw evidence filed
- [ ] Stories INVEST, acceptance criteria testable with examples + failure cases
- [ ] Business rules in decision tables where branching logic exists
- [ ] NFRs stated measurably (handed to Playbook 01)
- [ ] Prioritisation done (MoSCoW + WSJF); Won't-haves explicit
- [ ] Traceability matrix v1 complete; assumptions owned
- [ ] G1 sign-off recorded; change control active

**Definition of ready (story):** clear outcome, acceptance criteria,
dependencies identified, sized, compliance flags raised, test data approach known.

## 8. Risks & mitigations

| Risk | Impact | Mitigation |
|---|---|---|
| Private data published (mobile, address, internal ANZ detail) | High | Privacy checklist gate, pre-publish diff review, no secrets/private fields in repo |
| Inaccurate or overstated claims damaging credibility | High | Claims-evidence inventory, peer review, keep titles consistent with LinkedIn |
| Site/PDF drift (two versions of the truth) | Medium | Single-source content, `tools/build_resume.py` sync step in release checklist |
| Accessibility or mobile rendering failure | Medium | WCAG checks, device matrix testing, performance budget |
| Broken publish taking the site offline | Low | GitHub Pages preview, revert-by-commit rollback, link checking in CI |
| Loudest stakeholder captures scope | High | Power/interest map, WSJF evidence, steering arbitration |
| Requirements = solution in disguise | Medium | Elicit outcomes/constraints; leave solution to Playbook 01 |
| Hidden custom rules surface at UAT | High | Shadowing + workaround mining + exception-focused prompts |
| Analysis paralysis | Medium | Time-box discovery; slice thin; iterate with feedback |

## 9. Metrics / KPIs

- Requirement volatility post-G1 (% changed per release; trend, not zero-chasing)
- UAT defect rate attributable to requirements gaps (target declining)
- % stories meeting definition of ready at sprint planning
- Stakeholder coverage: % mapped stakeholders engaged before G1
- Visits, PDF downloads and contact click-through (GA4)
- Lighthouse performance/accessibility scores (target 90+)
- Content freshness: days since last verified update
- Broken links / publish failures (target zero)
- Recruiter feedback quality (qualitative)

## 10. Templates & checklists

**Story template:** Title · As a/I want/So that · Acceptance criteria
(Given/When/Then × happy/boundary/failure) · Business rules · Data needs ·
NFR flags · Dependencies · Out of scope.

**Change request:** ID · requester · description · rationale · impact
(cost/time/risk/benefit) · recommendation · decision + approver · baseline updated ☐.

**Workshop checklist:** objective + decisions needed · right people (deciders,
not just delegates) · pre-read sent · facilitator + scribe · decision log ·
actions owned/dated · playback within 48h.

Next: [Design](01-design.md) · [Agile/DevOps](03-agile-dev-test-devops.md) ·
[Release](04-release-to-production.md)


## 11. Worked example — po-abhi.github.io — Professional Resume Site

Scenario: e.g. adding a Selected Projects section, updating role/title, or refreshing the design system. Walked through this playbook, that means
a custom requirement traced from the stakeholder who raised it, through workshop evidence and acceptance criteria, to the story that implements it — including the exception cases the stakeholder only mentioned when shadowed. Concretely for the resume site:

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
