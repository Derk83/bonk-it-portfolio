# Conditional resume and interview drafts

[Portfolio](../README.md) · [AI assistance](ai-assistance.md)

**DRAFTS — usable ONLY after Derek has performed and verified the stated work and can explain it. None of the completion bullets below is currently earned.** Link to real reviewed artifacts; keep “personal lab” explicit. Do not present automated VM provisioning as Derek's independent work.

## Currently accurate project-status wording

> Developing a personal Windows administration homelab portfolio with AI-assisted documentation and pre-provisioned isolated Proxmox VMs; Windows configuration and hands-on exercises are pending.

That describes preparation, not demonstrated AD administration. It belongs under an in-progress personal project, not professional employment. Repository privacy/sharing settings are managed separately; never imply a recruiter has access until an authorized share is verified.

## Completion bullets with proof gates

| Draft bullet — personal lab only | Required before using it |
| --- | --- |
| Configured Windows Server AD DS, DNS and DHCP on pre-provisioned isolated Proxmox lab VMs; joined a Windows client and verified name resolution, leases and the domain secure channel. | Derek actually installs/configures the roles and client; runbook acceptance evidence, OS editions/builds, real domain sign-in, DNS/SRV and DHCP/secure-channel results. A VM shell is insufficient. |
| Practiced AD user onboarding, offboarding and account-state troubleshooting using synthetic users and documented verification/rollback. | Completed tickets 1–3 with fresh client sign-in results; explain lockout versus disabled state and the limits of disabling an already signed-in account. |
| Diagnosed lab DNS and DHCP failures using client/server checks, corrected the scoped cause, and verified restored service. | Actual induced lab symptoms, before/after evidence, correct server/binding/scope diagnosis and rollback for tickets 4–6. Do not claim a production incident. |
| Applied an OU-scoped Group Policy setting and confirmed the affected user's result with gpresult; reversed and verified the change. | Ticket 9 completed, correct user/OU context, client effect plus gpresult, and verified rollback. A linked GPO screenshot alone is insufficient. |
| Validated synthetic onboarding CSV requests with a read-only PowerShell script and documented valid/invalid input handling and reports. | Derek runs and reviews ticket 10; exact shell/platform and negative-case outputs recorded. A Linux PowerShell 7 test does not earn a Windows PowerShell 5.1 claim. The validator creates no accounts. |
| Implemented and tested group-based SMB/NTFS access in a personal Windows file-server lab, including allowed and denied standard-user scenarios. | FS1 separately provisioned and ticket 8 completed; evidence of both share and NTFS permissions, fresh group tokens, and cleanup. Currently blocked. |
| Verified an independently stored lab backup by restoring to an isolated test environment and documenting recovery checks and observed recovery time/data loss. | Approved recovery method and actual ticket 12 restore; restored DC isolated, original untouched, recorded checks and measurements. A snapshot, backup task or checksum alone is insufficient. |

Do not add made-up percentages, user counts, recovery times, “enterprise deployment,” “production administrator,” “managed a 17-server Windows environment,” “high availability,” “disaster-recovery expert,” or a certification not earned. Baseline guest counts include containers and non-Windows guests; they are not a Windows fleet or a professional workload.

## Explain-back prompts

- Why is the DC/client DNS set to the lab DC rather than a public resolver?
- Which check distinguishes DNS failure, an unavailable DHCP lease and a domain-join/time problem?
- What can a disabled account still have cached or active, and what did the offboarding test actually show?
- Why do share permissions, NTFS permissions and the user's current token all matter?
- Why is an offline bridge with a persistence snippet not proof of a tested reboot or full isolation under every future change?
- What exactly was restored, what was never tested, and what did AI do versus what did Derek do?

A concise explanation with honest limits is more credible than a broad list of tools. Completion of this project does not guarantee a job or qualify someone for unsupervised production changes.
