# Bonk IT Homelab

**Derek Hefner · Entry-level IT support / help desk / systems administration portfolio**

A personal lab for learning Windows administration and documenting support work: symptoms, investigation, safe changes, verification, and rollback. This is **not employment experience or a production Windows deployment**. Infrastructure preparation and documentation were AI-assisted; the Windows practice work has not been completed.

## What is real today?

Documentation updated: **November 17, 2026 (America/Chicago)**. The initial VM record is dated November 15; the on-demand gateway tests are dated November 17. These are evidence states, not progress estimates.

| State | Item | Evidence and limits |
| --- | --- | --- |
| **VERIFIED — pre-lab baseline** | Four-node Proxmox cluster, quorum present; 17 existing guests (12 LXC, 5 QEMU), 15 running at inspection | [Sanitized baseline](docs/homelab-baseline.md). Point-in-time setup observations, before the new lab VMs; not an uptime or backup-coverage claim. |
| **PROVISIONED — infrastructure only** | New isolated `vmbr50`; new VMs `300 / BL-DC1` and `301 / BL-CL1`, stopped, no Windows installation; new OS/EFI/TPM volumes on `Media10TB` | [Verified automated provisioning record](evidence/lab-provisioning.json). Firmware start/stop retests passed; no host IP or physical uplink on the lab bridge; one lab NIC per VM. Bridge persistence configuration exists, but a host-reboot test was **not** performed. |
| **VERIFIED — on-demand infrastructure** | CT `302 / bl-gw1` provides restricted routed internet access for activation/update windows; currently stopped, autostart off | [Gateway procedure](docs/gateway-egress.md) and [real Linux packet tests](evidence/gateway-packet-tests.json). DNS/HTTPS worked; direct private-address traffic and synthetic broadcast leakage were blocked; firewall-failure and container-reboot tests passed. No Windows activation transaction was tested. |
| **PENDING** | Registered Microsoft evaluation media, license acceptance, installation, Windows configuration and activation | No Windows, AD DS, DNS, DHCP, domain join, or GPO results are claimed. Training remains offline unless the on-demand gateway and a temporary client route are deliberately enabled. |
| **NOT COMPLETED** | All 12 [practice tickets](exercises/practice-tickets.md) | No completed Windows tickets or runtime screenshots. [Evidence manifest](docs/evidence/manifest.csv) starts empty. |
| **PLANNED** | File server `BL-FS1`, second DC `BL-DC2`, independent backups and isolated restore test | Not provisioned or tested. Each requires a separate approved design and verification. |
| **OPEN findings** | Stopped legacy Windows VM references missing install media; backup coverage and restore ability unproven | [Two audit findings](docs/audit-findings.md). Observations, **not resolved tickets**. |

**PROVISIONED is not INSTALLED or LEARNED.** The baseline count excludes the two new lab VMs. Final read-back places the new disks on `Media10TB`; the initial thin-pool warning and flagged driver-media attachment were handled during **automated** setup, not Derek's practice work. This does not establish overall storage health or Windows readiness.

## Intended lab

![Design of the isolated Windows lab, not a runtime screenshot](docs/assets/architecture.svg)

[Architecture and Mermaid source](docs/architecture.md) · [Windows setup runbook](docs/windows-lab-runbook.md)

- One isolated subnet: `10.77.50.0/24`; AD forest `ad.bonklab.test`, NetBIOS `BONKLAB`.
- `BL-DC1`: `10.77.50.10`; AD DS + DNS + DHCP **for this small lab only**.
- `BL-CL1`: DHCP range `10.77.50.100–199`; DNS only `BL-DC1`; no gateway during offline training. Gateway `.1` is used only for controlled maintenance windows.
- The diagram is a **design artifact**, not proof that Windows roles work. No lab DC/DHCP interface is to be connected to the household LAN.

## Read the portfolio

| If you want to see… | Start here |
| --- | --- |
| What was actually observed, and what was not | [Baseline](docs/homelab-baseline.md) and [open audit findings](docs/audit-findings.md) |
| Installation order and safety/verification gates | [Windows lab runbook](docs/windows-lab-runbook.md) |
| Restricted activation/update connectivity and its actual limits | [On-demand gateway](docs/gateway-egress.md) |
| A manageable proposed learning pace | [Six-week plan: 5–7 hours/week](docs/six-week-plan.md) — a proposal, not a commitment |
| Practical support scenarios | [12 uncompleted practice tickets](exercises/practice-tickets.md) |
| How work will be recorded | [Troubleshooting template](docs/troubleshooting-template.md) and [evidence rules](docs/evidence/README.md) |
| Read-only automation sample and its actual test limits | [Scripts documentation](scripts/README.md) — cross-platform checks do not prove Windows administration |
| Attribution and honest interview/resume language | [AI assistance](docs/ai-assistance.md) and [conditional resume drafts](docs/resume-drafts.md) |
| Primary technical references | [Microsoft and Proxmox sources](docs/sources.md) |

## What will count as completed work?

A ticket needs a real execution date, the operator's name, a before/after observation, a scoped change record, acceptance evidence, and rollback or cleanup verification. Derek must perform or explicitly verify and explain the work before it is presented as his demonstrated skill. Until then, examples and expected outcomes remain **instructions**, not results.

Only synthetic lab identities and redacted evidence belong here. No credentials, registration details, personal email addresses, production IPs, public service hostnames, MAC addresses, raw inventory dumps, or unreviewed log exports. No public RDP, disabled firewalls, unauthenticated remoting, activation bypasses, or production identities are part of this project.
