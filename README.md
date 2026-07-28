# Cyber Security Complete Project Report & Portfolio

**Author:** Bhavana Poojala  
**Academic Session:** Batch 2  
**Domain:** Cyber Security, Network Reconnaissance & Web Application Penetration Testing  
**Repository:** [https://github.com/bhavanapoojala/cyber-security](https://github.com/bhavanapoojala/cyber-security)

---

## 📄 Deliverable Overview

This repository contains the complete, consolidated Cyber Security Project Report compiled into a single PDF document:

👉 **[`Cyber_Security_Complete_Project_Report_Bhavana_Poojala.pdf`](./Cyber_Security_Complete_Project_Report_Bhavana_Poojala.pdf)**

---

## 📌 Contents of the Unified Project Report

### 🔹 Section I: Cyber Security Minor Project
**Network Reconnaissance and Security Assessment** *(Skillentrix Technologies)*
- **Objective & Scope:** Isolated lab network reconnaissance, port scanning, service enumeration, OS fingerprinting, and risk analysis.
- **Tools Used:** Kali Linux, Nmap, Wireshark, Netdiscover.
- **Target Environment:** VirtualBox Internal Network (`labnet`, 192.168.56.0/24), Metasploitable2 (`192.168.56.101`).
- **Scan Results & Findings:**
  - Netdiscover host discovery & Nmap ping sweep.
  - Full TCP port scan (`-p- -T4`) & service version detection (`-sV -sC`).
  - OS fingerprinting (Linux 2.6.x kernel, ICMP TTL ~64).
  - Wireshark TCP 3-way handshake SYN/SYN-ACK packet analysis.
- **Risk Analysis & Remediation:** Mitigation for vsftpd 2.3.4 backdoor, cleartext Telnet, outdated OpenSSH, Samba 3.x, MySQL 5.0.51a, and unencrypted Apache 2.2.8.

---

### 🔹 Section II: Cyber Security Capstone Major Project
**Complete Security Audit & Vulnerability Assessment of OWASP Juice Shop**
- **Part 1: Executive Audit Report**
  - Abstract & 5-Phase OWASP WSTG v4.2 / NIST SP 800-115 Methodology.
  - Detailed findings for VULN-01 to VULN-05 (SQL Injection, Broken Access Control, Reflected XSS, Directory Listing, Insecure JWT).
- **Part 2: Vulnerability Severity Matrix**
  - Quantitative matrix mapped to OWASP Top 10 (2021) & CVSS v3.1 scoring.
  - Severity breakdown: Critical (1), High (3), Medium (3).
  - Prioritized remediation timeline (P1, P2, P3).
- **Part 3: Proof of Concept (PoC) & Lab Evidence**
  - Raw HTTP Request/Response logs intercepted in Burp Suite Proxy.
  - Step-by-step exploitation procedures for Admin Authentication Bypass (`' OR 1=1 --`), API data exposure (`/api/Users`), XSS execution, and confidential backup coupon code extraction (`/ftp/coupons_2013.md.bak`).
- **Part 4: Presentation Deck & Viva Voce Guide**
  - Structured 7-slide presentation deck layout.
  - Comprehensive Examiner Preparation QA covering SQLi vs XSS, Burp Suite proxy mechanics, prepared statements, CVSS metrics, and Broken Access Control.

---

## 🛠️ Tools & Technologies
- **Operating Systems:** Kali Linux 2024.1, Windows
- **Scanning & Interception:** Nmap, Netdiscover, Wireshark, Burp Suite Community Edition, OWASP ZAP
- **Target Tech Stack:** Node.js, Express REST API, Angular 15 SPA, SQLite (Sequelize ORM), Metasploitable2
- **Document Processing:** HTML5, CSS3, MS Edge Headless PDF Engine

---

## 👤 Author & Credentials
- **Student Name:** Bhavana Poojala
- **Course:** Cyber Security Minor & Capstone Major Projects (Batch 2)
- **Year:** 2026
