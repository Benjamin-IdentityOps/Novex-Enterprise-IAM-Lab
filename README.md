# Novex Enterprise IAM Lab

## Project Overview

A hands-on, guided Identity and Access Management (IAM) learning portfolio for a fictional organization, Novex. The lab simulates foundational IAM analyst and engineer tasks in an isolated Active Directory environment. Exercises were completed with step-by-step guidance; independent scripting and troubleshooting remain development goals.

## Project Objectives

- Build and administer an Active Directory domain.
- Provision and verify fictional identities and departmental security groups.
- Apply least privilege through group-based resource permissions.
- Validate authentication and authorization with positive and negative tests.
- Develop independent PowerShell, identity lifecycle and formal RBAC skills in future exercises.

## Lab Environment

| Component | Configuration |
|---|---|
| Virtualization | VMware Workstation Pro |
| Domain controller | IAM-DC01, Windows Server 2022 |
| Domain | novex.local |
| Domain controller IP | 192.168.185.10 |
| Lab network | VMnet1 (Host-only) |
| Domain client | IAM-CLIENT01, Windows 10 Pro |
| Organization | Novex (fictional) |

## Completed Milestones and Lab Navigation

Folder numbers identify portfolio sections; lesson numbers identify the original learning sequence.

| Section | Lessons | Status |
|---|---|---|
| [Infrastructure setup](01-Infrastructure-Setup/README.md) | Lab 01 | Complete |
| [Active Directory](02-Active-Directory/README.md) | Domain deployment, Labs 4–5 | Complete |
| [Security groups](03-Security-Groups/README.md) | Lab 6 | Complete |
| [Access control](04-Access-Control/README.md) | Lab 7 | Authorization tests passed |

## Identity and Access Summary

| Department | Accounts | Global security group |
|---|---:|---|
| HR | 12 | GG_HR_Employees |
| Finance | 10 | GG_Finance_Employees |
| IT | 10 | GG_IT_Employees |
| Sales | 10 | GG_Sales_Employees |
| Operations | 10 | GG_Operations_Employees |
| **Total** | **52** | **5 groups** |

The 52 accounts include 50 bulk-provisioned fictional identities and two earlier accounts. Bulk accounts were initially disabled; selected test identities were enabled as needed.

Lab 7 configured NTFS and SMB permissions for the HR share. The HR test identity successfully accessed and modified files; the authenticated Finance test identity was denied access. This is a foundation for RBAC, not a complete enterprise RBAC implementation.

## Skills Practiced

Active Directory administration, identity provisioning, security groups, account verification, PowerShell-assisted administration, least privilege, resource permissions, authorization testing and technical documentation.

## Upcoming Labs and Open Issues

- Investigate intermittent DNS and domain connectivity symptoms; root cause remains open.
- Practice independent PowerShell scripting and troubleshooting.
- Expand identity lifecycle exercises and formal RBAC design.

## Project Status

In progress — documented through Lab 7. All employee identities are fictional. The Windows 10 client is a lab-only system; standard support has ended. Review evidence for sensitive information before public release.
