# Novex Enterprise IAM Lab

A hands-on identity and access management lab for Novex, a fictional organization. The lab uses Windows Server 2022, Active Directory Domain Services, DNS, VMware Workstation Pro, and PowerShell to practice identity provisioning and access administration.

## Lab directory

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

### Selected lab screenshots

**Active Directory OU structure**

![Novex departmental OU structure in Active Directory Users and Computers](02-Active-Directory/novex-ou-structure.png.png)

**Departmental security group membership**

![Membership of the Finance security group in Active Directory](03-Security-Groups/screenshots/02-Finance-Security-Group-Members.png)

**Lab 7 authorization test**

![Historical Lab 7 test showing access denied to a Finance user attempting to open the HR share](04-Access-Control/screenshots/05-Finance-Negative-Access-Test.png)

## Current lab environment

| Component | Configuration |
| --- | --- |
| Domain controller | `IAM-DC02` |
| Domain | `novex.local` |
| Lab IPv4 address | `192.168.185.11` |
| VMware network | `Novex-Recovery-LAN` |
| Employee accounts | 52 fictional users across five departmental OUs |

The guided recovery exercise verified that a copied DC02 VM boots and that Active Directory reports 52 employee accounts. Full system-state restoration and employee permission retesting on the current DC02 environment are deferred. Earlier lab pages and screenshots record the environment and results from their original exercises.
