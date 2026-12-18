# Lab 7 – Access Control and Resource Permissions

Architecture Gallery · [04 — Identity & Access Management](../architecture/pages/identity-access.md) · [05 — Endpoint & Device Management](../architecture/pages/endpoints-devices.md) · [06 — Service Desk Operations](../architecture/pages/service-desk.md) · [07 — Authentication & Federation](../architecture/pages/authentication-federation.md)

## Project Overview

This lab demonstrates the implementation and validation of
group-based resource access control within the Novex
Enterprise IAM Lab.

The objective was to ensure that authorized HR employees
could access departmental resources while unauthorized
Finance employees were prevented from accessing them.

## Lab Objectives

- Implement NTFS permissions.
- Configure SMB share permissions.
- Apply the principle of least privilege.
- Integrate a Windows workstation with Active Directory.
- Validate domain authentication.
- Verify security group memberships.
- Perform positive and negative authorization testing.
- Troubleshoot identity and authentication issues.
- Document access control evidence.

## Lab Environment

| Component | Configuration |
|---|---|
| Organization | Novex Corporation |
| Active Directory Domain | novex.local |
| Domain Controller | IAM-DC01 |
| Server OS | Windows Server 2022 |
| Client Workstation | IAM-CLIENT01 |
| Client OS | Windows 10 Pro |
| Virtualization | VMware Workstation Pro |
| Directory Service | Active Directory Domain Services |
| Resource Protocol | SMB |
| File System | NTFS |

## Access Control Architecture

    Active Directory (novex.local)
                 |
        Departmental Security Groups
                 |
        +--------+---------+
        |                  |
    HR Employees     Finance Employees
        |                  |
    GG_HR_Employees  GG_Finance_Employees
        |                  |
        +--------+---------+
                 |
          HR Shared Folder
                 |
        +--------+---------+
        |                  |
    Access Granted     Access Denied

## Protected Resource

- Local folder: `C:\Novex-Shared\HR`
- Network share: `\\IAM-DC01\HR`
- Authorized employee group: `GG_HR_Employees`

The resource was hosted on the domain controller for
lab purposes. A dedicated file server would be more
appropriate in a production environment.

## NTFS Permissions

Inheritance was disabled after converting inherited
permissions into explicit permissions.

Unnecessary permission entries were removed to restrict
access to authorized security principals.

| Security Principal | Permission |
|---|---|
| SYSTEM | Full Control |
| Administrators | Full Control |
| GG_HR_Employees | Modify |

## SMB Share Permissions

| Security Principal | Permission |
|---|---|
| Administrators | Full Control |
| GG_HR_Employees | Change and Read |
| Everyone | Removed |

Both NTFS and SMB share permissions were configured
to enforce restricted network resource access.

## Test Identities

| Employee | Department | Security Group |
|---|---|---|
| Olivia Carter | HR | GG_HR_Employees |
| James Bryant | Finance | GG_Finance_Employees |

## Positive Authorization Testing

Olivia Carter successfully authenticated to the domain
and accessed the HR shared folder.

The following operations were successfully validated:

- Open the HR shared folder.
- Create a test file.
- Read the test file.
- Modify and save the test file.
- Delete the test file.

Result: PASSED

## Negative Authorization Testing

James Bryant successfully authenticated to the domain.

His Finance security group membership was verified,
and the HR security group was absent from his access
token based on the membership verification performed.

An attempt to access the HR shared folder resulted
in a permission denied message.

Result: PASSED

## Access Validation Results

| Test | Expected Result | Actual Result | Status |
|---|---|---|---|
| HR authentication | Successful | Successful | PASS |
| HR folder access | Granted | Granted | PASS |
| HR file creation | Allowed | Allowed | PASS |
| HR file modification | Allowed | Allowed | PASS |
| HR file deletion | Allowed | Allowed | PASS |
| Finance authentication | Successful | Successful | PASS |
| Finance HR folder access | Denied | Denied | PASS |

## Guided Troubleshooting and Learning Experience

During this lab, I encountered several technical challenges
that provided opportunities to develop my troubleshooting
and problem-solving skills.

As a beginner IAM practitioner, I completed these
troubleshooting exercises with step-by-step technical
guidance while developing my understanding of the
underlying technologies.

| Challenge | Guided Exercise | Outcome |
|---|---|---|
| Client network connectivity | Configured a host-only network adapter | Connectivity established |
| Active Directory DNS configuration | Configured the client to use the domain controller for DNS | Domain discovery successful |
| Intermittent DNS timeouts | Practiced DNS and network diagnostic commands | Further investigation required |
| SID name resolution | Learned how to compare security identifiers and verify domain connectivity | Name resolution recovered during testing |
| Disabled Finance account | Enabled the test account through ADUC | Resolved |
| Finance authentication failure | Verified the username and performed a password reset | Authentication successful |

### Learning Outcomes

- Developed a foundational understanding of Active Directory
  troubleshooting.
- Practiced basic network and DNS diagnostic commands.
- Learned the importance of verifying account status and
  security group memberships.
- Developed an understanding of domain authentication
  and connectivity.
- Learned how to validate corrective actions through
  practical testing.

### Areas for Continued Development

- Independent DNS troubleshooting.
- Active Directory network configuration.
- Domain secure channel troubleshooting.
- Interpretation of diagnostic command outputs.
- Root cause analysis.

My goal is to repeat these exercises independently as
my technical knowledge and troubleshooting confidence
improve.

The intermittent DNS issue remains unresolved, although
it did not prevent successful completion of the
authorization tests.

## Diagnostic Tools and Commands

- Active Directory Users and Computers
- Windows File Explorer
- Advanced Security Settings
- VMware Workstation Pro
- Command Prompt
- Windows PowerShell

Commands used during verification:

- `ipconfig /all`
- `ping`
- `nslookup`
- `hostname`
- `whoami`
- `whoami /groups`
- `nltest`
- `Test-NetConnection`
- `Test-ComputerSecureChannel`
- `Get-ADGroup`

## IAM and Security Concepts Demonstrated

- Authentication and authorization
- Principle of least privilege
- Group-based access control
- Departmental access segregation
- Security identifiers (SIDs)
- Windows access tokens
- Access Control Lists (ACLs)
- Access Control Entries (ACEs)
- Permission inheritance
- Explicit and inherited permissions
- Implicit deny
- Identity verification
- Account enablement
- Password reset and recovery
- Positive and negative authorization testing
- Post-remediation validation
- Security audit evidence

## Lab Evidence

### 1. HR NTFS Permissions

![HR NTFS Permissions](screenshots/01-HR-NTFS-Permissions.png)

### 2. HR Share Permissions

![HR Share Permissions](screenshots/02-HR-Share-Permissions.png)

### 3. Administrator Share Permissions

![Administrator Share Permissions](screenshots/03-HR-Admin-Share-Permissions.png)

### 4. Positive Authorization Test

![HR Positive Access Test](screenshots/04-HR-Positive-Access-Test.png)

### 5. Negative Authorization Test

![Finance Negative Access Test](screenshots/05-Finance-Negative-Access-Test.png)

## Skills Demonstrated

- Active Directory administration
- Identity and access management
- Security group administration
- Windows resource permission management
- Domain workstation integration
- Authentication troubleshooting
- Access control implementation
- Authorization validation
- Technical documentation
- Security evidence collection

## Conclusion

This lab successfully demonstrated group-based access
control within an Active Directory environment.

Authorized HR employees were granted the required
resource permissions, while the unauthorized Finance
test identity was denied access.

The implementation demonstrates practical application
of least privilege, departmental access segregation,
and access control validation.

## Lab Status

- Access control implementation: Complete
- Positive authorization testing: Passed
- Negative authorization testing: Passed
- Intermittent DNS root cause investigation: Open

Part of the Novex Enterprise IAM Lab portfolio.
