# Novex Enterprise IAM Lab

Hands-on Active Directory and access management training in a Windows Server 2022 lab for a fictional company.

[Browse the lab directory](#lab-directory) · [View all 19 screenshots](#lab-screenshot-gallery)

## Case study: Protecting the HR file share

I configured NTFS and SMB permissions to give HR employees access to their department’s share. I tested the policy using two lab accounts to verify that authorized access worked and cross-department access was blocked.

| Test account | Expected access | Observed result |
| --- | --- | --- |
| HR employee | Create, edit, and delete files in the HR share | All three actions succeeded |
| Finance employee | Deny access to the HR share | Windows denied access |

| HR employee: access allowed | Finance employee: access denied |
| --- | --- |
| [![HR employee authorized access test](04-Access-Control/screenshots/04-HR-Positive-Access-Test.png)](04-Access-Control/screenshots/04-HR-Positive-Access-Test.png) | [![Finance employee denied access to the HR share](04-Access-Control/screenshots/05-Finance-Negative-Access-Test.png)](04-Access-Control/screenshots/05-Finance-Negative-Access-Test.png) |

These screenshots show the original Lab 7 tests. [Read the full access-control lab](04-Access-Control/README.md) for the permission settings, test steps, and troubleshooting.

## Active Directory and user provisioning

I built the `novex.local` domain, organized **52 fictional employee accounts across five departmental OUs**, and verified membership in five departmental security groups. I used PowerShell to verify the domain and individual account attributes. [Read the provisioning lab](02-Active-Directory/README.md#lab-5-active-directory-user-provisioning) · [Review group membership evidence](03-Security-Groups/README.md#lab-evidence)

## Guided DC02 recovery

I booted a copy of the DC02 VM and verified that Active Directory reported 52 employee accounts. Full system-state restoration and employee permission retesting in the current DC02 environment are deferred. [Read the recovery write-up](05-Migration-and-Recovery/README.md)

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

## Current lab environment

| Component | Configuration |
| --- | --- |
| Domain controller | `IAM-DC02` |
| Domain | `novex.local` |
| Lab IPv4 address | `192.168.185.11` |
| VMware network | `Novex-Recovery-LAN` |
| Employee accounts | 52 fictional users across five departmental OUs |

The guided recovery exercise verified that a copied DC02 VM boots and that Active Directory reports 52 employee accounts. Full system-state restoration and employee permission retesting on the current DC02 environment are deferred. Earlier lab pages and screenshots record the environment and results from their original exercises.

## Lab screenshot gallery

All 19 screenshots from the documented labs are grouped below. The access tests show the original Lab 7 results.

<details open>
<summary>Active Directory and user provisioning (9 screenshots)</summary>

The domain and OU screenshots show the directory structure. PowerShell output verifies individual accounts, and the five departmental views show where users were placed.

**Novex Active Directory Domain Verification**

![Novex Active Directory Domain Verification](02-Active-Directory/novex-domain-verification.png.png)

**Novex Organizational Unit Structure**

![Novex Organizational Unit Structure](02-Active-Directory/novex-ou-structure.png.png)

**Novex First Employee PowerShell Verification**

![Novex First Employee PowerShell Verification](02-Active-Directory/novex-first-user-powershell-verification.png.png)

**Ethan Brooks PowerShell Verification**

![Ethan Brooks PowerShell Verification](02-Active-Directory/Lab5-Ethan-Brooks-PowerShell-Verification.png)

**HR Organizational Unit**

![HR Organizational Unit](02-Active-Directory/screenshots/01-HR-OU-Users.png.png)

**Finance Organizational Unit**

![Finance Organizational Unit](02-Active-Directory/screenshots/02-Finance-OU-Users.png)

**IT Organizational Unit**

![IT Organizational Unit](02-Active-Directory/screenshots/03-IT-OU-Users.png)

**Sales Organizational Unit**

![Sales Organizational Unit](02-Active-Directory/screenshots/04-Sales-OU-Users.png)

**Operations Organizational Unit**

![Operations Organizational Unit](02-Active-Directory/screenshots/05-Operations-OU-Users.png)

</details>

<details>
<summary>Departmental security groups (5 screenshots)</summary>

The group membership views show how users were assigned to department groups. Lab 6 records 12 HR memberships and 10 in each of the other four groups.

**HR Security Group Membership**

![HR Security Group Membership](03-Security-Groups/screenshots/01-HR-Security-Group-Members.png)

**Finance Security Group Membership**

![Finance Security Group Membership](03-Security-Groups/screenshots/02-Finance-Security-Group-Members.png)

**IT Security Group Membership**

![IT Security Group Membership](03-Security-Groups/screenshots/03-IT-Security-Group-Members.png)

**Sales Security Group Membership**

![Sales Security Group Membership](03-Security-Groups/screenshots/04-Sales-Security-Group-Members.png)

**Operations Security Group Membership**

![Operations Security Group Membership](03-Security-Groups/screenshots/05-Operations-Security-Group-Members.png)

</details>

<details>
<summary>NTFS, SMB, and authorization tests (5 screenshots)</summary>

The permissions screens show the NTFS and SMB settings used in Lab 7. The final two screenshots show the HR test user succeeding and the Finance test user being denied.

**HR NTFS Permissions**

![HR NTFS Permissions](04-Access-Control/screenshots/01-HR-NTFS-Permissions.png)

**HR Share Permissions**

![HR Share Permissions](04-Access-Control/screenshots/02-HR-Share-Permissions.png)

**Administrator Share Permissions**

![Administrator Share Permissions](04-Access-Control/screenshots/03-HR-Admin-Share-Permissions.png)

**HR Positive Access Test**

![HR Positive Access Test](04-Access-Control/screenshots/04-HR-Positive-Access-Test.png)

**Finance Negative Access Test**

![Finance Negative Access Test](04-Access-Control/screenshots/05-Finance-Negative-Access-Test.png)

</details>
