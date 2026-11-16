# Scripts and local verification

## Read-only PowerShell exercise

`Test-OnboardingCsv.ps1` validates a fictional onboarding request. It **does not** create users, connect to Active Directory, set passwords, or change a machine.

```powershell
# From the repository root in PowerShell:
.\scripts\Test-OnboardingCsv.ps1 -Path .\examples\onboarding.csv
```

Required fields: `SamAccountName`, `GivenName`, `Surname`, `Department`.
Usernames must be unique (case-insensitive), 1–20 characters, start with a letter, and use letters, numbers, dots, underscores, or hyphens. This is a deliberately conservative lab policy, not a complete specification of every name AD might accept. Default departments are IT, Operations, and Finance.

Before reading a solution, explain `Import-Csv`, arrays, a hashtable, `foreach`, validation, and why a read-only preflight should precede any account-creation script. Add one failing test before you extend it. Never add a plaintext password column.

## Tests

Install Python 3 and a supported PowerShell version. These tests use local fictional CSVs only:

```bash
# Linux/macOS with pwsh on PATH:
python3 -m unittest discover -s tests -v
# If PowerShell isn't on PATH, set PWSH to its executable path first.
```

```powershell
# Windows with Windows PowerShell or PowerShell 7 installed:
$env:PWSH = (Get-Command powershell.exe).Source
python -m unittest discover -s tests -v
```

Execution was verified with portable PowerShell 7.7.0 on the Linux automation machine. Windows PowerShell 5.1 compatibility has **not yet been runtime-tested**; the script uses 5.1-compatible syntax. Neither passing CSV tests nor successful parsing proves AD, DNS, DHCP, or a domain join works.

## Publication guard

```bash
# After explicitly staging intended files; examines Git-index PATHS:
python3 tools/verify_portfolio.py --tracked
```

The guard blocks configured private/raw paths, common credential patterns, live service domain disclosure, non-lab IPv4 addresses, binary files that need human review, and broken relative Markdown links. It scans the **working-tree contents** at indexed paths, not historical commits or staged blob contents. Run it immediately before staging/committing the reviewed final contents, check `git diff --cached`, and review repository history separately. This is a safety net, **not** proof that no secret exists. Review screenshots visually and never force-add ignored private files.
