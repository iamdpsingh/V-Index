# Rolewisp release status

## December 1 coverage follow-up

CareerSiteCloud now discovers 2,119 unique IDs from its native sitemap, including
multilingual slugs. A full attempt validated 123 details before a sitemap-linked
HTTP 404 stopped reconciliation. Fresh remaining-platform policy checks and four
other CareerSiteCloud tenants did not resolve the external gates. Complete
coverage stays **71/78**. [Current report](COVERAGE_REVIEW_2026-12-01.md).

## November 28 coverage expansion resumed

The owner resumed the seven remaining platforms. A real Talenetic entity-comparison
bug is repaired, and a CareerSiteCloud connector is integrated against the reviewed
WPP tenant with nine freshly validated native details. Full enumeration remains
blocked; recorded coverage stays **71/78**, not 72/78.
[Implementation, evidence and outstanding gates](COVERAGE_RESUMPTION_2026-11-28.md).
Earlier statements below that expansion is paused are historical.

## November 28 current outage and extraction experiments

The public jobs API was observed failing while the static site/catalogue remained
available. The owner identifies exhausted Neon data-transfer allowance; no live
recovery is verified. Transfer-reducing queries and bounded database-recovery
backoff are implemented, but cannot reset a provider quota. Deployment/provider
access, allowance recovery and fresh successful indexing remain necessary.

All ten runnable libraries from the owner's extraction list and three additional
HTTP clients passed their explicitly scoped experiments. Four no-code tools are
blocked by absent accounts/Windows. These tests grant zero new verified platforms;
coverage remains 71/78. [Results](EXTRACTION_OPTIONS_REVIEW.md).

Public notices now disclose processors/international processing, deletion/backup
reconciliation, unavailable child-consent controls and the unverified contact.
[Policy review](PRIVACY_REVIEW_2026-11-28.md) records the remaining operator/legal
gates. The older dated measurements below are retained as history, not current
uptime, job-count or completion claims.

The executable follow-up passed backend/frontend/stack CI at `adc2248`. Public
privacy/terms/cookies/refunds pages were then checked at HTTP 200 with the current
notice date. The live jobs API returned no-store HTTP 503 with Retry-After 60,
confirming deployed outage handling, not restored search or indexing.
[Follow-up evidence](../evidence/20261128-release-followup.json).

Updated November 21, 2026. [Rolewisp](https://rolewisp.vercel.app) is deployed
with a persistent indexing worker. Coverage expansion remains paused at
**71/78 platforms (91.0%)**. The [internal release checklist](RELEASE_CHECKLIST.md)
records fifteen passes and five grouped open areas; this is not an overall
completion percentage or Vaya score.
The challenge criteria are not all complete.

## Measured production results

- Public index: **7,937 jobs** at the recorded hosted review. Fresh initial
  collection, not a copied local development database.
- **142** registered sources; **127** with an initial complete success,
  **15** without one, **14** with consecutive failures, zero stale/abandoned
  sources at that snapshot. Counts overlap by definition. A running interrupted
  source can appear in failed-run diagnostics while its next attempt is active.
- A second real Ashby fetch completed with **78 jobs**, versus **77** initially;
  the index increased by one. This was an operator-triggered native refresh,
  not a claim that six hours of unattended operation were observed.
- Hosted checks passed: private profile/resume ownership, employer ownership and
  unverified-publish denial, operator authorization, login/signup limits with
  Retry-After, signed proxy metadata, no-store and Secure/HttpOnly cookies.
- Production backup: **42,387,200 encrypted bytes**, all **16 tables** restored
  and count-matched in an isolated PostgreSQL 18 instance. Anonymous archive
  access returned **403**; provider-confirmed expiry is **seven days**.
- Actual desktop/mobile search, pagination, combined filters, details/apply links,
  favicon and profile editing passed with no observed overflow or page errors.

[Hosted review](../evidence/20261121-hosted-release-review.json),
[backup](../evidence/20261121-hosted-backup.json),
[production UI](../evidence/20261121-production-product-review.json),
[profile review](../evidence/20261121-production-private-profile-review.json).

## Integrated implementation and validation

Candidate/Employer onboarding, private manual profiles and qualification
categories, encrypted resume/photo storage, recommendations, owned employer
drafts, verification/recovery and OAuth backend are integrated. Live provider
activation is a separate gate. Resume parsing was removed by owner request;
paid checkout remains intentionally deferred.

Baseline CI passed **1,244 backend tests**, one skipped, with PostgreSQL
and Redis enabled. The preceding local full run passed 1,237 followed by seven
classification cases; the original evidence preserves those separate scopes. Browser suite: **192 passed, 10 skipped**. Frontend build, Ruff and
mypy passed. Production Python audit checked **44 packages** with zero known
vulnerabilities; npm audit also returned zero. Offline heuristic secret/history
review found no confirmed credential in the reviewed scope, which is not a
proof that all leak forms or all external systems are safe.
[Validation](../evidence/20261121-release-validation.json). Read actual CI for
the submitted revision in [Verify](https://github.com/iamdpsingh/V-Index/actions/workflows/ci.yml).

## Remaining exceptions

Current fetch failures include robots denials, HTTP 429 cooldowns, a removed
route, a redirect, publisher/schema mismatches, incomplete native enumeration,
conflicting descriptions and a deployment-interrupted attempt. They retain
observations and never imply closure. Full initial-source success is open.

Full platform acceptance remains open: Paycom, Dover, Paycor and UltiPro have
partial extraction; Talenetic has one complete board and an incomplete second
board with required-field gaps. CareerSiteCloud and eJobBoard have no usable
integrated live coverage. [Coverage matrix](COVERAGE.md),
[workflow](COVERAGE_WORKFLOW.md), [record audit](../evidence/20261120-record-quality-local.json).
These historical audits are not a current hosted census.

External alerts, verified support, real provider email/OAuth checks, independent
recovery-key custody, deletion reconciliation, credential rotation confirmation,
custom-domain/legal review, measured bills/quotas and authenticated Vaya submission
remain open. The owner explicitly retains example@rolewisp.in as an unverified
placeholder. No leaderboard rank, full compliance or acquisition is claimed.

[Handoff](RELEASE_HANDOFF.md), [operations](OPERATIONS.md),
[privacy](PRIVACY_REVIEW.md), [backlog](BACKLOG.md), [submission draft](SUBMISSION.md).


## November 21, 14:43 IST follow-up

The independent read-only monitoring probe checked 9,180 jobs, one live worker,
128/142 sources with an initial success, fourteen without one and nineteen with
consecutive failures; zero stale/abandoned sources. These are new dated metrics,
not retroactive changes to the earlier evidence.

Preview production-setting mappings and preview-only Blob/review mappings were
removed; all eleven then-existing deployments were production. Future previews
need their own resources. A daily restore now invalidates snapshot sessions and
verification/recovery codes after original count checks; an isolated drill
confirmed private-file recovery and untouched source authentication.

An independent GitHub production-monitor workflow passed, and a labelled failure
drill produced the expected error annotation without a real outage. Delivered
email/SMS remains unverified. Backend suite: 1,249 passed, one skipped; Verify
on executable 3cc971c passed backend/frontend/stack.

The owner explicitly retains the placeholder and leaves SMTP/OAuth activation
and Vaya submission open. Billing retrieval returned unavailable, not zero;
long-range CPU metrics require a paid tier and no upgrade was performed.
Thus there is no full 20/20 acceptance. [Monitoring evidence](../evidence/20261121-external-monitor-verification.json),
[isolation/cost review](../evidence/20261121-release-gate-progress.json),
[recovery drill](../evidence/20261121-recovery-auth-revocation.json).


## Latest source recovery and genuine alert, November 21, 15:16 IST

The actual worker committed Hireology's two complete native boards (4/3 jobs),
bringing the recorded initial-success count to **130/142** and the index to
**9,187**. Twelve sources still lack an initial success. The independent probe
reported eighteen failing sources and five stale ones, all five with upstream
access-denied classifications. This is a real source-freshness alert, not a
website outage or the earlier controlled drill. Web/API and worker remain live.

JobBoardFire snapshot churn now uses bounded transient retries without relaxing
complete-enumeration/closure safeguards. LPJC passed a local nine-job native
probe, but its hosted access error remained ineligible for a parser-error retry.
No access denial, robots policy or 429 cooldown was bypassed. Other native
schema/identity/enumeration problems remain to investigate/repair.

The full service-backed suite passed **1,272 tests**, one skipped. Three new
HTTP-code-classification regression cases passed separately, preventing job IDs
from being mistaken for HTTP statuses. Provider/inbox/submission holds, external
notification delivery, key/deletion/legal/domain and measured-cost gates remain
explicitly open. No full 20/20 or acquisition acceptance is claimed.
[Current evidence](../evidence/20261121-current-release-gate-outcomes.json).


The temporary LPJC retry helper was retired after diagnostics confirmed the
hosted problem was access denial, not an eligible parser failure. It scheduled
zero sources. Bounded snapshot-churn retries remain implemented, while upstream
access denials retain their safeguards and continue producing real alerts.

Final cleanup validation: **1,269 passed, one skipped**, with PostgreSQL/Redis.
Six prototype-specific cases were removed together with the unused LPJC retry
helper; the snapshot safety/retry tests remain. Earlier test totals belong to
their recorded revisions and are not platform-coverage measurements.
