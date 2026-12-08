# Novex Enterprise IAM Lab

A hands-on identity and access management lab for Novex, a fictional organization. The lab uses Windows Server 2022, Active Directory Domain Services, DNS, VMware Workstation Pro, and PowerShell to practice identity provisioning and access administration.

## Lab directory

[Browse all 19 lab screenshots](#lab-screenshot-gallery)

| Lab | Work documented |
| --- | --- |
| [Lab 1 · Infrastructure setup](01-Infrastructure-Setup/README.md) | Windows Server installation, VMware networking, and initial DC01 configuration |
| [Lab 2 · Active Directory Domain Services](02-Active-Directory/README.md) | AD DS installation, creation of the `novex.local` forest, and PowerShell domain verification |
| [Lab 4 · Organizational unit design](02-Active-Directory/README.md#lab-4-active-directory-organizational-unit-structure) | Departmental OU hierarchy |
| [Lab 5 · User provisioning](02-Active-Directory/README.md#lab-5-active-directory-user-provisioning) | Creating employee identities, setting attributes, and verifying accounts with PowerShell |
| [Lab 6 · Security groups and RBAC](03-Security-Groups/README.md) | Five departmental security groups and membership verification |
| [Lab 7 · NTFS and SMB access control](04-Access-Control/README.md) | Share and file permissions with historical allow and deny tests |
| [Guided DC02 migration and recovery](05-Migration-and-Recovery/README.md) | Current environment, copied VM boot check, and deferred validation |

## Active Directory project

The project built the `novex.local` domain, organized **52 fictional employee accounts** across HR, Finance, IT, Sales, and Operations, and used departmental security groups to manage access. The [Active Directory lab](02-Active-Directory/README.md) includes domain, OU, and provisioning evidence. The [departmental screenshots](02-Active-Directory/screenshots/) show the accounts in their OUs.

## Lab screenshot gallery

All 19 screenshots from the documented labs are grouped below. The access tests show the original Lab 7 results.

<details open>
<summary>Active Directory and user provisioning (9 screenshots)</summary>

![Novex Active Directory Domain Verification](02-Active-Directory/novex-domain-verification.png.png)

![Novex Organizational Unit Structure](02-Active-Directory/novex-ou-structure.png.png)

![Novex First Employee PowerShell Verification](02-Active-Directory/novex-first-user-powershell-verification.png.png)

![Ethan Brooks PowerShell Verification](02-Active-Directory/Lab5-Ethan-Brooks-PowerShell-Verification.png)

![HR Organizational Unit](02-Active-Directory/screenshots/01-HR-OU-Users.png.png)

![Finance Organizational Unit](02-Active-Directory/screenshots/02-Finance-OU-Users.png)

![IT Organizational Unit](02-Active-Directory/screenshots/03-IT-OU-Users.png)

![Sales Organizational Unit](02-Active-Directory/screenshots/04-Sales-OU-Users.png)

![Operations Organizational Unit](02-Active-Directory/screenshots/05-Operations-OU-Users.png)

</details>

<details>
<summary>Departmental security groups (5 screenshots)</summary>

![HR Security Group Membership](03-Security-Groups/screenshots/01-HR-Security-Group-Members.png)

![Finance Security Group Membership](03-Security-Groups/screenshots/02-Finance-Security-Group-Members.png)

![IT Security Group Membership](03-Security-Groups/screenshots/03-IT-Security-Group-Members.png)

![Sales Security Group Membership](03-Security-Groups/screenshots/04-Sales-Security-Group-Members.png)

![Operations Security Group Membership](03-Security-Groups/screenshots/05-Operations-Security-Group-Members.png)

</details>

<details>
<summary>NTFS, SMB, and authorization tests (5 screenshots)</summary>

![HR NTFS Permissions](04-Access-Control/screenshots/01-HR-NTFS-Permissions.png)

![HR Share Permissions](04-Access-Control/screenshots/02-HR-Share-Permissions.png)

![Administrator Share Permissions](04-Access-Control/screenshots/03-HR-Admin-Share-Permissions.png)

![HR Positive Access Test](04-Access-Control/screenshots/04-HR-Positive-Access-Test.png)

![Finance Negative Access Test](04-Access-Control/screenshots/05-Finance-Negative-Access-Test.png)

</details>

## Current lab environment

| Component | Configuration |
| --- | --- |
| Domain controller | `IAM-DC02` |
| Domain | `novex.local` |
| Lab IPv4 address | `192.168.185.11` |
| VMware network | `Novex-Recovery-LAN` |
| Employee accounts | 52 fictional users across five departmental OUs |

The guided recovery exercise verified that a copied DC02 VM boots and that Active Directory reports 52 employee accounts. Full system-state restoration and employee permission retesting on the current DC02 environment are deferred. Earlier lab pages and screenshots record the environment and results from their original exercises.
