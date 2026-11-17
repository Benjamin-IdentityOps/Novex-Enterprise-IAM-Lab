# Lab 02 — Active Directory Domain Services

## Objective

Deploy Active Directory Domain Services (AD DS) on Windows Server 2022 to establish a centralized identity management environment for the fictional Novex organization.

## Lab Environment

| Component | Configuration |
|---|---|
| Server | IAM-DC01 |
| Operating System | Windows Server 2022 |
| Domain | novex.local |
| NetBIOS Name | NOVEX |
| Static IP | 192.168.185.10 |
| Virtualization | VMware Workstation Pro |

## Implementation

### 1. Installed Active Directory Domain Services

Opened Server Manager and navigated to:

**Manage → Add Roles and Features → Active Directory Domain Services**

Installed AD DS and its required management tools.

### 2. Created the Novex Domain

Promoted IAM-DC01 to the first domain controller in a new forest.

- Forest name: `novex.local`
- NetBIOS name: `NOVEX`
- Forest functional level: Windows Server 2016
- Domain functional level: Windows Server 2016
- DNS Server: Enabled
- Global Catalog: Enabled

### 3. Verified Active Directory

Opened **Server Manager → Tools → Active Directory Users and Computers**.

Confirmed that `novex.local` was accessible and displayed the default Active Directory containers.

## Screenshot Evidence

### Active Directory Domain Verification

The screenshot below shows the Novex Active Directory domain (`novex.local`) and its default containers.

![Novex Active Directory Domain Verification](novex-domain-verification.png.png)

## IAM Skills Demonstrated

- Active Directory installation
- Domain controller deployment
- Windows Server administration
- Active Directory forest configuration
- Basic directory verification

## Status

**Completed — initial domain verification successful.**

Additional DNS and domain controller health checks are planned.
---

## Lab 4: Active Directory Organizational Unit Structure

### Objective

Design and implement an Organizational Unit (OU) structure for Novex Corporation using Active Directory Users and Computers (ADUC).

### Organizational Unit Structure

The following OUs were successfully created:

- Novex (Parent OU)
- HR
- Finance
- IT
- Sales
- Operations

All five departmental OUs are located inside the Novex parent OU.

### Implementation Steps

1. Opened Active Directory Users and Computers.
2. Created the Novex parent OU.
3. Created five departmental OUs inside Novex.
4. Selected protection against accidental deletion during OU creation.
5. Verified all five departmental OUs in Active Directory.

### Screenshot Evidence

The screenshot below demonstrates the completed Novex Active Directory Organizational Unit structure.

![Novex Organizational Unit Structure](novex-ou-structure.png.png)

### IAM Skills Demonstrated

- Active Directory administration
- Organizational Unit design
- Enterprise directory organization
- Identity management fundamentals
- Active Directory security practices

### Status

Completed - All five departmental Organizational Units successfully created and verified.



---

## Lab 5: Active Directory User Provisioning

### Objective

Create a fictional employee account in Active Directory, configure identity attributes, and verify the account using Windows PowerShell.

### Employee Information

| Attribute | Value |
|---|---|
| Employee Name | Olivia Carter |
| Username | `olivia.carter` |
| Department | Human Resources |
| Job Title | HR Specialist |
| Domain | `novex.local` |
| Organizational Unit | HR |
| Account Status | Enabled |

### Implementation Steps

1. Opened Active Directory Users and Computers.
2. Navigated to `Novex → HR`.
3. Created the fictional employee account Olivia Carter.
4. Configured initial password settings.
5. Added department, job title, office, and description attributes.
6. Imported the Active Directory PowerShell module.
7. Verified the account using `Get-ADUser`.
8. Confirmed the account was enabled and located in the correct OU.

### PowerShell Commands Used

**Import the Active Directory module:**

```powershell
Import-Module ActiveDirectory
```

**Retrieve the employee account:**

```powershell
Get-ADUser -Identity "olivia.carter"
```

**Verify employee attributes:**

```powershell
Get-ADUser -Identity "olivia.carter" -Properties Department,Title,Office,Description |
Select-Object Name,SamAccountName,Department,Title,Office,Description,Enabled
```

**Verify account status and OU placement:**

```powershell
Get-ADUser -Identity "olivia.carter" |
Select-Object Name,SamAccountName,Enabled,DistinguishedName |
Format-List
```

### Verification Results

The PowerShell commands confirmed that:

- Olivia Carter's account exists in Active Directory.
- Her department is Human Resources.
- Her job title is HR Specialist.
- Her account is enabled.
- Her account is located in `OU=HR,OU=Novex,DC=novex,DC=local`.

### Screenshot Evidence

The screenshot below demonstrates successful PowerShell verification of the employee account.

![Novex First Employee PowerShell Verification](novex-first-user-powershell-verification.png.png)

### IAM Skills Demonstrated

- Active Directory user provisioning
- Identity attribute management
- PowerShell account verification
- Account status verification
- Organizational Unit management
- Identity lifecycle management fundamentals

### Status

**In Progress** — First employee account successfully created and verified. Additional employee provisioning exercises are planned.
