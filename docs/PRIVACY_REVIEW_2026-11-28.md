# Public privacy and legal readiness review

Review date: November 28, 2026. Operator: Dhruv Pratap Singh. This is the
completed engineering/policy consistency review for the current implementation;
it is not unconditional public-release approval or a legal-compliance certification.
The owner retains the unverified example@rolewisp.in address and has not activated
SMTP/OAuth. Those decisions are not relabelled as completed legal gates.

## Reviewed implementation and changes

| Area | Finding and disposition |
| --- | --- |
| Data inventory | Account credentials/hashes, private manual profiles, encrypted resumes/photos, employer postings, session/state/rate counters, public jobs and backup copies checked against current routes/models |
| Purpose/minimisation | Search works without an account when the database is available; profile/resume/photo fields are optional; recommendations use professional terms; no AI resume parsing reinstated |
| Processors/locations | Notice now names Vercel, Neon and hosted Redis categories, optional Vaya and configured sign-in/email processing; discloses that recorded deployment includes United States infrastructure |
| Analytics | Existing default-off consent, equally available essential-only choice, withdrawal reload and GPC/DNT handling retained; no new tracking or SDK added |
| Necessary cookies | Session and ten-minute OAuth-state behavior, six-month preference cookie retained; no new cookies introduced by this review |
| Private access | Ownership, exact-Origin writes, HttpOnly cookies and no-store retained; raw native provider JSON is now excluded inside public-read SQL instead of transferred and then discarded |
| Retention | Seven-day sessions, fifteen-minute verification/recovery expiry, seven-day encrypted backup expiry described; public observations are retained separately |
| Deletion | Live account deletion and file/profile controls exist. Backup restore must reconcile subsequent deletions before user access; this remains a manual operator requirement, not an implemented durable deletion ledger |
| Children | Notice now says not to upload children's information and discloses absence of a parental-consent workflow. This does not implement age assurance or satisfy children's-data obligations by itself |
| Terms/content rights | Added listing freshness/availability limitations, source verification, third-party ownership and employer publishing authority; no unsupported content licence or legal immunity claimed |
| Billing/refunds | No payment provider/checkout activated. Existing no-payments/refunds notice remains accurate; no paid entitlements fabricated |
| Public contact | Address retained at owner instruction. Notice now states it is unverified; it must not be presented as a proven grievance/support inbox |

## India DPDP timing checked against primary sources

The [Act commencement notification](https://www.meity.gov.in/static/uploads/2025/11/c56ceae6c383460ca69577428d36828b.pdf)
provides immediate, one-year and eighteen-month stages. The
[notified Rules](https://www.meity.gov.in/static/uploads/2025/11/53450e6e5dc0bfa85ebd78686cadad39.pdf)
likewise distinguish commencement of Rule 4 from the eighteen-month group.
By this review date the one-year stage has elapsed; the eighteen-month stage
has not. Do not describe the whole Act as already effective or use the transition
to claim there are no current privacy/security obligations. Confirm amendments,
applicability and the intended release date with the responsible reviewer.

## Required owner/operator decisions before final release acceptance

1. Provide and verify a monitored support/grievance contact. Retaining the placeholder
   means this gate remains open; the review cannot invent a working inbox.
2. Confirm actual provider accounts, Redis supplier, processing locations, processor
   terms and international-transfer arrangements. Current CLI access was unavailable
   during this review; historical deployment evidence is not a fresh contract audit.
3. Decide age/children eligibility and appropriate controls before knowingly processing
   children's data. A warning in a notice is not a parental-consent mechanism.
4. Assign a named privacy/incident responder and demonstrate rights-request handling,
   deletion reconciliation after restore, incident communications and key custody.
5. Review the applicable jurisdictions, public content permissions, business details,
   trademark/domain position and actual terms with an appropriate legal reviewer.
6. Restore the quota-suspended production database and repeat private-account,
   deletion, consent and public-policy checks on the actual deployment. A local
   test/build is not evidence that the suspended service has recovered.

The public pages have been made more explicit and internally consistent. The
remaining facts/operating controls above prevent a claim of finished public legal
readiness. [Earlier technical privacy inventory](PRIVACY_REVIEW.md).
