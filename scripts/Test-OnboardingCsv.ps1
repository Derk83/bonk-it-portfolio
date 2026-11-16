#Requires -Version 5.1
<#
.SYNOPSIS
Validate a fictional onboarding request without changing Active Directory.
.DESCRIPTION
Read-only exercise: checks required columns, duplicate usernames, conservative
username syntax, and an explicit department list. It creates no accounts, sets
no passwords, and does not contact a domain controller.
.EXAMPLE
.\Test-OnboardingCsv.ps1 -Path .\examples\onboarding.csv
#>
[CmdletBinding()]
param(
    [Parameter(Mandatory = $true)]
    [ValidateScript({ Test-Path -LiteralPath $_ -PathType Leaf })]
    [string]$Path,
    [string[]]$AllowedDepartments = @('IT', 'Operations', 'Finance')
)

Set-StrictMode -Version Latest
$ErrorActionPreference = 'Stop'

try {
    $rows = @(Import-Csv -LiteralPath $Path)
    if ($rows.Count -eq 0) { throw 'CSV contains no users.' }
    $required = @('SamAccountName', 'GivenName', 'Surname', 'Department')
    $columns = @($rows[0].PSObject.Properties.Name)
    foreach ($name in $required) {
        if ($columns -notcontains $name) { throw "Missing column: $name" }
    }
    $seen = @{}
    $rowNumber = 1
    foreach ($row in $rows) {
        $rowNumber++
        foreach ($name in $required) {
            if ([string]::IsNullOrWhiteSpace([string]$row.$name)) {
                throw "Required field is empty at row $rowNumber ($name)."
            }
        }
        $userName = ([string]$row.SamAccountName).Trim()
        if ($userName -cnotmatch '^[a-zA-Z][a-zA-Z0-9._-]{0,19}$') {
            throw "Invalid username at row $rowNumber. Use 1-20 characters and start with a letter."
        }
        if ($seen.ContainsKey($userName)) { throw "Duplicate username at row $rowNumber." }
        $seen[$userName] = $true
        if ($AllowedDepartments -notcontains ([string]$row.Department).Trim()) {
            throw "Invalid department at row $rowNumber."
        }
    }
    Write-Output ("{0} validated onboarding row(s). No directory changes performed." -f $rows.Count)
}
catch {
    Write-Error -Message $_.Exception.Message -ErrorAction Continue
    exit 1
}
