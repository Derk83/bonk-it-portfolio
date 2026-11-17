# On-demand activation and update gateway

[Portfolio](../README.md) · [Architecture](architecture.md) · [Windows runbook](windows-lab-runbook.md) · [Actual packet tests](../evidence/gateway-packet-tests.json)

## State and scope

**VERIFIED November 17, 2026:** dedicated unprivileged Debian container **302 / bl-gw1**, 1 vCPU, 1 GiB RAM, 8 GiB root disk on `Media10TB`. It has a routed WAN interface and a separate `vmbr50` lab interface at **`10.77.50.1/24`**. It is **not a bridge, does not serve DHCP, and is left stopped with autostart disabled**. The Windows VMs remain stopped and uninstalled. Their normal training design remains offline, with no router advertised by DHCP.

The owner authorized continuing technical setup. No existing guest configuration, Proxmox host route, kernel, package, router forwarding, or existing service was changed. Exact preexisting configuration hashes and host routes were checked after testing. A temporary Linux network-namespace probe was removed. This is automated infrastructure evidence, not a ticket Derek personally completed.

The gateway provides an approved **technical** path for installation activation and updates; Microsoft registration, license acceptance, Windows OOBE, actual Windows activation, and Windows networking remain unperformed. Do not assume a successful Linux HTTPS request proves a Windows activation transaction.

## Traffic policy

Only **forwarded lab-client traffic** is subject to this egress policy:

- IPv4 source must be the lab subnet. Direct private, link-local, carrier-grade NAT, documentation, multicast, and other configured special-use destinations are denied.
- Public TCP 80/443 is allowed for web/servicing. This is **not a Microsoft-domain-only allowlist**.
- UDP/TCP 53 is allowed only to reviewed external resolvers `9.9.9.9` and `149.112.112.112`.
- Public UDP 123 is permitted for NTP, but successful NTP synchronization has **not** been tested.
- Unsolicited inbound forwarding is default-deny. There is no inbound port-forward rule. Router input is default-deny except established traffic, its own WAN DHCP-client replies, and rate-limited ping from the lab.
- IPv6 is disabled on this appliance and explicitly denied by its forwarding rules. Do **not** disable IPv6 or firewalls on Windows to copy this appliance policy.

**Limits:** this is an IT training lab, not an adversarial malware sandbox. Publicly published services, public web proxies, or DNS-over-HTTPS can be reachable through allowed web traffic; denying a private destination does not make a publicly published service private. The trusted gateway's own maintenance traffic uses its WAN and is not governed by the same forwarded-client allowlist. An unprivileged LXC still shares the host kernel. Keep the gateway small, trusted, and managed only through authorized `pct exec`; its root password is locked and SSH service disabled.

## Fail-closed startup

The reviewed [nftables configuration](../infrastructure/gateway/nftables.conf) and [sysctl defaults](../infrastructure/gateway/60-bonklab.conf) live **inside CT 302 only**. Never load this `flush ruleset` configuration on a Proxmox host or another guest.

Persistent IPv4 forwarding defaults to **off**. The [forwarding unit](../infrastructure/gateway/bonklab-forwarding.service) requires and binds to `nftables.service`, checks both required tables before enabling forwarding, and disables forwarding when it stops. The appliance can boot with routing disabled if its firewall cannot load.

A real setup issue illustrated why checks matter: `enable --now` did not reload the template's already-active firewall service after its configuration changed. The expected table was missing, so the forwarding precheck correctly failed and left routing off. An explicit restart loaded the intended configuration. This was an automated provisioning correction, not Derek's completed troubleshooting ticket.

## What was actually exercised

See the timestamped [packet-test record](../evidence/gateway-packet-tests.json):

- A temporary client **inside the lab network**, not just the gateway itself, resolved an external name and fetched Microsoft's evaluation page over certificate-validated HTTPS with HTTP 200.
- Two direct household-address web requests failed and incremented the non-public destination drop counter. The actual household addresses are withheld from this repository.
- A DNS query to an unapproved public resolver timed out.
- A synthetic UDP/67 broadcast was observed on the lab bridge but not on the household bridge. **This is not a test of an installed Windows DHCP server**, which does not exist yet.
- An intentionally invalid firewall configuration failed to start; forwarding stayed off and the probe lost HTTPS. Restoring the reviewed configuration restored HTTPS 200.
- **Only CT 302 was rebooted.** Its services, routed HTTPS, and private-destination blocking recovered. No Proxmox host was rebooted.
- Finally, the gateway was shut down, both Windows VMs remained stopped, the probe was removed, the lab bridge had no host addresses or attached live ports, and preexisting configuration hashes/routes still matched.

## Maintenance window procedure — not executed on Windows yet

These are instructions for the authorized operator; Derek does not need to run host commands from his phone. Do not open a window until registered media, license handling, and a supported Windows setup flow are ready.

1. On **PVE01**, start only CT 302 and verify its firewall/forwarding service state. Verify the reviewed tables and expected IPv4 forwarding state before adding any Windows default route.

   ```bash
   pct start 302
   pct exec 302 -- systemctl is-active nftables.service bonklab-forwarding.service
   pct exec 302 -- sysctl -n net.ipv4.ip_forward
   pct exec 302 -- nft list table inet bonklab_filter
   ```

   A service failure or forwarding value other than the intended enabled state is a stop condition. Do not bypass it with a manual global forwarding command. If changing gateway policy, syntax-check it **inside CT 302**, then restart both related units and repeat containment tests; do not merely reload the template service or copy host firewall rules.

2. Keep DC1 and CL1 on their **single lab NIC**. The gateway is `10.77.50.1`, not a household router. Before AD/DNS exists, an installation/activation window needs a supported static lab IPv4 configuration plus approved public DNS. DC1 may temporarily use its planned `.10`; CL1 may use a confirmed-unused `.20`, outside the future DHCP range. A server that does not yet run DNS cannot resolve through itself. No temporary client settings have been applied yet.

3. After AD/DNS is installed, domain machines must continue using **DC1 as their DNS resolver**, even during maintenance. Configure approved forwarders on the **lab DNS server** through DNS Manager after reviewing its existing settings; do not set a public alternate DNS on domain clients. No forwarder change has been performed yet.

4. For an already configured lab machine whose offline design has **no existing default route**, the following is a proposed elevated Windows PowerShell option. Read the interface/current route first. It creates only an **ActiveStore** route, not a permanent adapter gateway. A reboot removes it, so recheck intentionally after servicing restarts. Stop if another default route exists; never delete an unrelated route to make the example work.

   ```powershell
   if ($env:COMPUTERNAME -notin @('BL-DC1', 'BL-CL1')) { throw 'Not an approved lab Windows machine' }
   Get-NetAdapter | Select-Object Name, ifIndex, Status
   [int]$labIf = Read-Host 'Confirmed interface index of the single lab NIC'
   Get-NetRoute -DestinationPrefix '0.0.0.0/0' -ErrorAction SilentlyContinue
   # STOP unless the existing default-route result is empty and the NIC is verified.
   New-NetRoute -InterfaceIndex $labIf -DestinationPrefix '0.0.0.0/0' `
       -NextHop '10.77.50.1' -PolicyStore ActiveStore
   ```

   The machine-name check is a convenience guard, not a security boundary. This block has not been runtime-tested on Windows. For OOBE use only a supported setup/network flow; no account, hardware, or activation bypasses. The gateway does not provide initial DHCP, and the future Windows DHCP service is not a present prerequisite you can assume exists.

5. Complete actual activation/updates and inspect the real results privately. Do not expose keys, device/activation IDs, account details, credential prompts, or registration data in evidence. A public HTTPS connection does not prove activation, update compliance, or synchronized time.

6. Close the window: remove **only the temporary route you created**. A proposed scoped, confirmation-required cleanup is:

   ```powershell
   Get-NetRoute -InterfaceIndex $labIf -DestinationPrefix '0.0.0.0/0' -PolicyStore ActiveStore |
       Where-Object { $_.NextHop -eq '10.77.50.1' } |
       Remove-NetRoute -Confirm
   Get-NetIPConfiguration | Select-Object InterfaceAlias, IPv4Address, IPv4DefaultGateway, DNSServer
   ```

   Restore the offline training settings and DC-only DNS before domain exercises. The client should return to DHCP after the Windows DHCP service is actually ready; router option 003 remains absent. Verify that cleanup on the actual Windows machine, then shut down **CT 302 only**:

   ```bash
   pct shutdown 302 --timeout 30
   pct status 302
   ```

Leave autostart off. Do not add a household NIC to either Windows VM, enable a DHCP relay, introduce public RDP, or assume this procedure has been performed because it is written down.

## Primary references

- [Official nftables manual](https://netfilter.org/projects/nftables/manpage.html), retrieved November 17, 2026, covers base-chain default policies, connection state, address sets and scoped masquerade.
- [Proxmox container configuration](https://pve.proxmox.com/pve-docs/pct.conf.5.html) and the live `pct help create` describe unprivileged containers and routed interface configuration.
- The actual installed Debian `nftables.service` and systemd dependency state were inspected, not inferred from a service filename.
