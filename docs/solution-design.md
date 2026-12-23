# Solution Design — po-abhi.github.io Professional Resume Site

**Project:** po-abhi.github.io — Professional Resume Site
**Domain:** Public professional profile / personal-brand digital product
**Status:** Current-state design as built, with a clearly separated scaled
target state for a big-organisation deployment
**Related artefacts:** [Delivery playbooks](playbooks/README.md) ·
[Playbook 01 — Design](playbooks/01-design.md)

> **Read this first — honesty about scale.** The current state is deliberately
> simple: a static website with no application server, no database, no user
> accounts and no form handling. That simplicity is the design. The
> target-state, network and security-perimeter sections describe how the same
> product would be deployed, segmented and controlled at big-organisation
> scale. Target-state controls are **not** claimed to exist today; each
> section labels what is current and what is target.

*Diagram styling:* all diagrams use a neumorphism-inspired Material palette
(soft grey-blue surfaces, muted Material colours, rounded nodes, layered
tints; legend in §6.1). GitHub-rendered Mermaid does not support true dual
drop shadows, so the soft palette and tinted layers approximate the effect.

## 1. Overview

### 1.1 Purpose

The site presents Abhinav Kumar as Senior Product Owner, ANZ Bank, Melbourne,
to hiring managers, recruiters and professional contacts. It provides:

- A single-page resume in plain HTML/CSS with a small amount of JavaScript
  (`index.html`, `assets/style.css`, `assets/app.js`), styled with a
  neumorphism design (soft raised/inset panels, light and dark colour
  schemes), expandable sections, animated skill bars and print behaviour.
- A downloadable, synced two-page PDF resume
  (`assets/Abhinav_Kumar_Resume.pdf`), generated locally by
  `tools/build_resume.py` (Python, ReportLab and Pillow).
- Basic audience measurement through Google Analytics 4 (GA4), loaded via
  Google Tag Manager's `gtag.js` script in the page head.
- Outbound contact routes only: a `mailto:` email link and a link to the
  owner's GitHub profile. There is no contact form and no data is submitted
  to the site.

The repository is also the delivery record: content, styling, the PDF
builder and the delivery playbooks under `docs/playbooks/` are versioned
together, and GitHub Pages publishes the `main` branch root.

### 1.2 Design principles

| # | Principle | What it means here |
|---|---|---|
| P1 | Simplest thing that works | Static files over frameworks, servers or databases. No build step for the site itself. |
| P2 | Public by default, private by exclusion | Everything in the repository is assumed world-readable. Private fields (for example a mobile number or home address) are never committed — see §6.7. |
| P3 | One source of truth, two renderings | The web page and the PDF resume must agree. They are released together and parity is checked before a release is called done. |
| P4 | Claims must be evidenced | Every claim on the page has an evidence source in the content inventory (Playbook 01). Accuracy outranks embellishment. |
| P5 | Secure by subtraction | The strongest control is the attack surface that does not exist: no backend, no authentication, no stored visitor data. |
| P6 | Accessible and printable | Semantic HTML, keyboard-operable expand/collapse controls, WCAG 2.2 AA as the target, and a clean print rendering. |
| P7 | Reversible change | Every publish is a git commit; rollback is a revert. No irreversible deployment step. |
| P8 | Measure lightly | GA4 for visits and downloads only; no tracking beyond the stated purpose, no advertising identifiers added by this site. |
| P9 | Scale by trigger, not by speculation | CDN, WAF, custom domain and formal environments are adopted when a named trigger fires (§3.3), not in advance. |
| P10 | Evidence over assertion | Design decisions, reviews and releases leave artefacts in git, consistent with the playbooks' stage gates. |

### 1.3 Scope and non-goals

**In scope:** the static site, its PDF rendering, GA4 measurement, GitHub
Pages hosting, and the repository-based delivery process.

**Explicit non-goals:** user accounts or sign-in; a contact form or any
server-side processing; a content management system; e-commerce or payments;
hosting third-party or employer-confidential material; collecting visitor
personal information beyond GA4 analytics.

## 2. Current-state solution architecture

### 2.1 Diagram

```mermaid
%%{init: {'theme':'base','themeVariables':{'background':'#e0e5ec','primaryColor':'#e4e0fb','primaryTextColor':'#2f3b52','primaryBorderColor':'#7c6ff0','lineColor':'#8a97ad','secondaryColor':'#dfe6ee','tertiaryColor':'#eef2f7','fontFamily':'Segoe UI, Roboto, sans-serif'}}}%%
flowchart LR
    visitor["Visitor browser<br/>(recruiter / hiring manager)"]
    owner["Site owner<br/>(author and publisher)"]

    subgraph repo["GitHub repository: po-abhi/po-abhi.github.io (public)"]
        main["main branch root<br/>index.html · assets/style.css · assets/app.js"]
        pdf["assets/Abhinav_Kumar_Resume.pdf<br/>(generated, committed)"]
        tools["tools/build_resume.py<br/>(local PDF builder)"]
        docs["docs/ — playbooks and this design"]
    end

    pages["GitHub Pages<br/>(static hosting, HTTPS)"]
    ga["Google Analytics 4<br/>(gtag.js measurement)"]
    mail["Visitor mail client<br/>(mailto link)"]
    ghprofile["GitHub profile<br/>github.com/po-abhi"]

    owner -->|"edit content / styling"| main
    owner -->|"run locally"| tools
    tools -->|"generate"| pdf
    owner -->|"commit and push to main"| repo
    main -->|"publish on push"| pages
    pdf -->|"served as download"| pages
    visitor -->|"HTTPS GET page, CSS, JS, PDF"| pages
    visitor -->|"page-view events"| ga
    visitor -->|"click to email"| mail
    visitor -->|"click outbound link"| ghprofile
    classDef actor fill:#dbe7fb,stroke:#5b8def,stroke-width:2px,color:#2f3b52
    classDef service fill:#e4e0fb,stroke:#7c6ff0,stroke-width:2px,color:#2f3b52
    classDef data fill:#d3f0eb,stroke:#2bb3a3,stroke-width:2px,color:#2f3b52
    classDef external fill:#fdeeda,stroke:#f2994a,stroke-width:2px,color:#2f3b52
    classDef security fill:#fde3e3,stroke:#eb5757,stroke-width:2px,color:#2f3b52
    classDef zone fill:#dfe6ee,stroke:#8a97ad,stroke-width:2px,color:#2f3b52
    class visitor,owner actor
    class pages,tools service
    class main,pdf,docs data
    class ga,mail,ghprofile external
    style repo fill:#eef2f7,stroke:#8a97ad,stroke-width:2px
```

### 2.2 Component responsibilities

| Component | Responsibility | Notes |
|---|---|---|
| `index.html` | All page content and structure; GA4 tag; download and contact links | Hand-authored; no templating or build step |
| `assets/style.css` | Neumorphism design system: colour tokens, light/dark schemes, panels, skill bars, print styles | ANZ-blue-led palette with a vibrant accent, per the stylesheet tokens |
| `assets/app.js` | Expand/collapse-all toggle, print expansion, skill-bar animation | Progressive enhancement; content remains readable without it |
| `assets/Abhinav_Kumar_Resume.pdf` | Two-page downloadable resume, content-synced to the site | Generated artefact, committed to the repo |
| `tools/build_resume.py` | Regenerates the PDF in the original resume format with site-synced content | Run locally by the owner; not part of the web request path |
| GitHub repository | Source control, review record, publishing source | Public; treat every file as published |
| GitHub Pages | Static hosting and TLS termination for the `github.io` address | Publishes the `main` branch root |
| GA4 | Visit, engagement and download measurement | Third-party script; see §6.7 and §8 |

### 2.3 Request flow (read path)

1. The visitor's browser resolves the `github.io` hostname via DNS and opens
   an HTTPS connection to GitHub Pages.
2. Pages returns `index.html`; the browser then fetches `assets/style.css`
   and `assets/app.js` from the same origin.
3. The GA4 `gtag.js` script loads asynchronously from Google Tag Manager and
   sends page-view measurement events to Google Analytics.
4. If the visitor chooses the PDF icon, the browser downloads
   `assets/Abhinav_Kumar_Resume.pdf` from the same origin. Email and GitHub
   links hand off to the visitor's mail client and to github.com
   respectively; the site itself receives nothing.

There is no write path for visitors. The only write path is the owner's
commit to `main`.

## 3. Target-state architecture at scale

### 3.1 When this applies

This section is the big-organisation adaptation referenced throughout the
playbooks: multiple teams, formal governance, segregation of duties and audit
evidence. It is a design for if the product grows (custom domain, higher
traffic, additional sections or contributors), not a description of today.

### 3.2 Diagram

```mermaid
%%{init: {'theme':'base','themeVariables':{'background':'#e0e5ec','primaryColor':'#e4e0fb','primaryTextColor':'#2f3b52','primaryBorderColor':'#7c6ff0','lineColor':'#8a97ad','secondaryColor':'#dfe6ee','tertiaryColor':'#eef2f7','fontFamily':'Segoe UI, Roboto, sans-serif'}}}%%
flowchart TB
    visitor["Visitor browser"]
    dns["Managed DNS<br/>(custom domain, DNSSEC)"]
    waf["CDN edge with WAF<br/>(TLS, caching, rate limiting, bot controls)"]
    origin["Static origin<br/>(object storage or GitHub Pages<br/>behind the CDN)"]
    analytics["GA4 with consent mode<br/>(measurement only)"]

    subgraph delivery["Delivery platform"]
        pr["Pull request<br/>(peer review, branch protection)"]
        ci["CI pipeline<br/>(lint, link check, accessibility,<br/>privacy scan, PDF parity check)"]
        artefact["Versioned release artefact<br/>(site bundle + PDF, signed)"]
        deploy["Progressive deploy<br/>(preview, then production)"]
    end

    subgraph governance["Governance and observability"]
        logs["Centralised logging and SIEM"]
        monitor["Uptime, performance and<br/>certificate monitoring"]
        audit["Audit trail<br/>(requirement to release traceability)"]
    end

    visitor -->|"DNS lookup"| dns
    dns --> waf
    visitor -->|"HTTPS"| waf
    waf -->|"cache miss: fetch"| origin
    visitor -->|"consented events"| analytics
    pr --> ci --> artefact --> deploy --> origin
    deploy -->|"invalidate cache"| waf
    waf --> logs
    ci --> audit
    monitor -->|"alerts"| logs
    classDef actor fill:#dbe7fb,stroke:#5b8def,stroke-width:2px,color:#2f3b52
    classDef service fill:#e4e0fb,stroke:#7c6ff0,stroke-width:2px,color:#2f3b52
    classDef data fill:#d3f0eb,stroke:#2bb3a3,stroke-width:2px,color:#2f3b52
    classDef external fill:#fdeeda,stroke:#f2994a,stroke-width:2px,color:#2f3b52
    classDef security fill:#fde3e3,stroke:#eb5757,stroke-width:2px,color:#2f3b52
    classDef zone fill:#dfe6ee,stroke:#8a97ad,stroke-width:2px,color:#2f3b52
    class visitor actor
    class dns,waf security
    class origin,deploy service
    class pr,ci,artefact data
    class analytics,logs,monitor,audit external
    style delivery fill:#eef2f7,stroke:#8a97ad,stroke-width:2px
    style governance fill:#fdf3e3,stroke:#eb5757,stroke-width:2px,stroke-dasharray:6 4
```

### 3.3 Scale triggers

| Trigger | Target-state change adopted |
|---|---|
| Custom domain adopted | Managed DNS, DNSSEC, certificate lifecycle ownership |
| Traffic or latency complaints, or a campaign spike | CDN caching in front of the origin |
| Abuse, scraping or a security requirement | WAF rules, rate limiting, bot management |
| More than one regular contributor | Branch protection, mandatory peer review, CODEOWNERS |
| Content volume outgrows one page | Static site generator evaluated via ADR — not before |
| Any form, account or personal-data feature proposed | Full security/privacy design, PIA, and a backend design; this document must be revised first |

## 4. Network design

### 4.1 Current state

There is no owner-operated network. The site is served from GitHub Pages'
infrastructure under a `github.io` hostname; DNS, TLS certificates, load
balancing and DDoS protection are provided by GitHub. The owner's only
network exposure is the outbound connection used to push commits and to view
GA4 reports.

### 4.2 Network diagram (current, with target-state edge shown dashed)

```mermaid
%%{init: {'theme':'base','themeVariables':{'background':'#e0e5ec','primaryColor':'#e4e0fb','primaryTextColor':'#2f3b52','primaryBorderColor':'#7c6ff0','lineColor':'#8a97ad','secondaryColor':'#dfe6ee','tertiaryColor':'#eef2f7','fontFamily':'Segoe UI, Roboto, sans-serif'}}}%%
flowchart LR
    subgraph internet["Zone 0 — Public internet (untrusted)"]
        visitor["Visitor browser"]
        attacker["Untrusted third parties"]
    end

    subgraph edge["Zone 1 — Edge (target state)"]
        dns["Managed DNS + DNSSEC"]
        cdn["CDN cache"]
        waf["WAF / rate limiting"]
    end

    subgraph hosting["Zone 2 — Hosting (GitHub-operated today)"]
        pages["GitHub Pages origin<br/>(static files only)"]
        repo["GitHub repository<br/>(publishing source)"]
    end

    subgraph ownerzone["Zone 3 — Owner / delivery (authenticated)"]
        workstation["Owner workstation<br/>(edit, PDF build)"]
        cicd["CI/CD runners<br/>(target state)"]
    end

    subgraph thirdparty["Zone 4 — Third-party services"]
        ga["Google Analytics 4"]
    end

    visitor -->|"HTTPS 443"| pages
    visitor -.->|"target: HTTPS 443 via edge"| cdn
    cdn -.-> waf
    waf -.->|"origin fetch, HTTPS 443"| pages
    visitor -->|"DNS 53 / DoH 443"| dns
    visitor -->|"HTTPS 443 measurement"| ga
    workstation -->|"HTTPS 443 / SSH 22 git push"| repo
    cicd -.->|"deploy artefact"| pages
    repo -->|"publish main"| pages
    attacker -->|"probing / scraping"| pages
    classDef actor fill:#dbe7fb,stroke:#5b8def,stroke-width:2px,color:#2f3b52
    classDef service fill:#e4e0fb,stroke:#7c6ff0,stroke-width:2px,color:#2f3b52
    classDef data fill:#d3f0eb,stroke:#2bb3a3,stroke-width:2px,color:#2f3b52
    classDef external fill:#fdeeda,stroke:#f2994a,stroke-width:2px,color:#2f3b52
    classDef security fill:#fde3e3,stroke:#eb5757,stroke-width:2px,color:#2f3b52
    classDef zone fill:#dfe6ee,stroke:#8a97ad,stroke-width:2px,color:#2f3b52
    class visitor,attacker,workstation actor
    class pages,cdn service
    class repo data
    class ga external
    class dns,waf,cicd security
    style internet fill:#fdf3e3,stroke:#eb5757,stroke-width:2px,stroke-dasharray:6 4
    style edge fill:#f3e8fb,stroke:#eb5757,stroke-width:2px,stroke-dasharray:6 4
    style hosting fill:#eef2f7,stroke:#8a97ad,stroke-width:2px
    style ownerzone fill:#e8f6f3,stroke:#eb5757,stroke-width:2px,stroke-dasharray:6 4
    style thirdparty fill:#fdf3e3,stroke:#eb5757,stroke-width:2px,stroke-dasharray:6 4
```

### 4.3 Zones and segmentation

| Zone | Trust level | Contents | Rules |
|---|---|---|---|
| 0 — Public internet | Untrusted | Visitors, crawlers, attackers | May only read published static files over HTTPS |
| 1 — Edge (target) | Semi-trusted | DNS, CDN, WAF | Terminates TLS, caches public content, filters abusive traffic before origin |
| 2 — Hosting | Trusted (provider-operated) | GitHub Pages origin, repository | Serves only committed files; no inbound path except publishing |
| 3 — Owner / delivery | Authenticated | Workstation, CI runners | Only zone allowed to write; MFA-protected identities |
| 4 — Third-party services | Contracted | GA4 | Receives measurement events only; no site data beyond page views |

Segmentation is achieved by subtraction today: there is no private subnet,
database tier or admin interface to segment, because none exists. In the
target state the origin accepts fetches only from the CDN, and delivery
identities are separate from any runtime identity (there is no runtime
identity — static hosting needs none).

### 4.4 Ingress, egress and ports/protocols

| Flow | Direction | Protocol / port | Current | Target |
|---|---|---|---|---|
| Visitor reads page, CSS, JS, PDF | Ingress to hosting | HTTPS, TCP 443 | GitHub Pages | Via CDN/WAF, origin restricted to CDN |
| DNS resolution | Visitor to resolver | UDP/TCP 53, or DNS over HTTPS 443 | GitHub-managed `github.io` zone | Managed DNS with DNSSEC for a custom domain |
| GA4 measurement events | Browser egress to Google | HTTPS, TCP 443 | `gtag.js` from Google Tag Manager | Same, with consent mode |
| Owner publishes | Owner egress to GitHub | HTTPS 443 or SSH 22 (git) | Direct push to `main` | Pull request + CI deploy |
| HTTP (cleartext) | Ingress | TCP 80 | Redirected to HTTPS by the platform | Redirect only; HSTS at the edge |
| Everything else | — | — | No listening services owned by this product | Default deny; allow-list only the flows above |

Egress from the hosting zone is effectively nil: static files do not call
out. The only third-party call is made by the visitor's browser to Google
for analytics, which is why the privacy assessment in §6.7 focuses there.

## 5. (Reserved)

Section numbering continues at §6 so that security, infrastructure and
governance keep stable references from the playbooks.

## 6. Security perimeter

### 6.1 Trust boundaries

The perimeter is small because the product is small. There are three trust
boundaries that matter today: (1) the public internet to the published static
files — everything published is world-readable by design; (2) the owner's
authenticated publishing path into the repository — the only write boundary;
and (3) the visitor's browser to Google Analytics — the only third-party
data flow. In the target state a fourth boundary appears at the CDN/WAF edge.

> **Diagram styling note.** Diagrams in this document use a
> neumorphism-inspired Material palette (soft grey-blue surfaces, muted
> Material colours, rounded nodes, layered tints), echoing the site's own
> neumorphism design. GitHub-rendered Mermaid does not support true dual
> drop shadows, so the soft palette, rounded corners and tinted layers
> approximate the effect within valid GitHub Mermaid.

**Diagram legend (applies to every diagram in this document):**

| Style | Meaning | Palette |
|---|---|---|
| Blue node | Actor / user | Fill `#dbe7fb`, stroke `#5b8def` |
| Violet node | Service / component we operate or configure | Fill `#e4e0fb`, stroke `#7c6ff0` |
| Teal node | Data store / artefact | Fill `#d3f0eb`, stroke `#2bb3a3` |
| Amber node | External system / third party | Fill `#fdeeda`, stroke `#f2994a` |
| Rose node | Security control | Fill `#fde3e3`, stroke `#eb5757` |
| Tinted subgraph, dashed rose stroke | Trust boundary / security perimeter | Soft tint fill, dashed `#eb5757` |
| Tinted subgraph, solid slate stroke | Network zone / grouping | Soft tint fill, stroke `#8a97ad` |

```mermaid
%%{init: {'theme':'base','themeVariables':{'background':'#e0e5ec','primaryColor':'#e4e0fb','primaryTextColor':'#2f3b52','primaryBorderColor':'#7c6ff0','lineColor':'#8a97ad','secondaryColor':'#dfe6ee','tertiaryColor':'#eef2f7','fontFamily':'Segoe UI, Roboto, sans-serif'}}}%%
flowchart TB
    visitor["Visitor browser<br/>(untrusted)"]:::actor
    attacker["Attacker / scraper<br/>(untrusted)"]:::actor

    subgraph perimeter["SECURITY PERIMETER — published content (world-readable by design)"]
        pages["GitHub Pages<br/>static files over HTTPS"]:::service
        pdf["Resume PDF<br/>(public artefact)"]:::data
        pages --- pdf
    end

    subgraph writeboundary["TRUST BOUNDARY — authenticated publishing (only write path)"]
        owner["Site owner identity<br/>MFA-protected"]:::actor
        repo["GitHub repository<br/>main branch"]:::data
        review["Review + privacy gate<br/>(target: PR checks)"]:::security
        owner --> review --> repo
    end

    subgraph thirdparty["TRUST BOUNDARY — third-party measurement"]
        ga["Google Analytics 4"]:::external
    end

    waf["WAF / CDN edge<br/>(target state)"]:::security

    visitor -->|"HTTPS read"| pages
    attacker -->|"probing, scraping"| pages
    visitor -.->|"target: via edge"| waf
    waf -.->|"filtered traffic"| pages
    visitor -->|"page-view events"| ga
    repo -->|"publish"| pages

    classDef actor fill:#dbe7fb,stroke:#5b8def,stroke-width:2px,color:#2f3b52
    classDef service fill:#e4e0fb,stroke:#7c6ff0,stroke-width:2px,color:#2f3b52
    classDef data fill:#d3f0eb,stroke:#2bb3a3,stroke-width:2px,color:#2f3b52
    classDef external fill:#fdeeda,stroke:#f2994a,stroke-width:2px,color:#2f3b52
    classDef security fill:#fde3e3,stroke:#eb5757,stroke-width:2px,color:#2f3b52
    style perimeter fill:#f3e8fb,stroke:#eb5757,stroke-width:2px,stroke-dasharray:6 4
    style writeboundary fill:#e8f6f3,stroke:#eb5757,stroke-width:2px,stroke-dasharray:6 4
    style thirdparty fill:#fdf3e3,stroke:#eb5757,stroke-width:2px,stroke-dasharray:6 4
```

### 6.2 Identity and access

| Identity | Access | Controls |
|---|---|---|
| Visitor (anonymous) | Read published files only | No account, no session, no personalisation |
| Site owner (GitHub account `po-abhi`) | Write to repository, publish, administer GA4 | Strong password, multi-factor authentication (MFA), least privilege: no other collaborators by default |
| Target: contributors | Propose changes via pull request | Single sign-on (SSO) with MFA in a big-organisation deployment, role-based access control (RBAC): author, reviewer, approver as separate roles, segregation of duties (author ≠ approver) |
| Target: CI/CD workload identity | Deploy artefact only | Short-lived, scoped credentials (OIDC federation preferred over stored keys), no standing production access for humans |

Least privilege is structural today: there is exactly one privileged identity
and it is used only for publishing. Any future collaborator gets the minimum
repository role, time-boxed where the platform allows, and access is reviewed
when roles change.

### 6.3 Secrets management

- **Current:** the product has no runtime secrets. The GA4 measurement ID in
  `index.html` is a public identifier, not a secret. No API keys, tokens or
  credentials are committed to the repository — ever (principle P2).
- **Target:** secrets live in a managed vault, are injected at deploy time
  via workload identity, are rotated on exposure or personnel change, and
  secret scanning runs in CI and on the repository host. A leaked secret is
  treated as compromised and revoked first, investigated second.

### 6.4 Encryption

| Data | In transit | At rest |
|---|---|---|
| Page, CSS, JS, PDF | HTTPS (TLS) terminated by GitHub Pages; HTTP redirected | Provider-managed storage encryption; content is public regardless |
| Repository | HTTPS or SSH for git operations | Provider-managed; repository is public |
| GA4 events | HTTPS from browser to Google | Held by Google under its terms; see §6.7 |
| Target: custom domain | TLS 1.2+ at the CDN edge, HSTS, automated certificate renewal with expiry alerting | Origin storage encrypted; artefact signing for integrity |

### 6.5 Network security controls

- **Current:** GitHub's platform protections (TLS, DDoS mitigation, abuse
  controls) are inherited. There is no owner-managed firewall because there
  is no owner-managed network (§4.1).
- **Target:** WAF with managed rule sets plus product-specific rules (rate
  limiting, bot controls, geo rules only if justified), origin locked to
  CDN egress addresses, DNSSEC, and security headers at the edge
  (Content-Security-Policy, X-Content-Type-Options, Referrer-Policy,
  Permissions-Policy). Note: GitHub Pages does not allow custom response
  headers today, which is itself a trigger for the CDN target state if a
  strict CSP becomes a requirement.

### 6.6 Logging, monitoring and SIEM

- **Current:** GA4 provides audience measurement, not security logging.
  GitHub provides commit history (the publishing audit trail) and account
  security logs to the owner. There is no server log because there is no
  server.
- **Target:** edge and origin access logs, WAF events, CI/CD audit logs and
  identity events are centralised into a SIEM with alerting on publishing
  anomalies (unexpected deploy, branch-protection change, new collaborator,
  certificate expiry, traffic spikes) and retention aligned to organisational
  policy. Logs must not capture sensitive payloads — for this product there
  are none to capture.

### 6.7 Data classification and privacy

| Data | Classification | Handling |
|---|---|---|
| Resume content on site and PDF | Public | Published deliberately; claims evidenced (P4) |
| Owner email address shown on page | Public (owner-consented) | `mailto:` link only; no form harvesting |
| Mobile number, home address, internal employer detail | **Never publish** | Excluded from site, PDF and repository; privacy gate scans for phone/address patterns before merge (Playbook 01) |
| Visitor analytics (GA4) | Internal measurement | Page views and engagement events; no visitor accounts, no form data, no advertising features added by this site |
| Repository history | Public | Assume anything committed is permanent and world-readable, including in forks and caches |

Privacy position, stated plainly: **there is no backend and no personal
information is collected by the site itself.** The only third-party data flow
is GA4 measurement from the visitor's browser. That still deserves care:
analytics changes are reviewed for consent and purpose (target state adds
consent mode), data retention in GA4 is set to the minimum useful period,
and no additional trackers are added without a design update. Site/PDF parity
is also a privacy control: the PDF must not contain fields the site
deliberately omits, and the PDF builder is written to keep the mobile number
off both renderings.

### 6.8 Vulnerability management

- **Current:** attack surface is the static files, the small JavaScript
  surface, the GA4 script supply chain, and the owner's GitHub account.
  Controls: MFA, dependency minimalism (no JavaScript libraries at all),
  prompt review of any third-party script change, and GitHub security alerts
  on the repository.
- **Target:** SAST/DAST and dependency scanning in CI, scheduled
  accessibility and link checks, periodic penetration testing proportionate
  to risk, patch SLAs by severity (zero critical findings at release, per
  Playbook 01), and a documented disclosure contact.

### 6.9 STRIDE threat model

| Threat | Example for this product | Mitigation (current → target) |
|---|---|---|
| **S**poofing | Attacker impersonates the owner and publishes false content | MFA on the publishing identity → SSO/MFA, signed commits, branch protection |
| **T**ampering | Page or PDF altered to misrepresent experience | Git history makes tampering evident; revert restores truth → PR review, artefact signing, deploy provenance |
| **R**epudiation | Dispute over who published a claim and when | Commit history with timestamps → immutable audit trail, traceability requirement → release |
| **I**nformation disclosure | Private field (mobile, address) accidentally published | Privacy checklist, pre-publish diff review, never-commit rule → automated phone/address pattern scan in CI |
| **D**enial of service | Traffic flood takes the resume offline during a job search | GitHub Pages platform mitigation → CDN caching, WAF rate limiting, uptime alerting |
| **E**levation of privilege | Collaborator or CI token gains publish rights beyond role | Single owner identity, no standing collaborators → RBAC, least-privilege workload identity, access reviews |

Residual risk is dominated by account compromise and accidental disclosure,
not by application vulnerabilities — there is almost no application. Controls
are weighted accordingly.

## 7. Infrastructure design

### 7.1 Compute, storage, database, messaging and caching

| Layer | Current state | Target state at scale |
|---|---|---|
| Compute | None owned. GitHub Pages serves static files; the owner's workstation runs the PDF builder | Still static-first: CDN edge + static origin. Serverless functions only if a future feature (for example a form) is approved through design |
| Storage | Git repository (source + generated PDF); Pages hosting | Versioned object storage for release artefacts, lifecycle rules for old versions |
| Database | **None. There is no database.** No visitor data, no content database — content is the HTML | Still none unless a feature requires one; any database proposal triggers PIA, backup design and this document's revision |
| Messaging / queues | None | None for a static product; eventing only with a backend feature |
| Caching | Browser caching and GitHub Pages' platform caching | CDN cache with explicit TTLs, cache invalidation on deploy, immutable asset naming if a build step is ever introduced |

### 7.2 Environments

| Environment | Current | Target |
|---|---|---|
| Local | Owner workstation: edit HTML/CSS/JS, run `tools/build_resume.py`, preview in browser | Same, plus containerised tooling for reproducibility |
| Preview | Not formalised; changes are checked locally before push | Per-pull-request preview deployment with checks |
| Production | GitHub Pages from `main` branch root | CDN-fronted origin, progressive deploy with abort triggers (Playbook 04) |

There is no staging database to keep in sync, no environment-specific
configuration, and no secrets per environment — a direct benefit of the
static design.

### 7.3 Infrastructure as code

Current infrastructure is a repository setting (Pages publishing from
`main`), documented here and in the README rather than codified. In the
target state, DNS, CDN, WAF, certificates, logging and alerting are defined
as code (for example Terraform), peer-reviewed like application code, applied
through the pipeline with plan/apply separation, and drift-detected on a
schedule. Manual console changes to production are treated as incidents to
be reconciled back into code.

### 7.4 CI/CD pipeline

Current flow is manual but disciplined: edit, rebuild the PDF if content
changed, verify parity and privacy, commit, push; GitHub Pages publishes.
The target pipeline automates the gates the playbooks already require.

```mermaid
%%{init: {'theme':'base','themeVariables':{'background':'#e0e5ec','primaryColor':'#e4e0fb','primaryTextColor':'#2f3b52','primaryBorderColor':'#7c6ff0','lineColor':'#8a97ad','secondaryColor':'#dfe6ee','tertiaryColor':'#eef2f7','fontFamily':'Segoe UI, Roboto, sans-serif'}}}%%
flowchart LR
    edit["Edit content<br/>index.html / style.css / app.js"]:::actor
    build["Build PDF<br/>tools/build_resume.py"]:::service
    verify["Verify<br/>site/PDF parity, privacy scan,<br/>links, accessibility"]:::security
    commit["Commit to main<br/>(target: pull request + review)"]:::data
    ci["CI checks<br/>(target: lint, scans, Lighthouse)"]:::security
    pages["GitHub Pages deploy<br/>publish main branch root"]:::service
    live["Live site<br/>HTTPS, GA4 measuring"]:::external
    rollback["Rollback<br/>revert commit and republish"]:::security

    edit --> build --> verify --> commit --> ci --> pages --> live
    live -.->|"defect or bad publish"| rollback
    rollback -.-> pages

    classDef actor fill:#dbe7fb,stroke:#5b8def,stroke-width:2px,color:#2f3b52
    classDef service fill:#e4e0fb,stroke:#7c6ff0,stroke-width:2px,color:#2f3b52
    classDef data fill:#d3f0eb,stroke:#2bb3a3,stroke-width:2px,color:#2f3b52
    classDef external fill:#fdeeda,stroke:#f2994a,stroke-width:2px,color:#2f3b52
    classDef security fill:#fde3e3,stroke:#eb5757,stroke-width:2px,color:#2f3b52
```

Pipeline rules (both states): site and PDF are released together; a release
is not done until parity is verified; the privacy gate (no private fields)
must pass; every publish is a traceable commit; rollback is always a revert,
never a hand-edit of production.

### 7.5 Observability

| Signal | Current | Target |
|---|---|---|
| Audience | GA4 visits, downloads, contact click-through | Same, with consent mode and defined events |
| Availability | Manual checks; GitHub status | Synthetic uptime checks, alerting to owner/on-call |
| Performance | Lighthouse checks on change (target scores 90+) | Real-user and synthetic performance budgets in CI |
| Errors | Browser console only; no server errors exist | Edge error rates, broken-link monitoring |
| Security | GitHub account alerts | SIEM alerts per §6.6 |
| Freshness | Content review cadence | Days-since-verified-update metric (Playbook 01) |

### 7.6 Backup and disaster recovery

The repository is the backup: full history, cloneable anywhere, with the
generated PDF and its builder both versioned so the artefact can be
regenerated. GitHub Pages can be replaced by any static host in minutes
because there is no proprietary runtime.

| Measure | Current | Target |
|---|---|---|
| RPO (data loss) | Zero for committed content; uncommitted local edits are the only exposure | Zero for merged changes; artefact store versioned |
| RTO (restore service) | Revert-and-republish, or repoint to an alternative static host; realistically under an hour | Automated redeploy of last known-good artefact; target under 30 minutes |
| DR testing | Clone-and-serve sanity check | Scheduled restore drill with evidence (Playbook 01 NFR table) |

### 7.7 Scaling and resilience

Static hosting scales by caching: read traffic does not touch any
owner-operated component, so a traffic spike is a platform concern, not an
application concern. Resilience comes from having no state to lose, no
database to corrupt and no session to fail over. The realistic failure modes
are a bad publish (mitigated by revert), platform outage (mitigated by
portability to another static host), and account lockout (mitigated by MFA
recovery hygiene). Target state adds CDN multi-edge caching and health-based
origin failover only if availability requirements ever justify them.

### 7.8 Cost controls

Current run cost is effectively zero beyond the owner's existing accounts:
GitHub Pages hosting and GA4 are free at this scale, and there is no compute
or database bill. Cost design (Playbook 01) still applies: any target-state
adoption (custom domain, CDN, WAF, SIEM) requires a named trigger (§3.3), a
monthly cost estimate, billing alerts with a low threshold, and a review
date. Cost blow-outs are treated as a design defect, not a finance surprise.

## 8. Integration points and external dependencies

Only integrations evidenced in the repository are listed. The site does not
embed social feeds, fonts from third parties, or a contact-form service.

| Dependency | Type | Purpose | Data exchanged | Failure impact |
|---|---|---|---|---|
| GitHub Pages | Hosting platform | Serves site and PDF over HTTPS from `main` | Published static files | Site unavailable; portable to another static host |
| GitHub repository | Source control / publishing | Versioning, review record, deploy trigger | Commits by owner | Cannot publish; live site unaffected |
| Google Analytics 4 (`gtag.js`) | Third-party script | Visit and engagement measurement | Page-view events from visitor browser to Google | Measurement gap only; content unaffected |
| GitHub profile link | Outbound link | Visitor can view owner's GitHub presence | None until clicked | Dead link; caught by link checking |
| `mailto:` contact link | Browser hand-off | Visitor emails owner from their own mail client | None collected by site | Visitor uses another channel |

Note on LinkedIn: the owner's LinkedIn profile references this site, and
title consistency between profiles is a content-governance concern
(Playbook 01), but the site itself contains no LinkedIn embed, script or
link, so LinkedIn is not an integration of this system.

## 9. Architecture decisions (ADR summary)

Decisions below are recorded here in summary; significant future decisions
get full ADRs per Playbook 01 §6.

| ID | Decision | Rationale | Consequence |
|---|---|---|---|
| ADR-001 | Plain HTML/CSS, no framework, no site build step | One page of content; zero dependency and supply-chain surface | Hand-authored markup; revisit only if content volume grows |
| ADR-002 | GitHub Pages from `main` branch root | Free, HTTPS, publish-on-push, fully reversible | No custom response headers; `github.io` hostname until a custom-domain trigger fires |
| ADR-003 | Neumorphism design system in a single stylesheet | Distinctive professional identity, light/dark schemes, print support | Contrast must be actively verified for WCAG AA |
| ADR-004 | PDF generated locally by `tools/build_resume.py`, committed as artefact | Exact format control, site/PDF parity in one release | Regeneration is a manual release step; parity checklist required |
| ADR-005 | GA4 as the only third-party script | Lightweight measurement of visits/downloads | Third-party data flow to govern (§6.7); no other trackers without design update |
| ADR-006 | No backend, database, accounts or forms | Nothing to breach, patch or operate; privacy by subtraction | Contact is `mailto:` only; any interactive feature needs a new design |
| ADR-007 | Private fields never committed | Repository is public and history is permanent | Privacy gate on every publish; PDF parity includes omissions |
| ADR-008 | Diagrams as Mermaid in markdown | Rendered by GitHub, versioned with the design, diffable | No true neumorphic drop shadows; palette approximation (see §6.1 note) |

## 10. Open questions and assumptions

| # | Item | Type | Owner / resolution path |
|---|---|---|---|
| 1 | Custom domain: adopt or stay on `github.io`? | Open question | Owner decision; trigger table §3.3 |
| 2 | Consent banner / GA4 consent mode requirement for target audiences | Open question | Privacy review before any analytics expansion |
| 3 | Selected Projects section and role/title updates | Open content question | Playbook 02 elicitation, then Playbook 01 design delta |
| 4 | GitHub Pages availability and limits remain suitable at current traffic | Assumption | Monitor via GA4 and uptime checks in target state |
| 5 | Single-owner publishing remains acceptable | Assumption | Revisit if contributors are added (branch protection, RBAC) |
| 6 | PDF format stays a two-page synced rendering | Assumption | Parity check each release; format change via ADR |

## 11. Governance and controls for design changes

This document is governed consistently with the delivery playbooks:

- **Stage gates.** Material design change passes G2 (design approval) before
  build, per [Playbook 01](playbooks/01-design.md) and the gate model in the
  [playbook index](playbooks/README.md). Small content changes take the
  light-touch path; tailoring is recorded, never assumed.
- **Versioned artefacts.** This design, ADRs and playbooks live in git.
  Changes are reviewed commits; in the scaled model, pull requests with
  architect and privacy review, branch protection and CI checks — no direct
  unreviewed edits to production content.
- **Privacy gate.** Every publish is scanned for private-field patterns
  (mobile number, home address) across site, PDF and docs before merge.
- **Parity gate.** Site and PDF are released together; parity, including
  deliberate omissions, is verified before the release is called done.
- **Claims gate.** New claims need an evidence source in the content
  inventory; titles stay consistent across the site, PDF and external
  profiles.
- **Analytics gate.** Tracking changes are reviewed for consent and purpose;
  no new third-party scripts without updating §8 and §6.7.
- **Risk acceptance.** Deviations from this design require a named owner, an
  expiry and a compensating control — never silent acceptance.
- **Review cadence.** This document is reviewed when a scale trigger fires
  (§3.3), when an integration changes, or at least when content is
  materially refreshed, so the design never drifts from the built reality.

*Australian English. Current state: plain HTML/CSS/JS, GitHub Pages, GA4,
Python PDF builder (`tools/build_resume.py`). Target state is a design for
scale, adopted only on named triggers.*
