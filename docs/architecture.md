# Isolated Windows lab — target design

[Portfolio](../README.md) · [Install runbook](windows-lab-runbook.md)

**Design, not a screenshot or a successful Windows deployment.** The lab bridge and two stopped VM shells are provisioned. A restricted on-demand gateway was subsequently verified and left stopped. Windows and every Windows role below remain pending. The [VM provisioning record](../evidence/lab-provisioning.json) and [gateway packet tests](../evidence/gateway-packet-tests.json) take precedence over this design for actual results.

![Accessible architecture illustration](assets/architecture.svg)

```mermaid
flowchart TB
    ADMIN["Administrator via existing Proxmox console\nNo new RDP exposure"]
    HOST["pve01 · existing four-node cluster context\nNew lab resources only; existing guests unchanged"]
    BRIDGE["vmbr50 · isolated Layer-2 bridge\nNo host IP · no physical uplink · offline normally"]
    DC["300 · BL-DC1 · Windows pending\n10.77.50.10/24 · target AD DS + DNS + DHCP\n2 vCPU · 4 GiB · 80 GiB SATA"]
    CL["301 · BL-CL1 · Windows pending\nDHCP target .100–.199 · DNS .10 only\n2 vCPU · 4 GiB · 80 GiB SATA"]
    FS["BL-FS1 · FUTURE ONLY\nFile shares / NTFS · not provisioned"]
    DC2["BL-DC2 · FUTURE ONLY\nSecond DC · not provisioned"]
    EGRESS["302 · bl-gw1 · VERIFIED, STOPPED\n10.77.50.1 · routed web/DNS/NTP policy\nOn-demand maintenance, no public inbound forwarding"]
    ADMIN -. "management console, not lab routing" .-> HOST
    HOST --- BRIDGE
    BRIDGE --- DC
    BRIDGE --- CL
    BRIDGE -. "temporary routed maintenance only" .-> EGRESS
    classDef future fill:#f1f5f9,stroke:#64748b,stroke-dasharray:5 5,color:#334155;
    class FS,DC2 future;
```

Dashed management access does not make the Proxmox host a router. Gateway CT 302 has separate routed WAN and lab interfaces; it is not a Layer-2 bridge and is stopped outside maintenance. Future Windows boxes are deliberately unconnected: FS1 and DC2 are not provisioned.

## Addressing and roles

| Component | Target | Current evidence state |
| --- | --- | --- |
| Isolated subnet | `10.77.50.0/24` | Design; no Windows addresses configured |
| DC/DNS/DHCP | `BL-DC1`, static `10.77.50.10/24` | VM shell provisioned; roles pending |
| Client | `BL-CL1`, DHCP `10.77.50.100–10.77.50.199` | VM shell provisioned; OS pending |
| AD forest / DNS zone | `ad.bonklab.test` | Planned private test namespace, not a public website |
| NetBIOS domain | `BONKLAB` | Planned |
| Reverse lookup zone | `50.77.10.in-addr.arpa` | Planned |
| DNS clients | `10.77.50.10` only; no household/public alternate | Planned; verify IPv4 and any IPv6 resolver state |
| DHCP options | 006 DNS = `.10`; 015 suffix = `ad.bonklab.test`; **003 router absent** | Planned; inspect server and scope options |
| Default gateway / egress | **None in offline training**; `.1` only during a controlled maintenance window | [CT 302 verified](gateway-egress.md), currently stopped; no Windows route or activation configured yet |
| FS1 / DC2 | No allocated runtime address in this phase | Not provisioned; approve resources and addresses separately |

The [read-back record](../evidence/lab-provisioning.json) confirms stopped shells with autostart disabled (`onboot=0`), UEFI and TPM 2.0, 2 vCPU / 4 GiB / 80 GiB SATA each, with one lab NIC per VM. New OS/EFI/TPM volumes are on **`Media10TB`**. Firmware start/stop retests passed; Windows compatibility, installation and Secure Boot behavior remain installation-time checks. Bridge runtime isolation and persistence configuration are verified; **a host-reboot persistence test was not performed**.

## Boundaries that must stay true

1. **Lab traffic stays isolated.** Never attach the DC/DHCP NIC to the household LAN, add a second DC NIC for convenience, or bridge the two networks. DHCP broadcasts must have no household-LAN path.
2. **Console management is separate.** Use existing authorized Proxmox access and the VM console. No new public ports or unauthenticated PowerShell remoting. Keep Windows firewalls enabled.
3. **Only test data.** Use synthetic users and unique lab passwords stored outside this repository. No production domain join, personal document shares, or production identities.
4. **One DC is a learning compromise.** Putting AD DS, DNS, and DHCP on one server reduces beginner resource needs; it is not a resilient production architecture. Do not use a DC as a general file server to avoid the FS1 prerequisite.
5. **Offline does not satisfy licensing or servicing.** Microsoft registration, activation, OOBE, and updates can require internet/account access. See [the media/egress gate](windows-lab-runbook.md#1-media-licensing-and-internet-gate).
6. **Maintenance egress is deliberate, not permanent.** [CT 302](gateway-egress.md) has passed routed Linux DNS/HTTPS, direct private-destination blocking, synthetic broadcast containment, fail-closed, and container-reboot tests. Keep it stopped outside approved windows; no router is advertised by the offline training DHCP design. The Windows machines retain one isolated NIC. Publicly published services may remain reachable through allowed web traffic; this is not a malware sandbox or proof of Windows activation.

Sources: [evaluation and hardware requirements](sources.md#evaluations-and-installation), [AD/DNS/DHCP references](sources.md#identity-and-network).
