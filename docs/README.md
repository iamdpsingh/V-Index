# Documentation register

November 28 additions: [extraction option experiments](EXTRACTION_OPTIONS_REVIEW.md),
[public privacy/legal readiness review](PRIVACY_REVIEW_2026-11-28.md), and the
[current quota-outage status](RELEASE_STATUS.md). Earlier measurements remain dated.

Reconciled November 21, 2026 (IST). Owner: Dhruv Pratap Singh. All first-party
Markdown references are classified below; active instructions no longer rely
on old milestones/frontend assignments/deployment holds. Dated history and native
evidence retain their original claims and timestamps rather than being rewritten.

## Start and maintain

- **Receiving team:** [complete handoff](../handoff/README.md).
- **Current result:** [release status](RELEASE_STATUS.md) and [challenge criteria](ACCEPTANCE_TESTS.md).
- **Engineering contributors:** [root instructions](../AGENTS.md), local
  [Next.js guidance](../apps/web/AGENTS.md), [setup/release](../handoff/03_DEVELOPMENT_AND_RELEASE.md).
- **Owner/rights:** [copyright](../COPYRIGHT.md) and [brand attribution](BRANDING.md).

Maintain the relevant active reference whenever code/contracts, access, retention,
hosting or product scope changes. Record code SHA, environment and date for new
verification. Keep provider run evidence immutable. Do not replace an unresolved
state with a document-level “complete” claim or a generic completion percentage.

## Active references and draft communication

| Document | Purpose |
| --- | --- |
| [ACCEPTANCE_TESTS.md](ACCEPTANCE_TESTS.md) | Original challenge criteria, evidence and unresolved acceptance. |
| [ACCOUNTS_API.md](ACCOUNTS_API.md) | Private account/profile/resume/photo/recommendation contracts and configuration. |
| [API.md](API.md) | Public/operator API, production base, filters, pagination and security boundaries. |
| [ARCHITECTURE.md](ARCHITECTURE.md) | Current runtime, storage, source ingestion, concurrency and trust boundaries. |
| [BACKLOG.md](BACKLOG.md) | Current implemented scope and explicit remaining operational exceptions. |
| [BRANDING.md](BRANDING.md) | Rolewisp identity, attribution, owner-supplied LinkedIn and permitted assets. |
| [CONNECTOR_CONTRACT.md](CONNECTOR_CONTRACT.md) | Shared collector/projection rules and provider-specific limits; dated cohort history labelled. |
| [COSTS.md](COSTS.md) | Actual hosting model, measured snapshot size, quotas and unmeasured bills. |
| [COVERAGE.md](COVERAGE.md) | All required platform rows and dated native evidence; historical proof, not current source health. |
| [DELIVERY_PLAN.md](DELIVERY_PLAN.md) | Current sequencing, owner-held coverage expansion and release priorities. |
| [DEPLOYMENT.md](DEPLOYMENT.md) | Local/Compose/Vercel entry points and migration/rollback invariants. |
| [LIVE_INDEX_REQUIREMENTS.md](LIVE_INDEX_REQUIREMENTS.md) | Executable scheduling, browser freshness, lifecycle and observed proof. |
| [OPERATIONS.md](OPERATIONS.md) | Hosted monitoring, failure diagnosis, backup and recovery commands. |
| [PLANS_AND_PRICING.md](PLANS_AND_PRICING.md) | Regional Free/Plus catalogue; payment activation intentionally unavailable. |
| [PRIVACY_REVIEW.md](PRIVACY_REVIEW.md) | Actual technical retention/analytics practices and open operator/legal gates. |
| [PRODUCTION_RELEASE_REQUIREMENTS.md](PRODUCTION_RELEASE_REQUIREMENTS.md) | Owner release requirements; not a statement all gates passed. |
| [PRODUCT_DESIGN.md](PRODUCT_DESIGN.md) | Current UI identity, workflows, accessibility and real-data review requirements. |
| [PRODUCT_REQUIREMENTS.md](PRODUCT_REQUIREMENTS.md) | Original challenge, owner-approved additions and intentional deferrals. |
| [PUBLIC_UPDATE_2026-11-21.md](PUBLIC_UPDATE_2026-11-21.md) | Editable public update draft; neither sent nor a challenge score. |
| [RELEASE_CHECKLIST.md](RELEASE_CHECKLIST.md) | Internal twenty-check matrix; explains why it is not overall completion. |
| [RELEASE_HANDOFF.md](RELEASE_HANDOFF.md) | Concise technical reviewer walkthrough, links to the full handoff. |
| [RELEASE_STATUS.md](RELEASE_STATUS.md) | Dated deployed results, CI baseline and remaining exceptions. |
| [SUBMISSION.md](SUBMISSION.md) | Founder/startup pitch and repo/demo evidence package; submission unverified. |
| [VERCEL_SERVICES.md](VERCEL_SERVICES.md) | Actual services/binding/daemon/env/upload/quota and rollout reference. |

## Historical references

These files are classified at their entry point. Old counts, assignments and
pause statements describe their original period; they do not override active
references or authorize new work. Original pre-reconciliation versions of rewritten
files remain in [Git history](archive/2026-11-21/README.md).

| Document | Preserved scope |
| --- | --- |
| [ANTIGRAVITY_ACCOUNTS_HANDOFF.md](ANTIGRAVITY_ACCOUNTS_HANDOFF.md) | Earlier screen/API assignment and requirements. |
| [ANTIGRAVITY_BACKEND_REVIEW_2026-11-08.md](ANTIGRAVITY_BACKEND_REVIEW_2026-11-08.md) | Dated independent connector integration review. |
| [ANTIGRAVITY_DESIGN_TASK.md](ANTIGRAVITY_DESIGN_TASK.md) | Earlier frontend implementation brief. |
| [ANTIGRAVITY_HANDOFF.md](ANTIGRAVITY_HANDOFF.md) | Historical frontend and connector handoff updates. |
| [ANTIGRAVITY_START_HERE.md](ANTIGRAVITY_START_HERE.md) | Earlier ownership and execution brief. |
| [CHALLENGE_UPDATE_2026-11-07.md](CHALLENGE_UPDATE_2026-11-07.md) | Historical unpublished challenge update. |
| [COVERAGE_WORKFLOW.md](COVERAGE_WORKFLOW.md) | Dated coverage investigation ledger, not current task assignment. |
| [ENTERPRISE_RESEARCH.md](ENTERPRISE_RESEARCH.md) | Dated enterprise interface research. |
| [FRONTEND_REVIEW_66baef8.md](FRONTEND_REVIEW_66baef8.md) | Review of a preserved frontend revision. |
| [PLATFORM_IDENTITY_RESEARCH.md](PLATFORM_IDENTITY_RESEARCH.md) | Dated product identity research. |
| [ROLEWISP_FRONTEND_DESIGN.md](ROLEWISP_FRONTEND_DESIGN.md) | Design study/assignment archive; current product design takes precedence. |
| [SECURITY_REVIEW_2026-11-07.md](SECURITY_REVIEW_2026-11-07.md) | Scoped dated security review, not current certification. |
| [V0_RELEASE_PLAN.md](V0_RELEASE_PLAN.md) | Superseded hosting/credit plan. |
| [VALIDATION.md](VALIDATION.md) | Append-only historical validation ledger; results belong to their stated SHA. |

## Other maintained assets

| Asset | Classification / handling |
| --- | --- |
| [Root README](../README.md) and [handoff pointer](../HANDOFF.md) | Current repository entry points |
| [handoff/](../handoff/README.md) | Ten-document management/technical transfer package, version 1.0 |
| [openapi.json](openapi.json) | API specification; regenerate/check against API changes, not prose history |
| [providers.json](../backend/providers.json) and [evidence/](../evidence/) | Native acceptance inventory and timestamped records; no evidence rewritten in this pass |
| [Design archive](design/rolewisp/README.md) | Editable SVG/PNG/token/font studies, not shipped-UI or current job-count evidence |
| [Archived backlog](archive/BACKLOG_BEFORE_RELEASE_FINALIZATION.md) | Historical backlog; its status is superseded |
| [Reconciliation baseline](archive/2026-11-21/README.md) | Exact earlier SHA and retrieval commands |
| Font OFL files | Third-party legal notices preserved verbatim, not rewritten as owner's copyright |
| apps/web/AGENTS.md | Next-generated framework-specific guide; preserve and follow installed docs |

Local .cache is neither handoff content nor a deployable dataset. Secrets,
private resume/account records, provider credentials and raw backups must be
transferred separately through approved private custody.

## Reconciliation verification

This pass checked all 56 first-party Markdown files for local links and found
zero broken paths. Production frontend build and 38 relevant browser checks
passed. The shared copyright/footer was additionally checked on five routes
across desktop and mobile (ten combinations), including the exact LinkedIn URL,
keyboard focus and absence of horizontal overflow. [Recorded footer review](../evidence/20261121-handoff-footer-review.json).
This is documentation/UI verification, not additional platform coverage or a
new security/legal certification.


November 21 follow-up adds `scripts/check_production.py`, the independent
production-monitor workflow, its scoped monitoring API/OpenAPI reference and
[actual live/drill evidence](../evidence/20261121-external-monitor-verification.json).
[Preview isolation/cost inquiry](../evidence/20261121-release-gate-progress.json)
and [authentication-revoking restore drill](../evidence/20261121-recovery-auth-revocation.json)
extend the baseline without rewriting earlier evidence.

[Hireology's current native-template repair](../evidence/20261121-hireology-ssr-repair-live.json)
rechecks two existing installations, without adding platform coverage. The
connector contract records its roster/identity safeguards and bounded scope.


[Latest release-gate outcomes](../evidence/20261121-current-release-gate-outcomes.json)
separate repaired Hireology production ingestion, real hosted upstream denials,
genuine monitor alerts and owner-held items. The authored twenty-check matrix
remains incomplete; tests and local native probes are not substituted for hosted
success or external activation/submission.
