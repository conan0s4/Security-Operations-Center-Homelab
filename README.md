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

- [ ] ssh BruteForce Attack (T1110)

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
      
