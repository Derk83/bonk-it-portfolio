# Troubleshooting ticket template

[Portfolio](../README.md) · [Practice tickets](../exercises/practice-tickets.md) · [Evidence rules](evidence/README.md)

Copy this template for a real practice attempt. Leave unknowns explicit. **Do not turn expected output into observed output.** Store private raw notes outside the repository; add only a reviewed, sanitized report.

## Ticket identity

- **ID / title:**
- **Status:** NOT STARTED / IN PROGRESS / BLOCKED / VERIFIED COMPLETE (choose based on evidence)
- **Performed at (date, time, time zone):**
- **Operator:**
- **Reviewer / Derek's verification:**
- **Environment and OS / PowerShell build:**
- **Scenario type:** simulated lab fault / real observed issue / read-only audit
- **Assistance:** AI / vendor docs / other person / independent repeat (be specific)

## Request and boundary

- **Reported symptom / exact sanitized error:**
- **Affected lab user/device/service:**
- **Expected behavior:**
- **Observed behavior:**
- **Impact / priority rationale:** no invented business outage or SLA
- **Allowed targets / authorization:**
- **Out of scope / stop conditions:**
- **Prerequisites / current blockers:**

## Investigation

| Time and zone | Hypothesis / question | Read-only check and context | Actual result | Interpretation / next step |
| --- | --- | --- | --- | --- |

Differentiate an observation from a conclusion. Note whether commands ran locally, as a standard user or administrator, and against which lab device. A failed ping alone does not prove DNS, DHCP or a firewall is broken.

## Change and rollback plan

- **Chosen cause / evidence supporting it:**
- **Alternatives ruled out and how:**
- **Original state captured privately:**
- **Exact single-target change:**
- **Risk / dependencies / backup prerequisite:**
- **Rollback steps and trigger:**
- **Approval obtained before change:**

Do not paste passwords, credential objects, registration details, unredacted account/MAC information, or full private configuration. Exclude secret-entry intervals from transcripts and screenshots.

## Verification

| Acceptance criterion | Actual check / user context | Evidence ID / sanitized relative path | Result: PASS / FAIL / NOT TESTED |
| --- | --- | --- | --- |

- **Before/after comparison:**
- **Fresh user session or lease required? Completed?**
- **Negative/control test:**
- **Rollback / cleanup actually performed and verified:**
- **Residual risk / what was not tested:**
- **Evidence reviewed for disclosure by / at:**

## Closeout

- **User-facing explanation:** two or three plain sentences about the real outcome.
- **Technical root cause:** only as strong as the evidence supports.
- **What I learned / could repeat without prompts:**
- **Derek's explain-back / independent check:**
- **Status rationale and remaining work:**

Only mark VERIFIED COMPLETE when all stated acceptance and rollback/cleanup requirements have actual evidence. A blocked dependency, read-only diagnosis, generated script, screenshot of a wizard, or successful command return alone is not a completed ticket. Do not close [the audit findings](audit-findings.md) by copying a simulated practice outcome.
