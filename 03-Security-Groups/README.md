# Lab 6 — Active Directory Security Groups

## Project Overview

This lab documents the creation and management of five departmental Global Security Groups in the Novex Enterprise IAM environment.

### Lab Environment

- **Domain:** novex.local
- **Domain Controller:** IAM-DC01
- **Operating System:** Windows Server 2022
- **Management Tool:** Active Directory Users and Computers (ADUC)

### Security Groups Created

| Department | Security Group | Members |
|---|---|---:|
| Human Resources | GG_HR_Employees | 12 |
| Finance | GG_Finance_Employees | 10 |
| Information Technology | GG_IT_Employees | 10 |
| Sales | GG_Sales_Employees | 10 |
| Operations | GG_Operations_Employees | 10 |
| **Total** | **5 Security Groups** | **52** |

### Skills Practiced

- Creating Active Directory Global Security Groups.
- Managing security group membership.
- Adding multiple users to security groups.
- Verifying group membership using ADUC.
- Identifying and excluding unintended directory objects during group membership changes.

### Security Considerations

All employee accounts are fictional and used for educational purposes.

Security group membership has been configured and verified. Resource permissions were outside Lab 6 scope; the HR resource was configured in [Lab 7](../04-Access-Control/README.md).



### Lab Evidence

The following screenshots document the verified membership of five departmental Global Security Groups in Active Directory.

#### 1. Human Resources — 12 Members
![HR Security Group Membership](screenshots/01-HR-Security-Group-Members.png)

#### 2. Finance — 10 Members
![Finance Security Group Membership](screenshots/02-Finance-Security-Group-Members.png)

#### 3. Information Technology — 10 Members
![IT Security Group Membership](screenshots/03-IT-Security-Group-Members.png)

#### 4. Sales — 10 Members
![Sales Security Group Membership](screenshots/04-Sales-Security-Group-Members.png)

#### 5. Operations — 10 Members
![Operations Security Group Membership](screenshots/05-Operations-Security-Group-Members.png)

### Verification Summary

- Total security groups created: 5
- Total group memberships verified: 52
- Group scope: Global
- Group type: Security
- Resource permissions: Outside Lab 6 scope; see Lab 7

## Learning Context

Group creation and membership verification were completed with step-by-step guidance. Membership alone does not grant resource access.
