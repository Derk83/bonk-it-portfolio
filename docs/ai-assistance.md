# AI assistance and authorship

[Portfolio](../README.md) · [Evidence rules](evidence/README.md)

## What AI helped with

This portfolio was prepared with **Hermes Agent / AI assistance**: organizing the documentation, drafting the architecture/runbook/exercises/resume language, retrieving vendor references, and checking document structure/links. The supervising setup agent also performed authorized read-only inventory, automated provisioning and local script/tests. Those setup actions are not represented as tasks Derek personally performed.

The [provisioning record](../evidence/lab-provisioning.json) documents real automated infrastructure results. The [baseline](homelab-baseline.md) deliberately identifies supplied observations and their limits. The [script documentation](../scripts/README.md) describes a read-only CSV validator and its actual test scope; it does not establish Windows administration experience.

## What is not claimed

- Derek has not yet completed the Windows installation or any of the 12 practice tickets.
- No Windows screenshots, AD/DNS/DHCP results, client domain join, policy verification, file-share permissions or restore were invented.
- AI-generated instructions, a diagram, passed Linux tests or a provisioned VM shell do not establish a human skill or production outcome.
- No professional Windows employment, certification, uptime, SLA, production responsibility or hiring outcome is implied.

## How a skill becomes Derek's demonstrated work

1. Derek performs the task in the approved lab, or explicitly verifies and can reproduce the relevant assistant-performed result. Record who actually ran commands.
2. Capture genuine, sanitized before/after and acceptance evidence, including failures and cleanup; record actual date, environment and assistance.
3. Derek explains the symptom, investigation, mechanism, verification, rollback and limits in his own words. Repeating the task without step-by-step prompts is stronger evidence than copying commands.
4. Update the ticket/report and README only after the evidence supports the stated outcome. Resume bullets require the separate [proof gates](resume-drafts.md).

Possible interview wording after real work: “I used AI for a starting runbook, checked the vendor documentation, ran the lab task myself, and verified the result with these checks.” Do not say “independent” if assistance was used, or “implemented” for an unread generated plan.

AI can be wrong. The runbook is a learning aid, not a replacement for current vendor guidance, safe authorization, license acceptance or an experienced review of recovery/security changes. Keep sensitive raw data out of AI prompts as well as out of Git.
