# Coverage resumed: November 28, 2026

The owner resumed coverage expansion. Recorded complete platform coverage remains
**71/78 (91.0%)**. The work below grants zero additional verified platforms.
Production indexing remains blocked by the separately recorded Neon quota outage.
These public-native checks did not access the production database.

## Implemented changes

### Talenetic: real title/entity repair

Pro Contract Jobs exposes a visible ampersand in a title but a double-encoded
ampersand in its hidden application metadata. Normalize the remaining HTML entity
before comparing title/company. Genuine title/company conflicts still fail.

The previously rejected native detail now parses correctly. A bounded fresh sample
validated **34 details** against a **38,993-entry** sitemap roster, then stopped on
a sitemap-linked HTTP 410. The full second-board requirement remains blocked;
neither an HTTP error nor a filtered alternative establishes a complete roster.
Its search and RSS routes are robots-disallowed and were not used.

[Native sample evidence](../evidence/20261128-talenetic-native-repair.json).
The Medical Update Online complete run remains historical evidence, not a fresh
November 28 rerun.

### CareerSiteCloud: new reviewed tenant and integrated connector

`https://wpp.careersitecloud.com/` is reachable and serves the vendor's native
template/assets. The vendor apex returning robots 403 does not mean every tenant
is inaccessible. Detection accepts only this reviewed HTTPS root. Filtered paths,
arbitrary hosts and candidate/application-form requests are not accepted.

Nine current native homepage details passed title, employer, full description,
location, original posting date, employment type and application-destination
extraction. One homepage detail returned HTTP 301 and was not followed. Public
application links are recorded, not requested or submitted.

The connector is registered with the existing worker. Its full-snapshot path
requires exact 20-item pagination, matching totals, unique IDs, scoped advertised
next links, all successful details and an unchanged final roster. A malformed,
partial, failed or changing enumeration cannot reach index reconciliation.

**Outstanding:** `/search`, `/search/0` and `/search/1` returned HTTP 502. The
pagination template was observed on the public `/wpp` keyword view, but full
unfiltered pagination has not passed live. `/wpp` is neither full-board coverage
nor a second independent installation. A second reviewed tenant remains needed.
Large-board runtime and any required checkpointing against the existing worker's
600-second refresh budget also remain unverified. Do not seed this as a healthy
production source or declare CareerSiteCloud complete from these samples.

[Nine native details and failures](../evidence/20261128-careersitecloud-native-sample.json).

## Remaining platform gates

| Platform | Remaining gate |
| --- | --- |
| Dover | Allowed complete public feed or approved integration; reviewed native roster API is robots-disallowed. |
| Paycom | Allowed complete native roster/feed and reusable employer evidence; no approved feed supplied. |
| Paycor | Reviewed native roster routes disallowed. Employer mirrors contain links, but have not established authoritative full enumeration. |
| UltiPro | Actual native roster endpoint disallowed; require an allowed feed or approved integration. |
| Talenetic | Second complete independent board, including every detail and final roster confirmation. |
| CareerSiteCloud | Resolve unfiltered search failures, confirm full pagination/runtime, and find a second reviewed installation. |
| eJobBoard | Identify the correct current product and an active native installation; listed UK host fails DNS and alternative vendor root gives no usable roster. |

## Validation

Full local backend suite: **1,224 passed, 66 skipped** before the final additional
successful-snapshot test. Skipped database/service tests are not live evidence.
Ruff, formatting and mypy passed. Native extraction and local regression tests are
reported separately. No failed or partial run closed any production listings.

Next useful work is an authoritative allowed source for the blocked providers,
CareerSiteCloud search recovery/second tenant discovery, and a valid complete
Talenetic second-board roster. Changing libraries cannot make missing permission
or failed enumeration into complete coverage.
