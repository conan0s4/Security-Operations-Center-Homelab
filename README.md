<h1 align="center">Budget-Friendly SOC Lab</h1>
<h3>Why this lab?</h3>
<br>
<blockquote>
This project demonstrates how to build a functional SOC lab using a single Windows laptop and one Kali Linux VM. The goal is to maximize hands-on learning with limited hardware while exploring endpoint monitoring, detection engineering, and incident investigation using Wazuh.
</blockquote>

---

![Architecture](images/Lab-Architecture.png)

---

## Technology Stack

- Windows 11
- VirtualBox
- Docker Desktop
- Wazuh
- Wazuh Agent
- Sysmon
- Kali Linux

---

## Objectives

- Deploy a centralized security monitoring environment
- Configure endpoint telemetry collection
- Simulate attacker techniques
- Detect and analyze security events
- Document attack scenarios and investigations

---

## Implemented Simulations

- [x] ssh BruteForce Attack (T1110)
* [ ] SSH Brute-Force Attack
* [ ] RDP Brute-Force Attack
* [ ] Windows Account Brute-Force / Password Spraying
* [ ] Malicious PowerShell Execution
* [ ] Command Shell Execution
* [ ] Suspicious Process Creation
* [ ] LOLBin Abuse
* [ ] Windows Defender Exclusion Modification
* [ ] Scheduled Task Persistence
* [ ] Registry Run Keys Persistence
* [ ] New Local User Creation
* [ ] Privilege Escalation via Misconfigured Service
* [ ] Windows Service Creation
* [ ] Suspicious Service Modification
* [ ] Process Injection
* [ ] Credential Dumping
* [ ] LSASS Access
* [ ] Browser Credential Theft
* [ ] File and Directory Discovery
* [ ] System Information Discovery
* [ ] Account Discovery
* [ ] Network Configuration Discovery
* [ ] Network Service Scanning
* [ ] SMB Enumeration
* [ ] Remote PowerShell Activity
* [ ] WMI Execution
* [ ] PsExec-style Remote Execution
* [ ] Suspicious DNS Activity
* [ ] Suspicious HTTP Beaconing
* [ ] Malware Download via PowerShell
* [ ] Malware Download via BITSAdmin
* [ ] Suspicious File Creation
* [ ] Masquerading
* [ ] Double-Extension File Execution
* [ ] Archive Extraction
* [ ] Data Staging
* [ ] File Collection
* [ ] Sensitive File Access
* [ ] Data Exfiltration Simulation
* [ ] USB Device Activity
* [ ] Windows Event Log Clearing
* [ ] PowerShell History Clearing
* [ ] File Deletion / Evidence Destruction
* [ ] Windows Firewall Modification
* [ ] Windows Defender Tampering
* [ ] Security Tool Discovery
* [ ] Antivirus Detection Simulation
* [ ] Phishing Attachment Investigation
* [ ] Malicious Office Macro Simulation
* [ ] Suspicious Scheduled PowerShell
* [ ] Persistence + Execution Chain
* [ ] Initial Access → Execution → Persistence
* [ ] Brute Force → Successful Login → Discovery
* [ ] Initial Access → Credential Access → Lateral Movement
* [ ] Malware Execution → C2 → Persistence
* [ ] Defense Evasion → Credential Access → Collection
* [ ] Ransomware Behavior Simulation
* [ ] Insider Threat / Suspicious File Collection
* [ ] Compromised Account Investigation
* [ ] Full Attack-Chain Investigation


---

### To do's

- [x] initial setup
- [x] agent setup
- [x] sysmon setup in windows
- [x] agent-setup update
- [x] Configure Wazuh to Collect Sysmon Logs
- [x] Temporary solution (manually changing server ip addr on agent & using bridge network setup for kali vm) 
- [ ] Rebuild Lab plan (resolve agent-server communication & limited storage) - using cloud 
- [ ] Rebuild Lab Update
      
