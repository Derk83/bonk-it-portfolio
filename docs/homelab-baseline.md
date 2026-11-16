# Sanitized homelab baseline

[Portfolio](../README.md) · [Open findings](audit-findings.md)

## Observation boundary

This is a summary of **verified read-only observations supplied by the supervising project-setup agent**, accepted for this portfolio on November 15, 2026 (America/Chicago). It is not a claim that Derek independently ran every inspection command. Raw private inventories and credential-bearing configuration are deliberately excluded. The precise original measurement timestamp is not retained in this sanitized summary.

The following inventory is **before** creation of `BL-DC1` and `BL-CL1`. Do not add them to these historical totals or describe these numbers as a continuously monitored current state.

| Observation | Verified baseline | What it does not prove |
| --- | --- | --- |
| Cluster | Four Proxmox nodes, aliases `pve01`–`pve04`; quorum present at inspection | Continuous availability, failover/HA testing, or uniform hardware |
| Existing guests | 17 total: 12 LXC containers and 5 QEMU VMs | Seventeen Windows systems, enterprise scale, or full patch compliance |
| Running state | 15 guests running at inspection | Application health, uptime, or successful guest boot for stopped guests |
| `pve01` memory | Approximately 31.1 GiB usable RAM; approximately 20 GiB `MemAvailable` at measurement | Reserved capacity or a guarantee under simultaneous workloads |
| `pve01` local thin storage | Approximately 232 GiB available at baseline measurement | Enough committed physical space for every thin-provisioned virtual disk |
| Legacy Windows VM | Existing VM `105` stopped; its configuration references missing `windows11.iso` | That its installed disk cannot boot; this was not boot-tested |
| Backup scheduling | Jobs explicitly select particular guests | Complete inventory coverage, recent successful recovery points, application consistency, retention, or a tested restore |

Values are approximate observations, not a purchase recommendation or performance benchmark. Existing service names, actual network addresses, MACs, and raw per-guest details are intentionally absent.

## Repeatable read-only method

These are **recheck instructions**, not a fabricated transcript of the prior inspection. Run only with authorized read-only access on the appropriate Proxmox node/API; this repository does not require host credentials.

| Question | Example authorized check | Record only |
| --- | --- | --- |
| Is the cluster quorate? | `pvecm status` | Node count, quorate state, observation time |
| How many guests and running states? | `pvesh get /cluster/resources --type vm --output-format json` | Aggregated type/state counts; do not publish the raw response |
| What is memory headroom? | `free -b` on `pve01` | Usable total and `MemAvailable`, converted to GiB with the calculation recorded |
| What is storage status? | `pvesm status` and authorized thin-pool allocation review | Generalized physical utilization and any over-allocation warning; no mount credentials |
| Is a media reference valid? | Review `qm config 105`, then inspect the referenced storage volume without starting the guest | The mismatch, not the full VM configuration |
| What do backup jobs cover? | Authorized review of Datacenter → Backup and task history | Included/excluded guest counts, last success, retention, restore-test status |

Reconcile duplicate guest entries by unique VMID; distinguish configured guests from running guests. Save the exact time and time zone with any new observation. Keep source output private, then manually review the sanitized aggregation. A scheduled job and a successful job are different facts.

## New lab handoff — separate from the baseline

The [sanitized provisioning record](../evidence/lab-provisioning.json), read during documentation preparation, reports final automated verification at **2026-11-15 23:46:34 CST**. The offline bridge is active with no host addresses or physical uplinks; its persistence snippet is present. **Host reboot persistence was not tested.**

Both new VM shells are stopped with autostart disabled; each has 2 vCPU, 4 GiB RAM, an 80 GiB SATA OS disk, UEFI and TPM 2.0. All new OS/EFI/TPM volumes are on **`Media10TB`**. Firmware start/stop retests completed with task status `OK`; this is not a Windows boot test. The supervising agent also reports all 17 preexisting guest configuration hashes unchanged.

During automated provisioning, an initial thin-pool virtual-allocation warning prompted moving only the new blank volumes to `Media10TB` and deleting their source volumes. A flagged existing VirtIO driver ISO was detached only from the new VMs; their SATA/e1000 layout does not need that installer for initial setup, and the guest agent remains disabled pending a vetted installation. Final startup retests had no warnings. Only the new lab allocations were moved; this does not assert that preexisting thin-pool overcommit was eliminated. These are resolved **automated provisioning issues**, not tickets personally completed by Derek, proof of overall storage health, or changes to VM `105` or shared media.

Windows media, installation, activation, AD DS, DNS, DHCP, policy, backup, and recovery remain pending. Neither new VM is a usable Windows workstation/server yet. The two authentic pre-lab observations remain [OPEN findings](audit-findings.md).
