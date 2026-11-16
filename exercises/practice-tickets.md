# Twelve Windows support practice tickets

[Portfolio](../README.md) · [Installation runbook](../docs/windows-lab-runbook.md) · [Ticket template](../docs/troubleshooting-template.md)

**Every ticket below is NOT COMPLETED.** These are proposed lab scenarios and expected acceptance criteria, not resolved incidents. Windows is not installed. Record actual results in a separate report using the template; do not overwrite these expected outcomes with invented “PASS” text. Use the [evidence workflow](../docs/evidence/README.md) and [manifest](../docs/evidence/manifest.csv).

Only the isolated lab and synthetic identities are permitted. Do not induce faults on a household/production network, use real employee data, disable firewalls or weaken authentication. Complete the runbook prerequisites first; ticket 7 can supply the initial domain-join attempt. A blocked prerequisite is a valid report, but not a completed ticket.

## 1. Onboard a synthetic standard user

**Status: NOT COMPLETED.**

- **Symptoms/request:** “A new trainee needs a standard domain account and the approved training group.” This is a fictional request, not a real employee onboarding.
- **Learning goal:** Translate an approved request into an OU, unique account, minimum group membership and verified first sign-in.
- **Prerequisites:** Working AD/DNS, joined CL1, standard-user OU and group; privileged lab account only for administration.
- **Safe setup:** Use synthetic **Jordan Example / `lab.jordan`**, not the runbook's baseline Alex account. Confirm the name is unused. Record the intended `LabUsers` OU and approved `GG-IT-Trainees` membership. Create it in ADUC, enter a unique temporary password privately, require change at next logon, and enable the account. Do not grant Domain Admin/local administrator or put a password in CSV notes.
- **Acceptance evidence:** ADUC or filtered `Get-ADUser`/group evidence shows the correct OU, enabled state and approved membership. A **fresh** `BONKLAB\lab.jordan` sign-in on CL1 reaches the desktop, requires the password change, and is a standard session. Capture results only after credential prompts close; record who performed the actions.
- **Rollback/cleanup:** After dependent ticket 2, disable the disposable account and remove only added test memberships; keep a disabled object until the lab retention decision. If deleting is approved, verify no share/GPO/access dependency before removing it. Preserve the baseline Alex/admin accounts.

## 2. Offboard a lab user without claiming total session revocation

**Status: NOT COMPLETED.**

- **Symptoms/request:** “The trainee has left; prevent new domain sign-ins and remove approved lab access.”
- **Learning goal:** Disable rather than immediately destroy an identity; understand new authentication versus cached logons, existing sessions and access tokens.
- **Prerequisites:** Ticket 1 actually performed; Jordan account and current memberships documented; DC reachable from CL1. No cloud/email system is provisioned here.
- **Safe setup:** Record Jordan's original enabled state and **lab-only** memberships. Disable `lab.jordan` in ADUC (or `Disable-ADAccount -Identity 'lab.jordan'` on DC1). Remove the approved test-group memberships, not the primary group. Sign out the existing test-user session on CL1 through its console.
- **Acceptance evidence:** Filtered AD state shows disabled and removed lab memberships. A fresh **online** domain sign-in is refused; preserve the real sanitized error, not an expected-output mockup. Explain that disabling an account alone does not instantly terminate all existing sessions, revoke all tickets, erase cached sign-ins or implement Microsoft 365 offboarding.
- **Rollback/cleanup:** If approved for repeat practice, re-enable only this account, restore the recorded test memberships, and verify a fresh sign-in. Otherwise leave it disabled with a documented retention decision. Do not delete the profile, erase data or reset unrelated passwords.

## 3. Distinguish locked out from disabled

**Status: NOT COMPLETED.**

- **Symptoms/request:** “A test user cannot sign in; is the account locked, disabled, expired, or using the wrong password?”
- **Learning goal:** Inspect identity state before choosing unlock, enable or password reset.
- **Prerequisites:** Healthy DC/client, approved sacrificial user `lab.locktest`, and a **test-specific** fine-grained password policy. Never test with the administrator or edit Default Domain Policy for this exercise.
- **Safe setup:** In AD Administrative Center (`dsac.exe`), domain → **System → Password Settings Container → New → Password Settings**. Create an approved temporary policy applied only to a dedicated **global security group** containing `lab.locktest`; retain normal password quality and use an explicit precedence. A lab example is three failed attempts, 15-minute lockout and 15-minute observation window. Verify the resultant policy before attempting failures. If that narrow policy is not approved/configured, the lockout portion is **blocked**.
- **Acceptance evidence:** Induce only the minimum failures against the sacrificial account from CL1, then inspect `Get-ADUser 'lab.locktest' -Properties Enabled,LockedOut,PasswordExpired` and `Get-ADUserResultantPasswordPolicy 'lab.locktest'`. Separately test a disabled state, not both faults at once. Show that unlock (`Unlock-ADAccount`) does not enable a disabled account, and enable does not substitute for diagnosing lockout. Verify fresh correct-password sign-in after the appropriate fix; capture no passwords.
- **Rollback/cleanup:** Unlock/re-enable only the test account as appropriate, remove its temporary policy/group assignment, verify the original resultant policy, then disable or retain the account per the lab decision. Leave all administrator and domain-wide policies untouched.

## 4. Diagnose a client using the wrong DNS server

**Status: NOT COMPLETED.**

- **Symptoms:** “The server is reachable by address, but domain names or domain discovery fail.” Simulated fault on CL1 only.
- **Learning goal:** Separate IP connectivity from resolver selection and AD locator records.
- **Prerequisites:** Working baseline DNS and CL1 console access. Record CL1's existing DHCP/DNS settings before changing anything.
- **Safe setup:** Confirm an unused address **inside the lab**, for example `10.77.50.254`, is not allocated to a device/gateway. Temporarily set only CL1's DNS to that confirmed unused lab address using adapter IPv4 properties. Do not change DC1, global DHCP options, the household resolver, or firewall settings.
- **Acceptance evidence:** Show actual resolver configuration and failed default-resolution/domain-discovery behavior. Compare `Resolve-DnsName 'BL-DC1.ad.bonklab.test'` with the same query using `-Server '10.77.50.10'`. Explain why the explicit correct-server query can succeed while the default query fails; a ping alone is insufficient. Restore automatic DNS via DHCP, renew if needed, inspect DNS settings, and verify default A/SRV resolution and domain discovery again.
- **Rollback/cleanup:** Restore the recorded automatic-DNS baseline, clear only CL1's resolver cache if needed (`Clear-DnsClientCache`), recheck its current resolver and lease. Verify the intentionally wrong resolver is gone. No public/household alternate DNS and no default gateway are added.

## 5. Diagnose DHCP lease renewal scope and binding

**Status: NOT COMPLETED.**

- **Symptoms:** “The client cannot renew an expected lab lease.”
- **Learning goal:** Distinguish service state, AD authorization, interface binding, scope activation, available leases and options.
- **Prerequisites:** Healthy AD/DNS, static DC address, approved active scope, one isolated NIC per VM, no other lab DHCP service. Use VM consoles because releasing a lease breaks network access.
- **Safe setup:** Record scope/binding/options first. To create one reversible fault, briefly deactivate **only the lab scope**, then release/renew **only CL1** with `ipconfig /release` and `ipconfig /renew` from its console. Do not exhaust a pool, change the subnet, stop unrelated services or disconnect the DC. Reactivate promptly after observation.
- **Acceptance evidence:** Inspect `Get-Service DHCPServer`, `Get-DhcpServerInDC`, `Get-DhcpServerv4Binding`, `Get-DhcpServerv4Scope`, lease availability and server/scope options; identify the inactive scope rather than guessing. After reactivation and renewal, show CL1 leased `.100–.199`, DHCP server/DC `.10`, DNS only `.10`, suffix `ad.bonklab.test`, and **no default gateway/router option**. Use redacted client and server-side lease evidence; MACs/client IDs stay private.
- **Rollback/cleanup:** Restore the captured scope activation/binding/options and obtain a valid fresh lease. Verify no temporary router/DNS options or changed ranges remain. Do not clear the whole lease database or bind DHCP to another interface.

## 6. Create and correct an A-PTR record pair

**Status: NOT COMPLETED.**

- **Symptoms:** “Forward lookup of a lab test name works, but reverse lookup is absent or wrong.”
- **Learning goal:** Treat A and PTR records as separate data, and understand reverse-zone naming without confusing DNS with service availability.
- **Prerequisites:** Forward zone `ad.bonklab.test`, reverse zone `50.77.10.in-addr.arpa`, administrator access to DNS Manager, confirmed unused test address `10.77.50.30` outside the DHCP range.
- **Safe setup:** Create **only** disposable `bl-recordtest.ad.bonklab.test` → `10.77.50.30` in DNS Manager. Leave its PTR absent initially, or create a deliberately wrong PTR for this test record only. The address represents a DNS exercise, not a provisioned service. Never modify DC/SRV records or an active client's lease address to simulate the problem.
- **Acceptance evidence:** On CL1 query both the name and address against `.10` with `Resolve-DnsName`; capture the actual mismatch. Correct only host `30` in the reverse zone so it points to the test FQDN. Repeat both lookups, explain the reversed-octet zone, and state that successful resolution does **not** prove a host/service exists or responds.
- **Rollback/cleanup:** Remove the disposable A and PTR, clear CL1's cached responses if necessary, and verify the test records are absent while DC A/PTR/SRV queries still work. Do not remove a zone or “clean up” unrelated records.

## 7. Domain join and time prerequisites

**Status: NOT COMPLETED.**

- **Symptoms/request:** “Join the new client safely; investigate if the domain cannot be found or authentication fails.”
- **Learning goal:** Verify edition, name, OU, DNS/SRV, time and join permissions before changing trust settings.
- **Prerequisites:** Supported Enterprise client installed, actual lab lease and DC-only DNS, closely aligned clocks, existing `LabComputers` OU, named lab join administrator. Use the runbook's **initial join**; do not unjoin a working client just for a screenshot.
- **Safe setup:** Capture the client's starting workgroup state and intended unique name. Follow runbook sections 7–9. Compare console date/time/zone and `w32tm` status/offset without deliberately skewing DC1. Use the secure credential prompt. If already joined with no recorded join evidence, perform read-only checks and leave the join-performance portion unverified until a separately approved disposable/rebuilt client is available.
- **Acceptance evidence:** Record the real join/restart and fresh domain sign-in; show `PartOfDomain`, correct OU/computer object, `nltest /dsgetdc:ad.bonklab.test`, DNS/SRV answers and `Test-ComputerSecureChannel`. Record time source/offset honestly: an offline free-running DC is not verified external NTP. If an error occurs, inspect the relevant local NetSetup/event details privately and document the exact cause; do not disable account-reuse hardening.
- **Rollback/cleanup:** For a failed fresh join, retain local console access and record the original workgroup/OU state. Any unjoin/rebuild or removal of a stale **lab-only** computer object requires approval and a known local-admin login; never delete arbitrary objects. For a successful baseline join, keep it joined and remove only temporary evidence/test configuration.

## 8. AD groups and NTFS share access on future FS1

**Status: NOT COMPLETED — FS1 prerequisite is NOT provisioned.**

- **Symptoms/request:** “One trainee should edit a departmental test share; another should not.”
- **Learning goal:** Apply Accounts → Global group → Domain Local group → Permissions, and distinguish SMB permissions, NTFS permissions and stale logon tokens.
- **Prerequisites:** A separately approved, installed, domain-joined **BL-FS1**, a dedicated disposable test folder/share, two standard synthetic accounts and a saved original ACL. **Do not put the share on the DC as a shortcut.**
- **Safe setup:** Plan `GG-Finance-Users` nested into `DL-FS1-Finance-RW`. Add only the approved test user to the global group. On FS1, grant the domain-local group the intended share/NTFS rights (for example share Change plus NTFS Modify on the test folder), preserving necessary local administrator/SYSTEM access. Scope inheritance deliberately to that folder; no Everyone Full Control, broad deny, or volume-wide ACL edit.
- **Acceptance evidence:** Show group nesting and both permission layers. In **fresh standard-user sessions** on CL1, verify the approved user can create/read/edit/delete a synthetic test file in `\\BL-FS1\FinanceLab`, and the out-of-group control user cannot access it. Record actual error/result and token refresh; membership alone is insufficient. Do not use an administrator session for either access test.
- **Rollback/cleanup:** Remove the test file/share or restore only the captured test-folder ACL, then remove the exact added nesting/membership and verify access returns to baseline after new sessions. Delete disposable empty groups only if no other lab dependency exists. A group-design diagram alone does not complete this ticket.

## 9. Verify user-OU Group Policy with gpresult

**Status: NOT COMPLETED.**

- **Symptoms:** “The training restriction is configured, but the intended user's Settings still opens.”
- **Learning goal:** Trace setting → GPO → correct link/OU/security scope → current user → actual client result.
- **Prerequisites:** Joined client, standard test user in `LabUsers`, GPMC installed. Capture the original lab GPO/link state. Default domain/DC policies are out of scope.
- **Safe setup:** Follow runbook section 10's reversible **Prohibit access to Control Panel and PC settings** user setting. For a controlled non-application case, disable only this disposable GPO's link before refresh, then diagnose and enable that link; do not apply the policy domain-wide or restrict administrators. Keep the user in the known test OU.
- **Acceptance evidence:** As the affected standard user, compare the observed Settings/Control Panel result and `gpresult /scope user /r` before/after. On DC1 show the GPO setting and correct **LabUsers** link; confirm no other policy explains the change. Explain why running gpresult as another administrator or linking a user policy only to a computer OU can mislead. Raw HTML reports stay private until redacted.
- **Rollback/cleanup:** Set the disposable setting to Not Configured, refresh the affected user's policy and sign out/in; verify normal access. Restore the prior link state or unlink/delete only the disposable GPO after approval. Record actual reversal, not merely clicking “Not Configured.”

## 10. Validate a CSV and produce a read-only report

**Status: NOT COMPLETED by Derek.** The existing sample has automated cross-platform checks; that is not this hands-on ticket.

- **Symptoms/request:** “Review a batch onboarding request without creating bad or duplicate accounts.”
- **Learning goal:** Explain input contracts, fail-fast validation, case-insensitive duplicates, errors/exit status and safe reporting before AD writes exist.
- **Prerequisites:** Read [the script documentation](../scripts/README.md), [validator](../scripts/Test-OnboardingCsv.ps1), [synthetic sample](../examples/onboarding.csv) and current test limitations. Use only local synthetic data; no AD connectivity, credentials or account-creation operation is needed.
- **Safe setup:** From the repository root in a permitted PowerShell session, run `.\scripts\Test-OnboardingCsv.ps1 -Path .\examples\onboarding.csv`. Keep separate private synthetic variants for a missing column, blank required value, invalid username, mixed-case duplicate and unapproved department. Do not replace the checked-in sample or add a password column. If Windows blocks execution, inspect policy/signature requirements and seek approval; no execution-policy bypass.
- **Acceptance evidence:** Record actual OS/shell version and each input/result. Explain the required `SamAccountName, GivenName, Surname, Department` fields, conservative username rules, duplicate handling, allowlist and first-error behavior. Produce a small manually reviewed CSV/report with `Case,Expected,Observed,Result`; use `Export-Csv -NoTypeInformation` if composing it in PowerShell. The validator itself prints a summary/errors, **does not export a report or create/check AD accounts**. Counts/messages in the report must come from the real run, not copied expected output.
- **Rollback/cleanup:** Remove only the disposable local test copies/reports after review or retain sanitized evidence with a real manifest entry. Directory state must remain unchanged. Linux PowerShell 7.7 parser/runtime checks do not establish Windows PowerShell 5.1 runtime compatibility; if not actually run on Windows, say so.

## 11. Build a Windows event-log timeline

**Status: NOT COMPLETED.**

- **Symptoms:** “A client action failed; show the relevant evidence rather than guessing from the error text.”
- **Learning goal:** Filter by device/log/time/provider/ID, correlate events and distinguish an event from proof of root cause.
- **Prerequisites:** Windows installed; an authorized lab action with a recorded timestamp and timezone; permission to read the relevant logs. Security logs may require elevated access and appropriate auditing.
- **Safe setup:** Use an ordinary approved CL1 restart or a single test-user authentication/policy action from another ticket. Note the exact time first. In Event Viewer (`eventvwr.msc`), inspect Windows Logs → System/Application and, where relevant, Applications and Services Logs → Microsoft → Windows → GroupPolicy → Operational. Inspect Security only with appropriate privileges. No log clearing, bulk failed sign-ins, or domain-wide audit-policy change to make a preferred event appear.
- **Acceptance evidence:** Build a short timeline from **actual** events with time/zone, lab alias, log, provider, ID, severity, relevant sanitized fields and interpretation. A local example filter is `Get-WinEvent -FilterHashtable @{LogName='System'; StartTime=(Get-Date).AddHours(-1)} -MaxEvents 20`; select only necessary fields for evidence. Explain absent events, auditing/permissions or mismatched time zones as limitations rather than inventing an ID or causal claim. Correlate a symptom/action to at least one real relevant event and explain what it does and does not prove.
- **Rollback/cleanup:** Reverse only the original approved lab action if required. Preserve original logs; discard/redact private exports, not the event history. Do not commit `.evtx`, raw log files or unreviewed messages containing users, paths, identifiers or production details.

## 12. Backup restore and final explain-back

**Status: NOT COMPLETED — independent backup and isolated restore prerequisites are NOT provisioned/tested.**

- **Symptoms/request:** “Prove that this lab can recover from a trusted backup, then explain the result and its limits.”
- **Learning goal:** Separate scheduled job, successful artifact, independent backup, restore, application/AD verification, observed recovery time and data loss. A snapshot is not an independent backup; a second DC is not a backup either.
- **Prerequisites:** Owner-approved backup scope/method and protected storage in a separate failure domain; enough capacity and a new VMID for the restore; a **separate isolated restore network**, initially disconnected NICs, private DSRM/recovery credentials, and review of [Microsoft AD recovery and Proxmox guidance](../docs/sources.md#backup-and-restore). Neither current `vmbr50` with the original DC nor the household LAN is a safe place for a duplicate restored DC. No such restore target is currently created.
- **Safe setup:** Agree whether this tests a file, full VM or AD-aware full-server/System State recovery. Do not call a file/VM boot test a forest recovery. For an AD-aware exercise, create a disposable disabled `lab.restoremark` account and record a non-secret marker property before backup. Perform the **approved documented** backup, record its artifact/time and consistency method privately, then change only the marker property on the original lab after backup. No deletion/corruption of the original DC is needed. A storage-only snapshot or copy living only with the source's disks does not satisfy independent recovery.
- **Restore procedure gate:** Review the exact supported recovery method for the installed Windows build before proceeding; this is not permission to improvise DSRM/authoritative SYSVOL edits. Restore into a new target with NIC disconnected **before first boot**; confirm isolation, then use only the separate recovery network if needed. Never connect the duplicate to the original domain, advertise its DHCP there, overwrite the original VM, or treat a hypervisor snapshot rollback as the backup test.
- **Acceptance evidence:** Read-back of the backup artifact, actual restore log/result, restored Windows boot, and checks appropriate to the promised scope. For AD-aware scope, inspect AD/DNS, SYSVOL/NETLOGON, basic dcdiag and the pre-backup marker property on the isolated copy; document any authentication tests not done. Record actual elapsed recovery time and the known changes absent since the backup, without invented RTO/RPO numbers. Original lab configuration/services must remain intact. A checksum or green job alone is insufficient. Do not claim production recovery readiness.
- **Rollback/cleanup:** Keep the restored DC isolated/offline after validation. Remove the original's disposable marker only after review; destroy restored VM/network/temporary copies only with explicit approval. Retain the approved independent backup according to the chosen retention policy. Record cleanup and original-domain checks.
- **Final explain-back:** Derek explains the topology and missing gateway, DNS/AD dependency, DHCP options/binding, account states, permission/GPO checks, one real diagnostic path, backup versus snapshot, and what AI did. Show the actual artifacts and unresolved findings. If recovery remains blocked, the explain-back may be recorded separately, but **this ticket remains incomplete**.

## Completion rule

All twelve remain NOT COMPLETED until their own acceptance and cleanup evidence exists. A completed lab restore does not prove all preexisting guests are protected, so it does not automatically close [AUD-002](../docs/audit-findings.md#aud-002--backup-coverage-and-restore-capability-are-not-proven). Use honest BLOCKED / NOT TESTED notes rather than lowering the criteria or adding fabricated results.
