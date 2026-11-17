# Proposed six-week learning plan

[Portfolio](../README.md) · [12 practice tickets](../exercises/practice-tickets.md)

**Proposed pace: 5–7 active hours per week.** This is not Derek's commitment, a completion record, a certification syllabus, or a promise of employment. All Windows work is currently pending. Skip no safety/license gate to fit a calendar; a blocked week can simply extend the plan.

Use a short read → hands-on practice → evidence/review → explain-back cycle. Spend optional time repeating a task without AI prompts, not adding infrastructure prematurely. Record actual time separately; these estimates are not logged hours.

| Week | Proposed focus | Practical work and exit evidence | Stop or extend if… |
| --- | --- | --- | --- |
| **1** | Safe setup and Windows basics | Read the baseline/design and license requirements. Complete supported media/activation planning. Follow runbook sections 0–3: install DC1, first login, rename/reboot, static IP with no gateway. Capture only redacted non-secret build/network evidence. Explain VM vs host, address vs DNS vs gateway. | Media/registration/terms, supported OOBE/connectivity, hardware checks, console access, or capacity are unresolved. Do not start a short evaluation clock without a viable plan. |
| **2** | AD DS, DNS, DHCP and domain join | Runbook sections 4–9. Work on tickets **5, 6, 7**: authorization/binding/scope, A/PTR, join/time. Record actual service, lease, DNS/SRV, membership and secure-channel checks; distinguish offline limits. | Roles or prerequisites fail. One working ping or a cached sign-in is not acceptance. |
| **3** | Help-desk identity lifecycle | Tickets **1, 2, 3**: onboarding, offboarding, lockout vs disabled. Use standard synthetic users; isolate the lockout policy to a sacrificial account/group. Repeat and write a concise user-facing closeout plus administrator notes. | Only a privileged account works, test-specific lockout policy is not scoped, or verification relies on an old/cached session. |
| **4** | Troubleshooting and policy evidence | Tickets **4, 9, 11**: wrong DNS server, OU/GPO/gpresult, event-log timeline. Follow the template, change one variable at a time, restore the baseline, and explain why each check discriminates between causes. | A change would affect production, the whole domain unnecessarily, or credential-bearing logs cannot be safely handled. |
| **5** | Automation and access design | Ticket **10**: run/review the read-only CSV validator with synthetic input, negative cases and reports; record actual Windows/PowerShell version. Begin ticket **8**'s group/access design. Only do NTFS/SMB tests after an independently approved FS1 exists. | FS1 is not provisioned, Windows execution-policy controls require review, or output differs from the documented sample. Mark NTFS work blocked, not completed. |
| **6** | Recoverability and interview explanation | Ticket **12**: independently stored backup, approved isolated restore target, measured recovery checks and final explain-back. Review each ticket's evidence/rollback and accurately update status. Select only performed/verified tasks for resume drafts. | Backup destination/restore capacity/AD recovery method/DSRM handling/isolation are not approved. An explain-back alone does not complete a restore exercise. |

## Review questions

- Can I find the issue from the symptom rather than memorizing a fix?
- Can I explain why a DNS lookup, DHCP lease, sign-in, secure channel and policy result prove different things?
- Can I distinguish denied permission from a stale logon token, lockout from disabled state, and a snapshot from an independent backup?
- Can I show before/after evidence, state the operator/assistance honestly, and reverse my exact change?
- Can I say what I did **not** test, including Windows 5.1 runtime, host reboot, external NTP, replication, and production recovery where applicable?

## Out of this schedule's automatic scope

No implied authorization to build FS1, DC2, additional gateways, new backup storage, additional clients, or public services. The separately authorized [on-demand gateway CT 302](gateway-egress.md) is verified but stopped; no Windows activation or client maintenance configuration has been executed. The two current VM shells do not make other prerequisites exist. If an expansion is not approved, produce the design/blocked note and continue permitted learning; do not substitute a DC file share, a household-LAN NIC, or a pretend restore.

Completion is evidence-based per ticket, not “week six reached.” Keep [the manifest](evidence/manifest.csv) and README truthful after Derek performs and verifies work.
