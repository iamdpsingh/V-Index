# Coverage review: December 1, 2026

Recorded fully verified coverage remains **71/78 (91.0%)**. The owner requested
completion of all remaining platforms. This pass improved native extraction but
did not complete the seven outstanding platform acceptance gates. No production
database or existing listing status was modified.

## CareerSiteCloud: working native sitemap discovery

Replaced the failing search-page discovery with the reviewed WPP tenant's native
`/sitemap.xml`. The roster contains **2,119 distinct job IDs**. Parsing now supports
the published percent-encoded multilingual slugs and ignores duplicate category
links while still rejecting duplicate job identities, unscoped URLs, hostile XML,
missing URLs and oversized or empty job maps.

The homepage publishes an old Andheri slug for one immutable ID whose sitemap URL
now says Mumbai. Discovery uses the current sitemap URL and checks homepage IDs
against that roster, without following the stale homepage redirect. Detail
identity must match the requested sitemap URL. Final sitemap/homepage membership
checks still precede any complete snapshot.

A full enumeration/detail attempt validated **123 native job records**, including
full descriptions, employer, title, location, posting dates and application links.
The next sitemap-listed job returned **HTTP 404**, so the run failed without
reconciliation. This is not a complete 2,119-job extraction. The failed identifier
and source URL are recorded in the public evidence.

The unfiltered `/search`, its page-query variant, and an exact employer-filter
query advertised by the board still return HTTP 502. A keyword view cannot replace
full enumeration. Reviewed second-tenant candidates remain unavailable:

- `mn-dps.careersitecloud.com` and `bca.careersitecloud.com`: robots disallow.
- `duke-health.careersitecloud.com` and `abt-associates.careersitecloud.com`:
  robots fetch returns HTTP 403; no sitemap request followed.

Large-board checkpointing against the existing worker budget is still outstanding;
the failed native snapshot does not establish production readiness.

Evidence: [roster](../evidence/20261201-careersitecloud-sitemap-roster.json),
[full attempt](../evidence/20261201-careersitecloud-full-attempt.json),
[other tenants](../evidence/20261201-careersitecloud-other-tenants.json).

## Other remaining platforms

| Platform | Fresh result | Required to finish |
| --- | --- | --- |
| Dover | Reviewed native roster resolver is still robots-disallowed. Official API docs require an employer key and paid-plan entitlement. | An allowed complete public feed or employer-approved integration. |
| Paycom | Reviewed public visitor search API remains robots-disallowed. | An allowed authoritative roster or approved integration, then complete detail/application validation across employers. |
| Paycor | Reviewed CareerHome route remains robots-disallowed. | An allowed complete employer feed/integration; employer-side link collections alone do not prove complete enumeration. |
| UltiPro | Actual JobBoardView roster endpoint remains robots-disallowed. | An allowed feed/integration. A similarly named but different permissive route is not a replacement. |
| Talenetic | Previously failing Pro Contract Jobs URL still returns HTTP 410. The error body says the job was removed but does not establish matching posting identity. | A complete, current second board; no closure inference from this HTTP response. |
| eJobBoard | Reviewed UK vendor host still fails connection/DNS resolution. | A current installation of the correct product. No verified live installation has been supplied or discovered. |

[Fresh route evidence](../evidence/20261201-remaining-native-recheck.json).
[Official Dover API requirements](https://docs.dover.com/api/).

UK Teach is a discovery lead for Talenetic: its public `/jobs` page reports 401
jobs and robots permit crawling with a ten-second delay. Its job detail exposes
JobPosting metadata, but the inspected first-party board, privacy, terms and
Talenetic vendor page did not establish its platform identity. A competitor's
classification is a discovery hint, not independent proof. It is not integrated
or counted as Talenetic coverage. Generic hidden expired/application messages in
its HTML must not be interpreted as visible job status without further validation.

## Verification and limits

The final backend suite passed **1,226 tests**, with **66 service-dependent skips**.
Ruff, formatting and mypy passed. No new runtime dependency,
paid service, proxy, account or access-control workaround was introduced.

The external access and installation requirements above remain necessary. Do not
mark these platforms complete, count partial records as verified platforms, or
present this work as proof of production pipeline health.
