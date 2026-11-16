# Primary technical references

[Portfolio](../README.md) · [Runbook](windows-lab-runbook.md)

Official vendor references retrieved during documentation preparation on November 15 and HTTP-checked on **November 16, 2026 (America/Chicago)**. These explain the procedures; a documentation link is not proof that the procedure ran. Evaluation terms, setup screens, and build requirements can change: review them again when downloading. Use the documentation view matching the installed OS/module, and record the exact build in private lab notes.

## Evaluations and installation

- [Windows Server 2025 Evaluation Center](https://www.microsoft.com/en-us/evalcenter/evaluate-windows-server-2025) — registration, 180-day evaluation, and internet activation within the first 10 days to avoid automatic shutdown.
- [Windows 11 Enterprise Evaluation Center](https://www.microsoft.com/en-us/evalcenter/evaluate-windows-11-enterprise) — registration, 90-day evaluation, suitability guidance, Microsoft-account/activation requirements. This is time-limited evaluation software, not a perpetual free license.
- [Windows 11 specifications](https://www.microsoft.com/en-us/windows/windows-11-specifications) — processor, RAM/storage, UEFI/Secure Boot, TPM and setup requirements. Do not infer compatibility from the VM name.
- [Windows Server hardware requirements](https://learn.microsoft.com/en-us/windows-server/get-started/hardware-requirements) — verify the intended install option and virtual hardware.
- [Install Windows Server](https://learn.microsoft.com/en-us/windows-server/get-started/install-windows-server) and [Core versus Desktop Experience](https://learn.microsoft.com/en-us/windows-server/get-started/install-options-server-core-desktop-experience).

## Identity and network

- [Install AD DS](https://learn.microsoft.com/en-us/windows-server/identity/ad-ds/deploy/install-active-directory-domain-services--level-100-) — Server Manager workflow, prerequisite checks, secure password prompting and promotion/restart.
- [Install-ADDSForest reference](https://learn.microsoft.com/en-us/powershell/module/addsdeployment/install-addsforest?view=windowsserver2025-ps).
- [ActiveDirectory PowerShell module](https://learn.microsoft.com/en-us/powershell/module/activedirectory/?view=windowsserver2025-ps) — cmdlet references for users, OUs, groups, enabled/locked state and password resets.
- [Fine-grained password policies](https://learn.microsoft.com/en-us/windows-server/identity/ad-ds/get-started/adac/fine-grained-password-policies) — user/global-security-group scope; do not change domain-wide lockout policy to test one user.
- [New-NetIPAddress](https://learn.microsoft.com/en-us/powershell/module/nettcpip/new-netipaddress?view=windowsserver2025-ps) and [Set-DnsClientServerAddress](https://learn.microsoft.com/en-us/powershell/module/dnsclient/set-dnsclientserveraddress?view=windowsserver2025-ps).
- [Manage DNS zones](https://learn.microsoft.com/en-us/windows-server/networking/dns/manage-dns-zones) and [DNS resource records](https://learn.microsoft.com/en-us/windows-server/networking/dns/manage-resource-records).
- [Add-DnsServerPrimaryZone](https://learn.microsoft.com/en-us/powershell/module/dnsserver/add-dnsserverprimaryzone?view=windowsserver2025-ps), [Add-DnsServerResourceRecordPtr](https://learn.microsoft.com/en-us/powershell/module/dnsserver/add-dnsserverresourcerecordptr?view=windowsserver2025-ps), and [Resolve-DnsName](https://learn.microsoft.com/en-us/powershell/module/dnsclient/resolve-dnsname?view=windowsserver2025-ps).
- [DHCP Server quickstart](https://learn.microsoft.com/en-us/windows-server/networking/technologies/dhcp/quickstart-install-configure-dhcp-server) — static addressing, role installation, AD authorization, scope/options and client renewal.
- [DhcpServer module](https://learn.microsoft.com/en-us/powershell/module/dhcpserver/?view=windowsserver2025-ps), [Add-DhcpServerSecurityGroup](https://learn.microsoft.com/en-us/powershell/module/dhcpserver/add-dhcpserversecuritygroup?view=windowsserver2025-ps), [interface binding](https://learn.microsoft.com/en-us/powershell/module/dhcpserver/set-dhcpserverv4binding?view=windowsserver2025-ps), and [IPv4 scope creation](https://learn.microsoft.com/en-us/powershell/module/dhcpserver/add-dhcpserverv4scope?view=windowsserver2025-ps).
- [DHCP DNS update settings](https://learn.microsoft.com/en-us/powershell/module/dhcpserver/set-dhcpserverv4dnssetting?view=windowsserver2025-ps) — `Never` explicitly disables DHCP-owned updates in this first lab phase; do not assume PTR registration is automatic.
- [Add-Computer, Windows PowerShell 5.1](https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.management/add-computer?view=powershell-5.1) and [AD domain-join permissions](https://learn.microsoft.com/en-us/windows-server/identity/ad-ds/manage/active-directory-domain-join-permissions) — authenticated join; do not work around computer-account reuse hardening.
- [Windows Time service tools/settings](https://learn.microsoft.com/en-us/windows-server/networking/windows-time-service/windows-time-service-tools-and-settings) — status and offset diagnosis; this offline design does not verify an external time source.
- [Proxmox network configuration](https://pve.proxmox.com/pve-docs/chapter-sysadmin.html#sysadmin_network_configuration) — bridge/routing concepts; final lab configuration still requires its own read-back evidence.

## Policy logs and automation

- [Group Policy Management Console](https://learn.microsoft.com/en-us/windows-server/identity/ad-ds/manage/group-policy/group-policy-management-console) — create, edit and link a GPO with the GUI.
- [gpresult](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/gpresult) and [dcdiag](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/dcdiag) — scope and test definitions, including `/DnsBasic` for offline checks.
- [Get-WinEvent](https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.diagnostics/get-winevent?view=powershell-5.1) — filter local event logs; do not publish raw identity-bearing exports.
- [Import-Csv](https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.utility/import-csv?view=powershell-5.1) and [Export-Csv](https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.utility/export-csv?view=powershell-5.1) — read-only input validation/reporting exercise, not bulk user provisioning.
- [Read-Host](https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.utility/read-host?view=powershell-5.1) and [Get-Credential](https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.security/get-credential?view=powershell-5.1) — secure interactive prompts; no plaintext passwords or credential transcripts.
- [icacls](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/icacls) — Windows ACL reference for the future file-server exercise; ACL changes are not part of initial DC setup.

## Backup and restore

- [Proxmox VE backup and restore](https://pve.proxmox.com/pve-docs/chapter-vzdump.html) — guest backup modes, consistency and restore behavior. A backup using a snapshot *mode* is not the same as a storage-only VM snapshot.
- [AD forest recovery: back up System State](https://learn.microsoft.com/en-us/windows-server/identity/ad-ds/manage/forest-recovery-guide/ad-forest-recovery-backing-up-system-state).
- [AD forest recovery: determine the recovery method](https://learn.microsoft.com/en-us/windows-server/identity/ad-ds/manage/forest-recovery-guide/ad-forest-recovery-determine-how-to-recover) — isolation, trusted backups and data lost since the backup.
- [AD forest recovery: full-server recovery](https://learn.microsoft.com/en-us/windows-server/identity/ad-ds/manage/forest-recovery-guide/ad-forest-recovery-perform-full-server-recovery) — supported recovery constraints. This portfolio does not yet contain a tested forest-recovery runbook.

No direct evaluation download tokens, Microsoft registration information, activation identifiers, third-party repacks, or product keys belong in the repository.
