# Evidence capture and publication rules

[Portfolio](../../README.md) · [Ticket template](../troubleshooting-template.md) · [Manifest](manifest.csv)

## Current evidence state

**No Windows practice ticket has been completed and no Windows/runtime screenshots have been collected.** The practice-evidence manifest intentionally contains a header and **zero data rows**. Do not add sample rows that look like performed work.

The separate [automated provisioning record](../../evidence/lab-provisioning.json) is real infrastructure evidence, not a human-completed Windows ticket. The [SVG/Mermaid architecture](../architecture.md) is a labeled design, not a screenshot. Local documentation/script tests demonstrate only what their stated scope actually exercised.

## Capture a real attempt

1. Use the [ticket template](../troubleshooting-template.md). Record ticket ID, actual operator, time with time zone, machine alias, OS/PowerShell build, prerequisites and assistance **before** the attempt. A scenario can be simulated; its output must be real.
2. Keep raw notes, original screenshots, full event exports and unfiltered reports **outside this repository**, in private storage. Do not rely only on `.gitignore` to protect a secret.
3. Pause transcripts, screen recordings and screenshot capture before password, credential, Microsoft-account, license/registration or DSRM entry. Resume only after the prompt closes. Never collect a screenshot of a credential prompt “because it is masked.”
4. Capture a relevant region using Windows Snipping Tool / `Win+Shift+S`, or a carefully cropped VM console. Show the lab alias, meaningful settings/result and enough context to interpret it. Hide unrelated tabs, consoles and navigation panes. Screenshots of wizard pages prove configuration intent, not successful client behavior.
5. Save before/after evidence separately. Include a small control/negative test and cleanup/rollback evidence where the ticket requires them. Capture the correct user context for `gpresult`; a privileged session can give misleading access-test results.
6. Use a copy for publication. Crop unnecessary regions and cover sensitive text with **opaque solid rectangles**, not blur, transparency or a removable annotation layer. Export a flattened PNG. Reopen the exported file and zoom in to confirm the hidden text is unrecoverable from the visible image; also inspect file metadata.
7. Inspect every pixel and text export for credentials/tokens, personal email addresses, real names, actual production IPs, public service hostnames, MAC/client IDs, serial/activation identifiers, network/backup paths, and unrelated service details. `ipconfig /all`, DHCP leases, `gpresult`, event messages and VM navigation panes are common leaks. Only planned lab addresses and synthetic identities may remain.
8. Name the reviewed file by ticket and sequence, for example `T05-01-dhcp-before.png`. Future sanitized images may go in `docs/evidence/screenshots/`; no screenshot directory or image is populated now. Image binaries require manual review and the publication guard may intentionally refuse them until handled by the owner.
9. Add a manifest row **after** a real artifact exists and review passes. Verify its relative path, then link it from the ticket's actual report. Derek must verify and explain the result before the ticket becomes his demonstrated skill.

## Manifest fields

| Field | Meaning |
| --- | --- |
| `evidence_id`, `ticket_id` | Unique artifact ID and numbered practice ticket |
| `status` | Actual state, such as captured/reviewed; not an invented pass |
| `performed_at` | ISO-8601 timestamp including offset for the real attempt |
| `operator`, `environment` | Who acted; lab alias, OS and relevant shell build |
| `artifact_path` | Existing sanitized file path relative to repository root |
| `redactions` | What classes of information were removed, not the secret values |
| `verification` | Specific observed acceptance check and remaining limits |
| `reviewed_by` | Person who reviewed the sanitized artifact |
| `assistance` | AI, vendor guidance, other help, or independent repeat |

## What is not evidence

- AI-generated terminal output, screenshots, user accounts, log lines or “successful” restores.
- A code block labeled expected output without a real execution behind it.
- An architecture diagram, unchecked checklist, planned address, pending ticket or script's filename.
- A running VM without Windows installed, a job schedule without a successful artifact, or a snapshot without an independent backup.
- Linux PowerShell parser/runtime tests as proof of Windows PowerShell 5.1, AD modules, domain join or Windows GUI behavior.

A private repository can still leak through later sharing/history. Never commit secrets in the first place. Before publication, run the project's actual safety checks on the intended files, review the exact staged diff and repository history manually, and treat a scanner pass as a limited safety net—not proof of no disclosure. Drafting this documentation did not execute any Windows configuration or practice tickets. Repository publication is a separate, reviewed operation; it does not change those execution states.
