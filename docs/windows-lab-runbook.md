# Windows lab installation and verification runbook

[Portfolio](../README.md) · [Architecture](architecture.md) · [Practice tickets](../exercises/practice-tickets.md)

**Status: NOT EXECUTED.** Windows is not installed. These are proposed instructions, not a transcript, passed checklist, or claim of Derek's independent experience. Microsoft/Proxmox [primary references](sources.md) support the workflow. Commands have not been runtime-tested on Windows here; the separate CSV validator's Linux tests do not validate these role commands.

Use the GUI as the beginner path; PowerShell blocks are alternatives or verification steps, not a second installation to repeat. Run local administrative commands in **elevated Windows PowerShell 5.1** (`powershell.exe`), on the named VM's console. User-policy checks instead run as the affected standard user. Inspect errors before continuing; do not paste the whole document as one script.

## 0. Scope and prerequisites

- Read the [actual provisioning record](../evidence/lab-provisioning.json). Only new VM `300 / BL-DC1` and `301 / BL-CL1` are in scope. Existing VM `105` and all household/production guests are out of scope.
- Shells are stopped, autostart off; each has 2 vCPU, 4 GiB, 80 GiB SATA, UEFI/TPM 2.0, one e1000 lab NIC, and new volumes on `Media10TB`. Guest agent is disabled. The flagged VirtIO ISO was detached only from the new VMs. Do not reattach it just to clear an installation problem.
- Confirm the bridge still has **no host IP, physical uplink, or household-LAN connection** before any DHCP server is started. Persistence configuration exists, but host-reboot persistence has not been tested; do not claim it has.
- VM firmware start/stop tests are not Windows boot tests. Check current processor/UEFI/Secure Boot/TPM requirements against official media. Do not bypass hardware checks; if Windows rejects the VM, stop and request a separately approved hardware review.
- Before starting an install, have authorized console access, a private lab password store, adequate current storage headroom, a rollback/rebuild decision, and a viable activation/servicing plan. Do not alter other guests to free space.

**Secret handling:** use unique synthetic lab identities. Choose passwords interactively, never literals in a command, CSV, answer file, screenshot, Git history, or chat. Stop transcripts, screen recording and evidence capture before credential entry; resume only after the prompt closes. `Read-Host -AsSecureString` and `Get-Credential` are for interactive prompts, not permission to export credentials. Keep DSRM recovery credentials separately in the private password store. Do not disable firewalls, enable unauthenticated remoting, change execution policy to bypass controls, or expose RDP publicly.

## 1. Media licensing and internet gate

Derek must review suitability, register, download official evaluation media, and personally accept applicable terms. Do not automatically accept licenses or invent registration information.

| Target | Official evaluation | Constraint to plan before install |
| --- | --- | --- |
| BL-DC1 | [Windows Server 2025](https://www.microsoft.com/en-us/evalcenter/evaluate-windows-server-2025), Standard evaluation **with Desktop Experience** | 180 days; Microsoft requires internet activation in the first 10 days to avoid automatic shutdown. Updates/servicing also need a supported path. |
| BL-CL1 | [Windows 11 Enterprise](https://www.microsoft.com/en-us/evalcenter/evaluate-windows-11-enterprise), standard Enterprise evaluation | 90 days; review the page's suitability, Microsoft-account sign-in and activation requirements. Record the actual downloaded version; do not assume offline OOBE will work. |

1. Download on an authorized internet-connected administration workstation, not by connecting the DC to the household LAN. Do not commit ISOs, registration details, tokenized download URLs, or activation identifiers.
2. Record the product/edition, build, download date, official source, and a SHA-256 hash privately. Compare with a vendor-published checksum **if provided**; a self-calculated hash alone does not establish authenticity.
3. Mount only the approved media to the **new** VM through the authorized Proxmox workflow. A changed virtual-media setting is an infrastructure change and needs the owner's approval; this documentation task did not mount media.
4. **STOP if activation/OOBE/updates cannot be supported.** The training network intentionally stays offline normally. [Dedicated on-demand gateway CT 302](gateway-egress.md) is now provisioned and has passed Linux routing, containment, firewall-failure, and container-reboot checks; it is currently stopped. Use its controlled maintenance-window procedure with the single lab NIC. Actual Windows activation/OOBE is not yet tested. Never temporarily bridge the DC/DHCP server to the household LAN.
5. If Win11 setup requires account/network access, do not use OOBE bypass commands or production identities. Use only a supported flow with a user-managed dedicated lab account and separately approved connectivity; otherwise leave CL1 pending. Preserve the evaluation deadline in private notes and pause installation if it cannot be met.

Do not treat the evaluation clock as a permanent license or try to reset it through snapshots/rearm workarounds.

## 2. Install BL-DC1 using the console

**Prerequisite:** section 1 is satisfied and installation is authorized.

1. In the Proxmox GUI, select **VM 300**, confirm its label, open Console, and boot the approved Server ISO. Confirm UEFI boot. Do not choose VM 105.
2. Choose language/keyboard and **Windows Server 2025 Standard Evaluation (Desktop Experience)** when that edition is offered. Review the displayed terms. Choose a custom clean installation only on the new blank 80 GiB SATA disk. If disk identity is unclear, stop; do not delete unidentified partitions/disks.
3. Complete setup and set the local Administrator password interactively. Store it privately. Use the console's secure-attention action when sign-in requires it.
4. At first login, inspect Server Manager and record the OS edition/build with `winver`. Confirm disk/NIC recognition. If storage/network hardware is missing, stop for a vetted-driver review; no random driver bundles or shared-ISO modifications.
5. Rename before promotion: Server Manager → Local Server → Computer name → Change → `BL-DC1`; restart. PowerShell alternative:

```powershell
Rename-Computer -NewName 'BL-DC1' -Restart
```

After restart, sign in locally and verify `hostname`. Complete the supported [activation/update window](gateway-egress.md) before returning to the offline configuration below. Before the DNS role exists, a temporary approved external resolver is needed; afterwards domain machines use DC1 and its reviewed forwarders, never a public alternate DNS on domain clients. Record actual activation/update state without exporting product IDs or keys. Do not claim the guest agent works: it is disabled pending a vetted installation and separate verification.

## 3. Set DC networking without a default gateway

**Prerequisite:** BL-DC1 has rebooted with its final name, only one intended NIC exists, and it is attached solely to `vmbr50`.

GUI: open `ncpa.cpl` → the lab Ethernet adapter → Properties → Internet Protocol Version 4 → Properties. Set:

- IP `10.77.50.10`; mask `255.255.255.0` (`/24`).
- **Default gateway: blank.**
- Preferred DNS `10.77.50.10`; **alternate DNS: blank**.

Keep IPv6 and Windows firewalls enabled. No public/household resolver as an alternate. Self-loopback DNS entries on the DC refer to the DC itself; investigate any unintended off-lab resolver or route rather than disabling IPv6.

PowerShell alternative **for a fresh NIC without an existing manual address**:

```powershell
Get-NetAdapter | Select-Object Name, ifIndex, Status
[int]$labIf = Read-Host 'Interface index of the single isolated lab NIC'
Get-NetIPConfiguration -InterfaceIndex $labIf
# Stop if the selected interface or existing configuration is not as expected.
New-NetIPAddress -InterfaceIndex $labIf -IPAddress '10.77.50.10' `
    -PrefixLength 24 -AddressFamily IPv4
Set-DnsClientServerAddress -InterfaceIndex $labIf -ServerAddresses '10.77.50.10'
```

Do not repeat `New-NetIPAddress` blindly or remove addresses/routes to suppress an error. Verify locally:

```powershell
Get-NetIPConfiguration | Select-Object InterfaceAlias, IPv4Address, IPv4DefaultGateway, DNSServer
Get-DnsClientServerAddress
```

**Acceptance to check, not an observed result:** one intended IPv4 address, blank default gateway, DNS only the DC. “No internet” is expected in this phase, not a reason to add a household gateway.

## 4. Install AD DS and promote the first DC

**Prerequisite:** name/IP are correct; clock/date/time zone are sensible; the evaluation activation plan is viable. No existing forest/domain is to be joined.

GUI: Server Manager → Manage → Add Roles and Features → Role-based or feature-based installation → BL-DC1 → **Active Directory Domain Services**, include management tools → Install. Then select the notification flag → **Promote this server to a domain controller**:

1. **Add a new forest**, root domain `ad.bonklab.test`.
2. Keep DNS Server and Global Catalog selected. Record valid forest/domain functional levels offered for the chosen media; this is a single-DC lab, not a compatibility claim for older DCs.
3. Set a strong, unique **DSRM** password using the masked wizard fields; save it privately, not in evidence.
4. No parent DNS delegation is intended for this isolated test forest. Review, do not ignore, any warning. A parent-delegation warning can be expected here; other failures require investigation.
5. Confirm NetBIOS `BONKLAB`; keep database/log/SYSVOL on the intended NTFS OS volume. Review the summary and prerequisite check, install, and allow the required restart.

PowerShell alternative, **only if the GUI role/promotion has not already been performed**:

```powershell
Install-WindowsFeature AD-Domain-Services -IncludeManagementTools
# Inspect Success/RestartNeeded; reboot first if required, then reopen an elevated console.
$dsrm = Read-Host 'Unique DSRM recovery password; store privately' -AsSecureString
Install-ADDSForest -DomainName 'ad.bonklab.test' -DomainNetbiosName 'BONKLAB' `
    -InstallDNS -CreateDnsDelegation:$false -SafeModeAdministratorPassword $dsrm
# Review the prerequisite/promotion confirmation; a successful promotion restarts the server.
```

Do not skip prerequisite checks, suppress all warnings, or disable automatic reboot to pretend the DC is ready. After reboot, sign in as the new domain's initial administrator (`BONKLAB\Administrator`), not a production identity. Promotion changes the server's security role; do not assume the previous local-user workflow still applies.

Verify locally on BL-DC1:

```powershell
Get-ADDomain | Select-Object DNSRoot, NetBIOSName, DomainMode
Get-ADForest | Select-Object RootDomain, ForestMode, Domains
Get-Service NTDS, DNS, Netlogon
Get-SmbShare -Name SYSVOL, NETLOGON
Get-DnsServerZone
Resolve-DnsName 'BL-DC1.ad.bonklab.test' -Server '10.77.50.10'
Resolve-DnsName '_ldap._tcp.dc._msdcs.ad.bonklab.test' -Type SRV -Server '10.77.50.10'
dcdiag /test:Advertising /test:SysVolCheck
dcdiag /test:DNS /DnsBasic
```

Record actual failures and their context. `/DnsBasic` avoids treating unavailable internet forwarding as the entire DNS test. No second DC exists, so replication/failover is **not tested**.

## 5. Verify DNS zones and create reverse lookup

**Prerequisite:** promotion completed, DNS/AD health checks reviewed, forward zone and AD service records exist.

1. Server Manager → Tools → DNS. Inspect `ad.bonklab.test` and `_msdcs` service records; do not recreate/delete AD locator records to make a screen look tidy.
2. Reverse Lookup Zones → New Zone → Primary zone, store in Active Directory → replicate to DNS servers in this domain → IPv4 Reverse Lookup Zone → network ID `10.77.50` → **secure dynamic updates only**.
3. In reverse zone `50.77.10.in-addr.arpa`, add a PTR for host `10` pointing to `BL-DC1.ad.bonklab.test` **only if absent**. Confirm the forward A record points to `10.77.50.10`.

PowerShell alternatives for the new reverse zone/PTR, after checking they do not exist:

```powershell
Add-DnsServerPrimaryZone -NetworkId '10.77.50.0/24' `
    -ReplicationScope Domain -DynamicUpdate Secure
Add-DnsServerResourceRecordPtr -Name '10' -ZoneName '50.77.10.in-addr.arpa' `
    -PtrDomainName 'BL-DC1.ad.bonklab.test'
Resolve-DnsName '10.77.50.10' -Type PTR -Server '10.77.50.10'
```

An A record and PTR are separate records; one successful lookup does not prove both exist. External name resolution is not an acceptance criterion while offline. For a disposable paired-record exercise use [ticket 6](../exercises/practice-tickets.md#6-create-and-correct-an-a-ptr-record-pair), not the live DC records.

## 6. Install authorize and bind DHCP on the isolated NIC

**Prerequisite:** static DC address, functioning AD/DNS, isolation reconfirmed; no other DHCP service on this lab segment. Co-location on a DC is a small-lab compromise, not production guidance.

GUI option: Add Roles and Features → **DHCP Server**, include tools → complete the post-install DHCP configuration using the lab administrator to authorize **only BL-DC1**. Open Server Manager → Tools → DHCP. Verify the authorized server. Inspect the server's interface bindings (the read-only `Get-DhcpServerv4Binding` check below lists them), and ensure only the intended lab NIC is bound. If another NIC/bridge is present, stop and investigate rather than exposing DHCP to it.

PowerShell alternative for a fresh installation:

```powershell
Install-WindowsFeature DHCP -IncludeManagementTools
# Inspect the result and restart if required before continuing.
Add-DhcpServerSecurityGroup
Restart-Service DHCPServer
Add-DhcpServerInDC -DnsName 'BL-DC1.ad.bonklab.test' -IPAddress '10.77.50.10'
Get-DhcpServerInDC
Get-DhcpServerv4Binding
$labAlias = Read-Host 'Confirmed alias of the single isolated lab NIC'
Set-DhcpServerv4Binding -InterfaceAlias $labAlias -BindingState $true
```

In DHCP Manager, create an **IPv4 New Scope** named `BONKLAB clients`: start `10.77.50.100`, end `10.77.50.199`, mask `255.255.255.0`, one-day lease. The DC's static `.10` is outside this range. Set option **006 DNS Servers** to `10.77.50.10` and **015 DNS Domain Name** to `ad.bonklab.test`. Leave **003 Router absent** at both server and scope level. Do not use an invented gateway. Review before activating.

For this first phase, explicitly disable **DHCP-owned dynamic DNS updates** (IPv4 Properties → DNS → clear Enable DNS dynamic updates). Domain clients can register their own secure forward records; automatic PTR creation is not promised. A later DHCP DNS-update design needs a dedicated least-privileged domain credential entered privately through supported tooling, not a Domain Admin credential embedded in a command.

PowerShell alternative for a new scope:

```powershell
Add-DhcpServerv4Scope -Name 'BONKLAB clients' -StartRange '10.77.50.100' `
    -EndRange '10.77.50.199' -SubnetMask '255.255.255.0' `
    -LeaseDuration '1.00:00:00' -State InActive
Set-DhcpServerv4OptionValue -ScopeId '10.77.50.0' `
    -DnsServer '10.77.50.10' -DnsDomain 'ad.bonklab.test'
Set-DhcpServerv4DnsSetting -DynamicUpdates Never
Get-DhcpServerv4OptionValue
Get-DhcpServerv4OptionValue -ScopeId '10.77.50.0'
# Check server and scope options: no router option should be advertised.
Set-DhcpServerv4Scope -ScopeId '10.77.50.0' -State Active
Get-DhcpServerv4Scope
Get-DhcpServerv4Binding
Get-DhcpServerv4DnsSetting
Get-Service DHCPServer
```

Do not create a duplicate scope or reauthorize an existing installation blindly. A running service alone does not prove authorization, binding, active scope, free leases, or correct options. Role setup manages its supported firewall rules; do not disable the firewall as a workaround.

## 7. Install and prepare BL-CL1

**Prerequisite:** supported Win11 media/OOBE/activation path from section 1; DHCP is ready. If the supported setup requires unavailable internet, **remain pending**.

1. Select **VM 301**, confirm new blank disk and console, install the approved Windows 11 Enterprise evaluation with the supported setup flow. No hardware/account/network bypasses.
2. At first desktop, record `winver`, inspect `msinfo32` and `tpm.msc` for UEFI/Secure Boot/TPM state. Do not publish account, activation or device identifiers.
3. Use `sysdm.cpl` → Computer Name → Change → rename `BL-CL1`, retaining workgroup membership for now, then restart. Alternative: `Rename-Computer -NewName 'BL-CL1' -Restart`.
4. In `ncpa.cpl`, confirm IPv4 **Obtain an IP address automatically** and **Obtain DNS server address automatically**. Do not add a public alternate resolver.
5. On the console, run `ipconfig /renew`, then `ipconfig /all`. Inspect the actual lease/server/options. A link-local automatic address rather than the planned scope lease means DHCP still needs diagnosis; no internet route is expected.

Verify without saving raw MAC-bearing `ipconfig /all` output to Git:

```powershell
Get-NetIPConfiguration | Select-Object InterfaceAlias, IPv4Address, IPv4DefaultGateway, DNSServer
Resolve-DnsName 'BL-DC1.ad.bonklab.test' -Server '10.77.50.10'
Resolve-DnsName '_ldap._tcp.dc._msdcs.ad.bonklab.test' -Type SRV -Server '10.77.50.10'
Get-Date
w32tm /stripchart /computer:BL-DC1.ad.bonklab.test /samples:3 /dataonly
```

Compare DC/client date, actual time and time zone via their consoles. Diagnose offset/source issues before domain join; do not intentionally skew the DC or disable time protections. An offline PDC can be free-running: matching lab clocks is not proof of accurate external NTP synchronization.

## 8. Create a small OU and identity structure

**Prerequisite:** AD/DNS are healthy. Work on BL-DC1 using a lab administrator.

Server Manager → Tools → **Active Directory Users and Computers**. Under `ad.bonklab.test`, create `Lab` and its child OUs `LabUsers`, `LabComputers`, `LabGroups`, and `LabAdmins`. Keep accidental-deletion protection enabled. Do **not** move BL-DC1 out of Domain Controllers.

Example PowerShell OU creation, once only:

```powershell
New-ADOrganizationalUnit -Name 'Lab' -Path 'DC=ad,DC=bonklab,DC=test' `
    -ProtectedFromAccidentalDeletion $true
'LabUsers', 'LabComputers', 'LabGroups', 'LabAdmins' | ForEach-Object {
    New-ADOrganizationalUnit -Name $_ -Path 'OU=Lab,DC=ad,DC=bonklab,DC=test' `
        -ProtectedFromAccidentalDeletion $true
}
```

Create a separately named privileged **lab-only** administrator in `LabAdmins` for administrative tasks, with deliberate lab Domain Admin membership and a privately stored unique password. Do not use it for everyday practice or put it in the GPO test-user OU. The default administrator is for bootstrap/recovery, not simulated employee activity.

Create synthetic standard user **Alex Example**, `lab.alex`, in `LabUsers`; unique initial password, enabled, **must change password at next logon**. Keep ordinary users out of privileged groups. Secure prompt alternative:

```powershell
New-ADUser -Name 'Alex Example' -SamAccountName 'lab.alex' `
    -UserPrincipalName 'lab.alex@ad.bonklab.test' `
    -Path 'OU=LabUsers,OU=Lab,DC=ad,DC=bonklab,DC=test' `
    -AccountPassword (Read-Host 'Unique initial lab-user password' -AsSecureString) `
    -ChangePasswordAtLogon $true -Enabled $true
New-ADGroup -Name 'GG-IT-Trainees' -GroupScope Global -GroupCategory Security `
    -Path 'OU=LabGroups,OU=Lab,DC=ad,DC=bonklab,DC=test'
Add-ADGroupMember -Identity 'GG-IT-Trainees' -Members 'lab.alex'
Get-ADUser 'lab.alex' -Properties Enabled, PasswordLastSet |
    Select-Object SamAccountName, Enabled, PasswordLastSet
Get-ADGroupMember 'GG-IT-Trainees' | Select-Object SamAccountName, ObjectClass
```

The prompt does not record completed onboarding; [ticket 1](../exercises/practice-tickets.md#1-onboard-a-synthetic-standard-user) still needs the real client sign-in and evidence. Do not place passwords in a CSV.

## 9. Join the client and verify actual domain authentication

**Prerequisite:** CL1 lease/DNS/time checks pass; `LabComputers` OU exists; a named lab join administrator is available; no stale BL-CL1 computer object from a prior attempt is being silently reused.

GUI: on CL1, `sysdm.cpl` → Computer Name → Change → Member of **Domain** → `ad.bonklab.test`, enter the dedicated lab join credentials in the secure prompt, and restart. In ADUC, place the client object in `LabComputers` if the GUI join used the default Computers container.

PowerShell alternative joins directly to the OU:

```powershell
Add-Computer -DomainName 'ad.bonklab.test' `
    -OUPath 'OU=LabComputers,OU=Lab,DC=ad,DC=bonklab,DC=test' `
    -Credential (Get-Credential -Message 'Named BONKLAB domain-join administrator') -Restart
```

Do not use an unsecure join or disable computer-account reuse hardening. If an old object causes a failure, investigate ownership/permissions with the owner rather than deleting arbitrary accounts.

After restart, sign in as `BONKLAB\lab.alex`, complete the required password change, and confirm it is a standard-user session. Do not capture credential entry. On CL1, check membership and domain discovery; run the secure-channel check in a separate elevated lab-administrator console:

```powershell
Get-CimInstance Win32_ComputerSystem | Select-Object Name, Domain, PartOfDomain
nltest /dsgetdc:ad.bonklab.test
Test-ComputerSecureChannel
w32tm /query /status
```

On DC1 verify `Get-ADComputer 'BL-CL1' -Properties DNSHostName, DistinguishedName` and DHCP lease presence with `Get-DhcpServerv4Lease -ScopeId '10.77.50.0'`. Sanitize any MAC/client identifiers before evidence capture. A cached offline sign-in is not sufficient proof of current DC authentication.

## 10. Apply and explain one reversible GPO

**Prerequisite:** CL1 is joined, Alex is in `LabUsers`, a standard domain sign-in works, and the GPMC management feature is available. On DC1, install the **Group Policy Management** feature through Add Roles and Features if it is missing.

1. Server Manager → Tools → **Group Policy Management** (`gpmc.msc`). Expand Forest → Domains → `ad.bonklab.test` → `Lab` → **LabUsers**.
2. Right-click **LabUsers** → **Create a GPO in this domain, and Link it here**. Name it `LAB-User-ControlPanel`.
3. Edit it: **User Configuration → Policies → Administrative Templates → Control Panel → Prohibit access to Control Panel and PC settings → Enabled**. Leave default policy objects unchanged; do not link this at domain/DC/Admin OU scope.
4. Confirm the link is enabled and the intended standard user can read/apply the policy. Do not remove required read permissions to guess at filtering problems.
5. In Alex's normal CL1 session, run `gpupdate /target:user /force`; sign out/in if required. Check that Settings/Control Panel is restricted for Alex, not for a separate administrator outside that OU.
6. Run `gpresult /scope user /r` **as Alex**, not as a different elevated user. If saving `gpresult /scope user /h "$env:USERPROFILE\Desktop\bonklab-gpresult.html"`, keep the full report private until reviewed; it can contain identifiers and policy details.
7. Explain the user-OU scope, applied GPO, and observed effect. A linked GPO without a client result is not accepted evidence.

Rollback: set this setting to **Not Configured**, refresh the affected user's policy and sign out/in; verify access returns. Then unlink/delete only the disposable lab GPO if approved. Never edit Default Domain Policy to demonstrate this task.

## 11. Acceptance checklist and next work

All items below are **unchecked**; record actual results with the [evidence workflow](evidence/README.md).

- [ ] Correct Windows editions/builds; supported activation and servicing state recorded privately.
- [ ] DC name/static IP correct, one isolated NIC, no unintended gateway/resolver.
- [ ] AD domain/forest and service checks inspected; SYSVOL/NETLOGON available; no invented pass output.
- [ ] Forward, reverse and AD locator queries verified; external DNS limitation explained.
- [ ] DHCP authorized, bound to lab NIC, scope active, lease observed, DNS/domain options correct, router option absent.
- [ ] Client has an actual scope lease, DNS only DC1, no default gateway, closely aligned time.
- [ ] Client domain membership and secure channel verified; standard domain user logs in and changes password.
- [ ] GPO application **and** rollback verified in the correct user context.
- [ ] All credential prompts excluded; evidence reviewed/redacted; operator and assistance recorded.

Only then begin the [12 tickets](../exercises/practice-tickets.md). Do not mark tickets completed merely for reading this checklist. File-share work requires future FS1; recovery work requires a separately approved independent backup and isolated restore target. No restore, second-DC replication, host-reboot persistence, external NTP accuracy, production readiness, or job-readiness guarantee is established here.
