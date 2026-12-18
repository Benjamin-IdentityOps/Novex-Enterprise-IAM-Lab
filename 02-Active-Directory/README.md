# Lab 02 — Active Directory Domain Services

Architecture Gallery · [01 — Enterprise IAM Architecture](../architecture/pages/enterprise-iam.md) · [02 — Employee Lifecycle](../architecture/pages/employee-lifecycle.md) · [03 — Infrastructure & Network](../architecture/pages/infrastructure-network.md) · [04 — Identity & Access Management](../architecture/pages/identity-access.md) · [07 — Authentication & Federation](../architecture/pages/authentication-federation.md)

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


## Lab 5: Active Directory User Provisioning with PowerShell

### Objective

Practice creating, configuring, enabling, and verifying an Active Directory employee account using Windows PowerShell.

### Lab Environment

- **Operating System:** Windows Server 2022
- **Domain Controller:** IAM-DC01
- **Active Directory Domain:** novex.local
- **Organizational Unit:** HR
- **Tools:** Windows PowerShell and Active Directory PowerShell module

### Employee Account

This lab uses a fictional employee named Ethan Brooks.

| Attribute | Value |
|---|---|
| Name | Ethan Brooks |
| Username | ethan.brooks |
| User Principal Name | ethan.brooks@novex.local |
| Department | Human Resources |
| Job Title | HR Coordinator |
| Organizational Unit | HR |
| Account Status | Enabled |

### Step 1: Create the Employee Account

I created Ethan Brooks's account using PowerShell:

```powershell
New-ADUser -Name "Ethan Brooks" -SamAccountName "ethan.brooks" -Path "OU=HR,OU=Novex,DC=novex,DC=local"
```

The account was initially disabled.

### Step 2: Configure Employee Attributes

I updated Ethan's department and job title:

```powershell
Set-ADUser -Identity "ethan.brooks" -Department "Human Resources"
Set-ADUser -Identity "ethan.brooks" -Title "HR Coordinator"
```

### Step 3: Configure the Account Password

I securely entered a temporary password:

```powershell
$password = Read-Host "Enter Ethan's temporary password" -AsSecureString
```

I then assigned it to Ethan's account:

```powershell
Set-ADAccountPassword -Identity "ethan.brooks" -NewPassword $password -Reset
```

I configured the account to require a password change at the next sign-in:

```powershell
Set-ADUser -Identity "ethan.brooks" -ChangePasswordAtLogon $true
```

**Security note:** No passwords are stored in this repository.

### Step 4: Enable the Account

After configuring the temporary password, I enabled Ethan's account:

```powershell
Enable-ADAccount -Identity "ethan.brooks"
```

### Step 5: Configure the User Principal Name

I configured Ethan's UPN:

```powershell
Set-ADUser -Identity "ethan.brooks" -UserPrincipalName "ethan.brooks@novex.local"
```

### Step 6: Verify Account Information

I retrieved and verified the employee's account information:

```powershell
Get-ADUser -Identity "ethan.brooks" -Properties Department,Title | Select-Object Name,SamAccountName,UserPrincipalName,Department,Title,Enabled | Format-List
```

The results confirmed:

- Correct employee name and username.
- Correct UPN.
- Correct department and job title.
- Account enabled successfully.

### Troubleshooting: Incorrect PowerShell Parameter

While learning PowerShell, I encountered an error when attempting to retrieve Ethan's UPN.

**Incorrect command:**

```powershell
Get-ADUser -Identity "ethan.brooks" -UserPrincipalName
```

PowerShell reported that the parameter could not be found.

**Corrected command:**

```powershell
Get-ADUser -Identity "ethan.brooks" -Properties UserPrincipalName
```

The corrected command successfully retrieved the UPN.

**What I learned:**

- `Get-ADUser` retrieves Active Directory account information.
- `Set-ADUser` modifies existing account attributes.
- `-Properties` retrieves additional attributes.
- PowerShell error messages help identify incorrect command syntax.
- Every account change should be followed by verification.

### Lab Evidence

The screenshot below demonstrates the troubleshooting process and final account verification.

![Ethan Brooks PowerShell Verification](Lab5-Ethan-Brooks-PowerShell-Verification.png)

### Skills Demonstrated

- Active Directory user provisioning
- PowerShell account administration
- Identity attribute management
- Password reset procedures
- Account activation
- User Principal Name configuration
- PowerShell troubleshooting
- Account verification and documentation

### Lab Outcome

Successfully configured and verified a fictional employee account in the Novex Active Directory environment using PowerShell.

This exercise strengthened my understanding of the identity lifecycle and the importance of troubleshooting, verification, and accurate documentation.


# Novex Enterprise IAM Lab
## Active Directory Identity Provisioning and User Management

### Project Overview

This project demonstrates the implementation of an enterprise-style Active Directory environment for Novex Corporation, a fictional organization.

The objective was to gain hands-on experience with Identity and Access Management (IAM), including user provisioning, Organizational Unit (OU) management, identity attributes, PowerShell-assisted automation, and account verification.

The lab contains **52 fictional employee accounts organized across five departments**.

---

## Lab Environment

| Component | Configuration |
|---|---|
| Operating System | Windows Server 2022 |
| Virtualization Platform | VMware Workstation Pro |
| Domain Controller | IAM-DC01 |
| Active Directory Domain | novex.local |
| Parent Organizational Unit | Novex |
| Management Tools | Active Directory Users and Computers (ADUC), PowerShell |

---

## Organizational Unit Structure

The Active Directory environment contains five departmental Organizational Units under the parent `Novex` OU.

```text
novex.local
│
└── Novex
    ├── HR
    ├── Finance
    ├── IT
    ├── Sales
    └── Operations
```

### Employee Distribution

| Department | Employee Accounts |
|---|---:|
| Human Resources (HR) | 12 |
| Finance | 10 |
| Information Technology (IT) | 10 |
| Sales | 10 |
| Operations | 10 |
| **Total** | **52** |

The environment contains 50 fictional employee accounts from a CSV dataset and two additional accounts created during earlier lab exercises.

---

## Implementation Summary

During this exercise, I:

1. Configured five departmental Organizational Units within Active Directory.
2. Prepared a fictional employee dataset containing names, usernames, email addresses, departments, and job titles.
3. Practiced manual Active Directory account creation using Active Directory Users and Computers (ADUC).
4. Used PowerShell-assisted bulk provisioning to create fictional employee accounts from a CSV dataset.
5. Organized 52 fictional employee accounts into their respective departmental Organizational Units.
6. Verified the total number of accounts using PowerShell.
7. Used Active Directory Users and Computers to inspect and verify employee accounts and departmental structure.

---

## Automation Experience

PowerShell was used to assist with bulk user provisioning and account verification.

The provisioning process involved working with a CSV dataset containing fictional employee information.

This exercise provided introductory exposure to IAM automation, including:

- Understanding CSV-based user provisioning.
- Working with Active Directory PowerShell commands.
- Verifying account creation.
- Reviewing user accounts within Active Directory.

Further PowerShell scripting practice and development will be covered in future lab exercises.

---

## IAM Concepts Practiced

### 1. Identity Provisioning

Practiced creating employee identities within a centralized Active Directory environment.

### 2. Organizational Unit Management

Organized employee accounts into departmental OUs to support directory administration.

### 3. Identity Attributes

Worked with employee information such as usernames, email addresses, departments, and job titles.

### 4. Account Lifecycle Management

Explored the importance of account status, including enabled and disabled user accounts.

### 5. Identity Verification

Verified that employee accounts were created and organized into the appropriate departmental OUs.

---

## Lab Evidence — Active Directory Screenshots

The following screenshots demonstrate the organizational structure and fictional employee accounts configured in the Novex Active Directory environment.

### 1. Human Resources (HR)

The HR Organizational Unit contains 12 fictional employee accounts.

![HR Organizational Unit](screenshots/01-HR-OU-Users.png.png)

### 2. Finance

The Finance Organizational Unit contains 10 fictional employee accounts.

![Finance Organizational Unit](screenshots/02-Finance-OU-Users.png)

### 3. Information Technology (IT)

The IT Organizational Unit contains 10 fictional employee accounts.

![IT Organizational Unit](screenshots/03-IT-OU-Users.png)

### 4. Sales

The Sales Organizational Unit contains 10 fictional employee accounts.

![Sales Organizational Unit](screenshots/04-Sales-OU-Users.png)

### 5. Operations

The Operations Organizational Unit contains 10 fictional employee accounts.

![Operations Organizational Unit](screenshots/05-Operations-OU-Users.png)

---

## Security Considerations

All employee accounts and identity information in this project are fictional.

The bulk-provisioned accounts were created in a disabled state until needed for future lab exercises.

No passwords, authentication secrets, or sensitive personal information are included in this documentation.

---

## Key Takeaways

Through this project, I gained practical experience with:

- Configuring an Active Directory organizational structure.
- Managing fictional employee identities.
- Understanding departmental identity organization.
- Using PowerShell-assisted bulk provisioning.
- Verifying user accounts.
- Documenting technical work using GitHub.

This project helped establish a foundation for understanding enterprise Identity and Access Management.

---

## Next Phase — Security Groups and RBAC

The next phase of the Novex Enterprise IAM Lab will focus on:

1. Creating Active Directory security groups.
2. Understanding security group scopes and types.
3. Assigning fictional employees to departmental groups.
4. Implementing Role-Based Access Control (RBAC).
5. Applying the principle of least privilege.
6. Documenting access management configurations in GitHub.

**Project Status:** Active Directory organizational structure and user provisioning completed. Security group configuration and RBAC exercises are planned next.
