# Open audit findings

[Portfolio](../README.md) · [Baseline and limitations](homelab-baseline.md)

Two real observations from the pre-lab setup inventory. Recorded November 15, 2026 (America/Chicago); original precise observation timestamps are not retained in the sanitized summary. **Neither finding has been remediated or closed.** These are infrastructure observations, not simulated help-desk tickets or proof of an outage.

## AUD-001 — Legacy Windows VM references unavailable installation media

- **Status:** OPEN — no configuration change or boot test authorized.
- **Observed:** Existing Windows VM `105` is stopped. Its configuration points to `windows11.iso`, which was missing at inspection.
- **Evidence:** Supervising agent's read-only configuration/storage observation, summarized in the [baseline](homelab-baseline.md). No raw VM configuration or invented screenshot is included.
- **Impact:** A future installation/recovery or optical boot could fail to access that media. This alone does **not** establish that the VM's installed system disk is broken or that its last boot failed.
- **Unknowns:** Whether the reference is still needed; installed-disk bootability; which evaluation/license and exact media are appropriate.
- **Proposed next step, not performed:** Ask the owner whether to retain/replace/detach that optical media reference. Verify the intended official ISO and its terms before an authorized change. Do not reuse or modify this legacy VM for the new lab.
- **Acceptance for closure:** Owner-approved disposition, exact target configuration read back, and an agreed safe boot/recovery check if needed. A new lab VM does not resolve this finding.
- **Rollback requirement:** Preserve the original configuration privately before an approved change; restore only the changed optical-media setting if the check fails. No speculative disk or boot-order repair.

## AUD-002 — Backup coverage and restore capability are not proven

- **Status:** OPEN — coverage reconciliation and recovery test not performed.
- **Observed:** Scheduled Proxmox backup jobs explicitly name selected guests. The inspection did not establish coverage of the complete guest inventory or a successful restore.
- **Evidence:** Supervising agent's read-only schedule observation, summarized in the [baseline](homelab-baseline.md). Job configuration is not recovery evidence.
- **Impact:** An unprotected or unrecoverable workload could be discovered only after data loss. This is a risk/verification gap, **not** a claim that every backup is absent or failing.
- **Unknowns:** All included/excluded guests and reasons, last successful backup per guest, retention, off-host separation, consistency, protection of backup credentials, and a demonstrated restore.
- **Proposed next step, not performed:** Reconcile inventory to jobs and successful task history; obtain an owner-approved backup/recovery design. Record intentional exclusions. Approve a separate isolated restore target and storage budget before testing.
- **Acceptance for closure:** Documented coverage/exclusions, successful retrievable backup artifacts, and a verified restore with measured recovery time/data loss. A passing job, storage snapshot, second DC, or checksum alone is insufficient.
- **Rollback requirement:** Keep the original guest untouched. Restore into a new identity/configuration with NIC disconnected before first boot; a restored DC must remain isolated from the original domain and household LAN. Destroy the test copy only after review and explicit approval.

[Practice ticket 12](../exercises/practice-tickets.md#12-backup-restore-and-final-explain-back) is a future lab exercise. Completing it would demonstrate recovery of that lab target only; it would not automatically close inventory-wide backup coverage. Consult [official backup and AD recovery guidance](sources.md#backup-and-restore) before any recovery work.
