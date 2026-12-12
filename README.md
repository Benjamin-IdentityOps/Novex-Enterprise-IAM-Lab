# Novex Enterprise IAM Lab

## Introduction

I am a cybersecurity student learning Identity and Access Management (IAM) through hands-on practice.

Novex Enterprise IAM Lab is a fictional enterprise environment where I explore IAM technologies, practice real-world scenarios, document my configurations, troubleshoot problems and develop my technical skills.

This repository documents my learning journey, completed labs and ongoing projects.

[Architecture](#enterprise-architecture-gallery) · [Practical competencies](#practical-iam-competencies) · [Case studies](#featured-case-studies) · [Lab directory](#lab-directory) · [All 19 screenshots](#practical-evidence-gallery)

## Enterprise Architecture Gallery

[![Novex Enterprise IAM master architecture](architecture/diagrams/enterprise-iam.svg)](architecture/pages/enterprise-iam.md)

| Architecture view | Documentation |
| --- | --- |
| Enterprise IAM Architecture | [Technology ecosystem](architecture/pages/enterprise-iam.md) |
| Employee Lifecycle Architecture | [Proposed Joiner, Mover and Leaver](architecture/pages/employee-lifecycle.md) |
| Infrastructure and Network Architecture | [VMware and private access](architecture/pages/infrastructure-network.md) |
| Identity and Access Architecture | [Governance and access boundaries](architecture/pages/identity-access.md) |
| Endpoint and Device Architecture | [Endpoint readiness](architecture/pages/endpoints-devices.md) |
| IAM Service Desk Operations | [Fictional incidents and workflows](architecture/pages/service-desk.md) |
| Authentication and Federation | [Protocol training scope](architecture/pages/authentication-federation.md) |

[Gallery index](architecture/README.md) · [Architecture reference PDF](architecture/Novex-Architecture-Reference.pdf)

The gallery shows the lab setup and what I plan to practice next. Completed exercises and their evidence are listed below. Use the [practical evidence guide](architecture/Portfolio-Evidence.md) to document completed work under existing lab numbers.

## Practical IAM competencies

### Completed hands-on exercises

- **Active Directory and PowerShell.** Configured AD DS and used PowerShell to verify the domain and individual account attributes.
- **User provisioning and group-based access.** Organized **52 fictional employee accounts across five departmental OUs** and verified membership in five departmental security groups. [Provisioning evidence](02-Active-Directory/README.md#lab-5-active-directory-user-provisioning) · [Group verification](03-Security-Groups/README.md#lab-evidence)
- **NTFS and SMB authorization testing.** Configured departmental file access and verified both allowed and denied outcomes with separate lab accounts. See the featured case study below.

The linked lab notes and screenshots show what I tested and observed.

### Guided recovery exercise

I booted a copy of the domain controller VM and verified that Active Directory reported 52 employee accounts. Full system-state restoration and employee permission retesting in the current environment are deferred. [Read the recovery write-up](05-Migration-and-Recovery/README.md)

## Featured case studies

### Protecting the HR file share

I configured NTFS and SMB permissions to give HR employees access to their department’s share. I tested the policy using two lab accounts to verify that authorized access worked and cross-department access was blocked.

| Test account | Expected access | Observed result |
| --- | --- | --- |
| HR employee | Create, edit, and delete files in the HR share | All three actions succeeded |
| Finance employee | Deny access to the HR share | Windows denied access |

| HR employee: access allowed | Finance employee: access denied |
| --- | --- |
| [![HR employee authorized access test](04-Access-Control/screenshots/04-HR-Positive-Access-Test.png)](04-Access-Control/screenshots/04-HR-Positive-Access-Test.png) | [![Finance employee denied access to the HR share](04-Access-Control/screenshots/05-Finance-Negative-Access-Test.png)](04-Access-Control/screenshots/05-Finance-Negative-Access-Test.png) |

These screenshots show the original Lab 7 tests. [Read the full access-control lab](04-Access-Control/README.md) for the permission settings, test steps, and troubleshooting.

## Employee lifecycle management

**Planned.** The [lifecycle architecture](architecture/pages/employee-lifecycle.md) maps future Joiner, Mover and Leaver exercises. Future evidence will document what was provisioned, changed or removed and how the outcome was verified.

## IAM service desk operations

**Planned.** The [service desk architecture](architecture/pages/service-desk.md) outlines fictional incident and request scenarios. Future case notes will separate the initial symptom, investigation, resolution and verification from the prepared scenario.

## Lab directory

[Browse all 19 lab screenshots](#lab-screenshot-gallery)

| Lab | Work documented |
| --- | --- |
| [Lab 1 · Infrastructure setup](01-Infrastructure-Setup/README.md) | Windows Server installation, VMware networking, and initial domain controller configuration |
| [Lab 2 · Active Directory Domain Services](02-Active-Directory/README.md) | AD DS installation, creation of the lab forest, and PowerShell domain verification |
| [Lab 4 · Organizational unit design](02-Active-Directory/README.md#lab-4-active-directory-organizational-unit-structure) | Departmental OU hierarchy |
| [Lab 5 · User provisioning](02-Active-Directory/README.md#lab-5-active-directory-user-provisioning) | Creating employee identities, setting attributes, and verifying accounts with PowerShell |
| [Lab 6 · Security groups and RBAC](03-Security-Groups/README.md) | Five departmental security groups and membership verification |
| [Lab 7 · NTFS and SMB access control](04-Access-Control/README.md) | Share and file permissions with historical allow and deny tests |
| [Guided domain controller migration and recovery](05-Migration-and-Recovery/README.md) | Current environment, copied VM boot check, and deferred validation |

### Lab environment

| Component | Configuration |
| --- | --- |
| Domain controller | Windows Server domain controller |
| Domain | Isolated lab domain |
| VMware network | Private lab network |
| Employee accounts | 52 fictional users across five departmental OUs |

<a name="lab-screenshot-gallery"></a>

## Practical evidence gallery

Expand a section to view its screenshots.

<details>
<summary>Active Directory and user provisioning (9 screenshots)</summary>

![Novex Active Directory Domain Verification](02-Active-Directory/novex-domain-verification.png.png)

![Novex Organizational Unit Structure](02-Active-Directory/novex-ou-structure.png.png)

![Novex First Employee PowerShell Verification](02-Active-Directory/novex-first-user-powershell-verification.png.png)

![Fictional employee PowerShell verification](02-Active-Directory/Lab5-Ethan-Brooks-PowerShell-Verification.png)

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
