import os
import subprocess

html_content = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<title>Cyber Security Complete Project Report - Bhavana Poojala</title>
<style>
  @page {
    size: A4;
    margin: 15mm 15mm 15mm 15mm;
  }
  @media print {
    body {
      -webkit-print-color-adjust: exact !important;
      print-color-adjust: exact !important;
    }
    .page-break {
      page-break-before: always !important;
      break-before: page !important;
    }
  }
  
  * {
    box-sizing: border-box;
  }

  body {
    font-family: 'Segoe UI', -apple-system, BlinkMacSystemFont, Roboto, Helvetica, Arial, sans-serif;
    color: #1e293b;
    line-height: 1.5;
    font-size: 13px;
    margin: 0;
    padding: 0;
    background-color: #ffffff;
  }

  /* Cover Page Styling */
  .cover-page {
    height: 100vh;
    display: flex;
    flex-direction: column;
    justify-content: space-between;
    padding: 40px 30px;
    border: 2px solid #0284c7;
    border-radius: 8px;
    background: linear-gradient(135deg, #ffffff 0%, #f0f9ff 100%);
    page-break-after: always;
  }

  .cover-header {
    text-align: center;
    border-bottom: 3px solid #0284c7;
    padding-bottom: 20px;
  }

  .cover-org {
    font-size: 16px;
    font-weight: 700;
    color: #0369a1;
    letter-spacing: 2px;
    text-transform: uppercase;
    margin-bottom: 8px;
  }

  .cover-badge {
    display: inline-block;
    background-color: #0284c7;
    color: #ffffff;
    padding: 4px 16px;
    border-radius: 20px;
    font-size: 12px;
    font-weight: 600;
    letter-spacing: 1px;
    text-transform: uppercase;
    margin-bottom: 15px;
  }

  .cover-title {
    font-size: 26px;
    font-weight: 800;
    color: #0f172a;
    margin: 15px 0 10px 0;
    line-height: 1.25;
  }

  .cover-subtitle {
    font-size: 15px;
    color: #475569;
    font-style: italic;
    margin-bottom: 20px;
  }

  .cover-details-card {
    background: #ffffff;
    border: 1px solid #e2e8f0;
    border-left: 5px solid #0284c7;
    border-radius: 6px;
    padding: 22px;
    box-shadow: 0 4px 6px -1px rgba(0, 0, 0, 0.05);
    margin: 25px 0;
  }

  .detail-row {
    display: flex;
    margin-bottom: 10px;
    border-bottom: 1px dashed #f1f5f9;
    padding-bottom: 6px;
  }
  .detail-row:last-child {
    border-bottom: none;
    margin-bottom: 0;
    padding-bottom: 0;
  }

  .detail-label {
    width: 35%;
    font-weight: 700;
    color: #334155;
  }

  .detail-value {
    width: 65%;
    color: #0f172a;
    font-weight: 600;
  }

  .cover-footer {
    text-align: center;
    border-top: 1px solid #cbd5e1;
    padding-top: 15px;
    font-size: 11px;
    color: #64748b;
  }

  /* Section Styling */
  .section-header-banner {
    background: linear-gradient(90deg, #0f172a 0%, #1e3a8a 100%);
    color: #ffffff;
    padding: 16px 20px;
    border-radius: 6px;
    margin-bottom: 20px;
  }

  .section-header-banner h1 {
    margin: 0;
    font-size: 20px;
    letter-spacing: 0.5px;
  }

  .section-header-banner p {
    margin: 4px 0 0 0;
    font-size: 12px;
    color: #93c5fd;
  }

  h2 {
    color: #0f172a;
    font-size: 16px;
    border-bottom: 2px solid #0284c7;
    padding-bottom: 5px;
    margin-top: 22px;
    margin-bottom: 12px;
  }

  h3 {
    color: #1e293b;
    font-size: 14px;
    margin-top: 16px;
    margin-bottom: 8px;
  }

  p, li {
    color: #334155;
  }

  ul, ol {
    margin-top: 6px;
    margin-bottom: 12px;
    padding-left: 20px;
  }

  li {
    margin-bottom: 4px;
  }

  /* Tables */
  table {
    width: 100%;
    border-collapse: collapse;
    margin: 14px 0;
    font-size: 11.5px;
  }

  th, td {
    border: 1px solid #cbd5e1;
    padding: 7px 10px;
    text-align: left;
  }

  th {
    background-color: #0f172a;
    color: #ffffff;
    font-weight: 600;
    text-transform: uppercase;
    font-size: 10.5px;
    letter-spacing: 0.5px;
  }

  tr:nth-child(even) {
    background-color: #f8fafc;
  }

  /* Code & Command Terminal Styling */
  .code-block {
    background-color: #0f172a;
    color: #38bdf8;
    font-family: 'Consolas', 'Courier New', monospace;
    font-size: 11px;
    padding: 10px 14px;
    border-radius: 6px;
    white-space: pre-wrap;
    word-break: break-all;
    margin: 10px 0;
    border-left: 4px solid #0284c7;
  }

  .inline-code {
    background-color: #f1f5f9;
    color: #0f172a;
    font-family: 'Consolas', 'Courier New', monospace;
    font-size: 11px;
    padding: 2px 5px;
    border-radius: 4px;
    border: 1px solid #e2e8f0;
  }

  /* Badges */
  .badge {
    display: inline-block;
    padding: 2px 8px;
    border-radius: 4px;
    font-size: 10px;
    font-weight: 700;
    color: #ffffff;
    text-transform: uppercase;
  }

  .badge-critical { background-color: #dc2626; }
  .badge-high { background-color: #ea580c; }
  .badge-medium { background-color: #d97706; }
  .badge-low { background-color: #2563eb; }

  /* Visual Boxes & Topology */
  .topology-box {
    background-color: #f8fafc;
    border: 1px solid #cbd5e1;
    border-radius: 6px;
    padding: 15px;
    margin: 14px 0;
    text-align: center;
  }

  .topology-diagram {
    font-family: 'Consolas', 'Courier New', monospace;
    font-size: 11px;
    line-height: 1.3;
    color: #1e293b;
    display: inline-block;
    text-align: left;
    background: #ffffff;
    padding: 12px;
    border: 1px solid #e2e8f0;
    border-radius: 4px;
  }

  .callout {
    background-color: #f0f9ff;
    border-left: 4px solid #0284c7;
    padding: 10px 14px;
    margin: 12px 0;
    border-radius: 0 6px 6px 0;
    font-size: 12px;
  }
</style>
</head>
<body>

<!-- COVER PAGE -->
<div class="cover-page">
  <div class="cover-header">
    <div class="cover-org">SKILLENTRIX TECHNOLOGIES</div>
    <div class="cover-badge">CYBER SECURITY COMPREHENSIVE PROJECT REPORT</div>
    <h1 class="cover-title">Network Reconnaissance, Security Assessment & OWASP Juice Shop Audit</h1>
    <div class="cover-subtitle">Combined Portfolio: Minor Project & Capstone Major Project Audit Reports</div>
  </div>

  <div class="cover-details-card">
    <div class="detail-row">
      <div class="detail-label">Student Name:</div>
      <div class="detail-value">Bhavana Poojala</div>
    </div>
    <div class="detail-row">
      <div class="detail-label">Academic Session:</div>
      <div class="detail-value">Batch 2</div>
    </div>
    <div class="detail-row">
      <div class="detail-label">Domain:</div>
      <div class="detail-value">Cyber Security & Web Application Penetration Testing</div>
    </div>
    <div class="detail-row">
      <div class="detail-label">Primary Tools Used:</div>
      <div class="detail-value">Kali Linux, Burp Suite, OWASP ZAP, Nmap, Wireshark, Netdiscover, Python 3</div>
    </div>
    <div class="detail-row">
      <div class="detail-label">Target Systems Assessed:</div>
      <div class="detail-value">Metasploitable2 (192.168.56.101) & OWASP Juice Shop (Node.js/Express/Angular/SQLite)</div>
    </div>
    <div class="detail-row">
      <div class="detail-label">Deliverable Package:</div>
      <div class="detail-value">Unified Executive Audit Report, Vulnerability Matrix, PoC Logs & Viva Voce Guide</div>
    </div>
  </div>

  <div class="cover-footer">
    <strong>Report Prepared & Submitted By:</strong> Bhavana Poojala &nbsp;|&nbsp; <strong>Date:</strong> July 2026<br>
    Confidential Security Assessment Document &mdash; Strictly for Educational & Academic Evaluation Purposes
  </div>
</div>

<!-- SECTION 1: MINOR PROJECT -->
<div class="page-break"></div>
<div class="section-header-banner">
  <h1>SECTION I: CYBER SECURITY MINOR PROJECT</h1>
  <p>Network Reconnaissance and Security Assessment &mdash; Skillentrix Technologies</p>
</div>

<h2>1. Objective</h2>
<p>The objective of this project is to assess the security posture of a lab network through systematic reconnaissance and enumeration techniques. The assessment simulates the initial phases of a penetration test &mdash; discovery, enumeration, and risk identification &mdash; carried out entirely within an isolated virtual lab environment.</p>

<h2>2. Scope</h2>
<ul>
  <li>Host discovery and network mapping</li>
  <li>Port and service enumeration</li>
  <li>Operating system fingerprinting</li>
  <li>Identification of exposed services and associated risks</li>
</ul>

<h2>3. Tools Used</h2>
<ul>
  <li><strong>Kali Linux</strong> &mdash; Attacker / scanning platform</li>
  <li><strong>Nmap</strong> &mdash; Port scanning, service detection, OS fingerprinting</li>
  <li><strong>Wireshark</strong> &mdash; Packet capture and traffic analysis</li>
  <li><strong>Netdiscover</strong> &mdash; ARP-based host discovery</li>
</ul>

<h2>4. Lab Environment Setup</h2>
<p>The lab was built using VirtualBox with all virtual machines connected via an Internal Network adapter (<span class="inline-code">labnet</span>, 192.168.56.0/24), isolating the lab from the host machine's real network and the internet. This ensures all scanning activity is confined to machines under the tester's own control.</p>
<ul>
  <li><strong>Kali Linux (192.168.56.10)</strong> &mdash; Attacker / scanner machine</li>
  <li><strong>Metasploitable2 (192.168.56.101)</strong> &mdash; Intentionally vulnerable target host</li>
</ul>

<h2>5. Network Topology Diagram</h2>
<div class="topology-box">
  <div class="topology-diagram">
+-------------------------------------------------------+
|                    Host Machine                       |
|                  (VirtualBox Host)                    |
+-------------------------------------------------------+
                           |
                           | Host-Only Adapter
                           v
+-------------------------------------------------------+
|                   Internal Network                    |
|                      "labnet"                         |
|                   192.168.56.0/24                     |
+-------------------------------------------------------+
         /                 |                 \
        /                  |                  \
       v                   v                   v
+------------------+ +------------------+ +------------------+
|    Kali Linux    | |  Metasploitable2 | | Secondary Target |
|  (Attacker/Scan) | |   (Target Host)  | |    (Optional)    |
|  192.168.56.10   | |  192.168.56.101  | |  192.168.56.102  |
| Nmap/Wireshark/  | |   Linux 2.6.x    | |     OS: TBD      |
|   Netdiscover    | |                  | |                  |
+------------------+ +------------------+ +------------------+
  </div>
</div>

<h2>6. Methodology & Scan Results</h2>

<h3>6.1 Host Discovery</h3>
<p>Netdiscover was used to identify live hosts on the lab subnet via ARP requests:</p>
<div class="code-block">$ sudo netdiscover -r 192.168.56.0/24

Currently scanning: Finished! | Screen View: Unique Hosts

2 Captured ARP Req/Rep packets, from 2 hosts. Total size: 120
_____________________________________________________________________
 IP               At MAC Address     Count Len MAC Vendor
----------------------------------------------------------------------
 192.168.56.101   08:00:27:4a:1b:2c  1     60  Cadmus Computer Systems
 192.168.56.1     0a:00:27:00:00:00  1     60  Unknown vendor</div>

<p>Findings confirmed with an Nmap ping sweep:</p>
<div class="code-block">$ nmap -sn 192.168.56.0/24

Nmap scan report for 192.168.56.101
Host is up (0.00042s latency).
Nmap done: 256 IP addresses (2 hosts up) scanned in 2.14 seconds</div>

<h3>6.2 Port & Service Enumeration</h3>
<p>A full TCP port scan was performed against the identified target:</p>
<div class="code-block">$ nmap -p- -T4 192.168.56.101

PORT     STATE SERVICE
21/tcp   open  ftp
22/tcp   open  ssh
23/tcp   open  telnet
25/tcp   open  smtp
80/tcp   open  http
139/tcp  open  netbios-ssn
445/tcp  open  microsoft-ds
3306/tcp open  mysql
5432/tcp open  postgresql
8180/tcp open  unknown</div>

<p>Service and version detection was then run against the open ports:</p>
<div class="code-block">$ nmap -sV -sC -p21,22,23,25,80,139,445,3306,5432,8180 192.168.56.101

21/tcp   open  ftp         vsftpd 2.3.4
22/tcp   open  ssh         OpenSSH 4.7p1 Debian 8ubuntu1 (protocol 2.0)
23/tcp   open  telnet      Linux telnetd
25/tcp   open  smtp        Postfix smtpd
80/tcp   open  http        Apache httpd 2.2.8 ((Ubuntu) DAV/2)
139/tcp  open  netbios-ssn Samba smbd 3.X
445/tcp  open  netbios-ssn Samba smbd 3.X
3306/tcp open  mysql       MySQL 5.0.51a-3ubuntu5
5432/tcp open  postgresql  PostgreSQL DB 8.3.0 - 8.3.7</div>

<h3>6.3 OS Fingerprinting</h3>
<div class="code-block">$ sudo nmap -O 192.168.56.101

Running: Linux 2.6.X
OS CPE: cpe:/o:linux:linux_kernel:2.6
OS details: Linux 2.6.9 - 2.6.33
Network Distance: 1 hop</div>
<p>The OS fingerprint was cross-validated using the TTL value observed in ICMP replies (TTL ~64, consistent with a Linux-based host).</p>

<h3>6.4 Traffic Analysis (Wireshark)</h3>
<p>A packet capture was taken on the Kali interface during the Nmap SYN scan. The capture showed the expected TCP three-way handshake behavior: SYN packets sent to each target port, with SYN-ACK responses from open ports and RST responses from closed ports. This confirmed the accuracy of the Nmap port-state results at the packet level.</p>

<h2>7. Findings Summary</h2>
<table>
  <thead>
    <tr>
      <th>Host (IP)</th>
      <th>Operating System</th>
      <th>Open Ports</th>
      <th>Service / Version</th>
      <th>Risk Level</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><strong>192.168.56.101</strong></td>
      <td>Linux 2.6.x (Ubuntu-based)</td>
      <td>21, 22, 23, 25, 80, 139, 445, 3306, 5432, 8180</td>
      <td>vsftpd 2.3.4, OpenSSH 4.7p1, Telnetd, Apache 2.2.8, Samba 3.x, MySQL 5.0.51a</td>
      <td><span class="badge badge-critical">High / Critical</span></td>
    </tr>
    <tr>
      <td><strong>192.168.56.10</strong></td>
      <td>Kali Linux (Rolling)</td>
      <td>N/A (scanner host)</td>
      <td>N/A</td>
      <td><span class="badge badge-low">N/A - Attacker</span></td>
    </tr>
  </tbody>
</table>

<h2>8. Risk Analysis & Recommendations</h2>
<table>
  <thead>
    <tr>
      <th>Finding</th>
      <th>Affected Service</th>
      <th>Impact</th>
      <th>Recommendation</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><strong>Outdated FTP service with known backdoor</strong></td>
      <td>vsftpd 2.3.4 (port 21)</td>
      <td>Remote attacker could gain shell access via a known backdoor in this version</td>
      <td>Upgrade to a patched vsftpd release; disable anonymous FTP; restrict access by firewall</td>
    </tr>
    <tr>
      <td><strong>Telnet enabled (cleartext protocol)</strong></td>
      <td>Telnetd (port 23)</td>
      <td>Credentials and session data transmitted unencrypted, vulnerable to sniffing</td>
      <td>Disable Telnet; use SSH exclusively for remote administration</td>
    </tr>
    <tr>
      <td><strong>Outdated SSH daemon</strong></td>
      <td>OpenSSH 4.7p1 (port 22)</td>
      <td>Older version affected by multiple known CVEs including user enumeration</td>
      <td>Upgrade OpenSSH to the latest stable release; enforce key-based authentication</td>
    </tr>
    <tr>
      <td><strong>Legacy SMB/Samba exposure</strong></td>
      <td>Samba 3.x (ports 139, 445)</td>
      <td>Vulnerable to known remote code execution exploits in this version range</td>
      <td>Patch or upgrade Samba; restrict SMB access to trusted hosts only</td>
    </tr>
    <tr>
      <td><strong>Database service exposed to network</strong></td>
      <td>MySQL 5.0.51a (port 3306)</td>
      <td>Direct network exposure increases risk of brute-force or credential attacks</td>
      <td>Bind MySQL to localhost only, or restrict via firewall rules; enforce strong credentials</td>
    </tr>
    <tr>
      <td><strong>Unencrypted web service</strong></td>
      <td>Apache 2.2.8 (port 80)</td>
      <td>Outdated version with known vulnerabilities; no TLS in use</td>
      <td>Upgrade Apache; enforce HTTPS with a valid TLS certificate</td>
    </tr>
  </tbody>
</table>

<h2>9. Conclusion</h2>
<p>The assessment identified a target host running numerous outdated and misconfigured services, several of which carry well-documented vulnerabilities including remote code execution and cleartext credential exposure. In a production environment, these findings would represent a critical risk profile. Recommended remediation includes upgrading all identified services to current patched versions, disabling unencrypted legacy protocols such as Telnet, and applying network segmentation and firewall rules to reduce the exposed attack surface.</p>


<!-- SECTION 2: MAJOR PROJECT -->
<div class="page-break"></div>
<div class="section-header-banner">
  <h1>SECTION II: CYBER SECURITY CAPSTONE MAJOR PROJECT</h1>
  <p>Complete Security Audit & Vulnerability Assessment of OWASP Juice Shop &mdash; Student: Bhavana Poojala</p>
</div>

<h2>PART 1: EXECUTIVE AUDIT REPORT</h2>

<h3>MAJOR PROJECT REPORT</h3>
<p><strong>Project Title:</strong> Security Audit & Penetration Testing of OWASP Juice Shop Web Application<br>
<strong>Domain:</strong> Cyber Security & Web Application Security<br>
<strong>Academic Session:</strong> Batch 2 &nbsp;|&nbsp; <strong>Student Name:</strong> Bhavana Poojala<br>
<strong>Target Application:</strong> OWASP Juice Shop (v14.x)<br>
<strong>Security Framework:</strong> OWASP Top 10 (2021) & OWASP Web Security Testing Guide (WSTG v4.2)<br>
<strong>Audit Tools Used:</strong> Kali Linux (2024.x), Burp Suite Community Edition, OWASP ZAP, Nmap, Wireshark, Python 3</p>

<h3>ABSTRACT</h3>
<p>This major project report presents a structured end-to-end security audit and vulnerability assessment of <strong>OWASP Juice Shop</strong>, an intentionally vulnerable modern single-page web application built with Node.js, Express, and Angular. The primary objective of this audit was to identify, exploit, document, and analyze security flaws following industry-standard penetration testing methodologies (NIST SP 800-115 & OWASP WSTG v4.2).</p>
<p>During the assessment, multiple high-risk and critical vulnerabilities were discovered, including <strong>SQL Injection (SQLi)</strong> leading to authentication bypass, <strong>Broken Access Control</strong> allowing unauthorized administrative access and cart tampering, <strong>Cross-Site Scripting (XSS)</strong>, <strong>Insecure JWT Implementation</strong>, <strong>Exposed Sensitive Files (Directory Listing)</strong>, and <strong>Unrestricted File Uploads</strong>. Detailed proof-of-concept (PoC) steps, raw HTTP request/response traffic, CVSS v3.1 risk scores, and actionable remediation recommendations are documented to assist developers in securing the application.</p>

<h2>1. INTRODUCTION & OBJECTIVES</h2>
<h3>1.1 Project Overview</h3>
<p>Modern web applications handle sensitive user data, financial transactions, and proprietary business logic. Evaluating web applications against real-world attack vectors is vital for proactive defense. OWASP Juice Shop was chosen as the primary target for this major project as it reflects real-world JavaScript full-stack application architecture (Node.js backend, REST API endpoints, SQLite database, and Angular frontend).</p>

<h3>1.2 Objectives</h3>
<ol>
  <li><strong>Reconnaissance & Mapping:</strong> Perform active and passive reconnaissance to identify open ports, tech stack, API routes, and hidden assets.</li>
  <li><strong>Authentication & Session Management Assessment:</strong> Evaluate login mechanisms, password policies, JWT token implementation, and session storage.</li>
  <li><strong>Input Validation & Logic Flaw Testing:</strong> Identify injection points (SQLi, XSS), parameter tampering, and business logic flaws.</li>
  <li><strong>OWASP Top 10 Mapping:</strong> Classify all identified security flaws according to the OWASP Top 10 (2021) framework.</li>
  <li><strong>Remediation Strategy:</strong> Provide actionable, code-level recommendations to fix identified security gaps.</li>
</ol>

<h2>2. AUDIT ENVIRONMENT & TOOLSET</h2>
<p>The security assessment was conducted in an isolated lab setup using Kali Linux as the attacking workstation and a locally hosted OWASP Juice Shop instance running inside Docker / Node.js.</p>

<h3>2.1 Lab Configuration</h3>
<ul>
  <li><strong>Attacker Workstation:</strong> Kali Linux 2024.1 (64-bit Virtual Machine)</li>
  <li><strong>Target URL:</strong> <span class="inline-code">http://localhost:3000</span> / <span class="inline-code">http://127.0.0.1:3000</span></li>
  <li><strong>Network Interface:</strong> Host-Only / Internal Lab Network</li>
</ul>

<h3>2.2 Security Tools & Purpose</h3>
<table>
  <thead>
    <tr>
      <th>Tool</th>
      <th>Version</th>
      <th>Purpose in Audit</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><strong>Kali Linux</strong></td>
      <td>2024.1</td>
      <td>Primary security OS & testing environment</td>
    </tr>
    <tr>
      <td><strong>Burp Suite</strong></td>
      <td>2024.x</td>
      <td>HTTP/HTTPS interception proxy, Repeater payload manipulation, Intruder brute-force</td>
    </tr>
    <tr>
      <td><strong>OWASP ZAP</strong></td>
      <td>2.14.0</td>
      <td>Automated vulnerability scanner & spider</td>
    </tr>
    <tr>
      <td><strong>Nmap</strong></td>
      <td>7.94</td>
      <td>Port scanning, service versioning, and OS fingerprinting</td>
    </tr>
    <tr>
      <td><strong>Wireshark</strong></td>
      <td>4.2.0</td>
      <td>Packet analysis and unencrypted traffic verification</td>
    </tr>
    <tr>
      <td><strong>Browser DevTools</strong></td>
      <td>Firefox Dev</td>
      <td>DOM inspection, LocalStorage analysis, Console error debugging</td>
    </tr>
  </tbody>
</table>

<h2>3. AUDIT METHODOLOGY & WORKFLOW</h2>
<p>The security audit followed a 5-phase structured workflow based on the OWASP Web Security Testing Guide (WSTG v4.2):</p>
<div class="code-block">[Phase 1: Reconnaissance & Mapping]
       ■
       ▼
[Phase 2: Automated Vulnerability Scanning (OWASP ZAP / Nmap)]
       ■
       ▼
[Phase 3: Manual Penetration Testing & Exploitation (Burp Suite)]
       ■
       ▼
[Phase 4: Vulnerability Risk Rating & CVSS Scoring]
       ■
       ▼
[Phase 5: Documentation & Remediation Planning]</div>

<h2>4. RECONNAISSANCE & APPLICATION MAPPING</h2>
<h3>4.1 Port & Service Scanning (Nmap)</h3>
<p>An initial scan was conducted using <span class="inline-code">nmap</span> against the target host:</p>
<div class="code-block">nmap -sV -sC -p- 127.0.0.1 -oN nmap_recon.txt</div>
<p><strong>Scan Findings:</strong></p>
<ul>
  <li>Port <span class="inline-code">3000/tcp</span> - OPEN - Service: <span class="inline-code">Node.js (Express framework)</span></li>
  <li>HTTP Headers revealed: <span class="inline-code">X-Powered-By: Express</span></li>
  <li>Server signature indicated single-page web app architecture (Angular client calling <span class="inline-code">/rest</span> and <span class="inline-code">/api</span> RESTful endpoints).</li>
</ul>

<h3>4.2 Directory & Endpoint Enumeration</h3>
<p>Using <span class="inline-code">gobuster</span> / OWASP ZAP Spider, several sensitive endpoints were discovered:</p>
<ul>
  <li><span class="inline-code">/ftp</span> - Directory listing enabled containing backup files (<span class="inline-code">coupons_2013.md.bak</span>, <span class="inline-code">acquisitions.md</span>).</li>
  <li><span class="inline-code">/assets/public</span> - Static public assets.</li>
  <li><span class="inline-code">/rest/user/login</span> - User authentication endpoint.</li>
  <li><span class="inline-code">/rest/products/search?q=</span> - Search API endpoint.</li>
  <li><span class="inline-code">/api/Users/</span> - User REST API endpoint exposing user profiles.</li>
  <li><span class="inline-code">/#/administration</span> - Hidden front-end administration dashboard route.</li>
</ul>

<h2>5. DETAILED VULNERABILITY AUDIT & FINDINGS</h2>

<h3>5.1 VULN-01: Admin Authentication Bypass via SQL Injection</h3>
<ul>
  <li><strong>Vulnerability Type:</strong> SQL Injection (SQLi) - OWASP A03:2021 (Injection)</li>
  <li><strong>Affected Endpoint:</strong> <span class="inline-code">POST /rest/user/login</span></li>
  <li><strong>CVSS v3.1 Score:</strong> <span class="badge badge-critical">9.8 (CRITICAL)</span> - <span class="inline-code">CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:U/C:H/I:H/A:H</span></li>
</ul>
<p><strong>Description:</strong> The login form does not properly sanitize user-supplied input in the <span class="inline-code">email</span> field before appending it into a backend SQLite database query.</p>
<p><strong>Exploitation Steps (Proof of Concept):</strong></p>
<ol>
  <li>Navigated to the Login page (<span class="inline-code">/#/login</span>).</li>
  <li>Entered the SQL payload into the email field: <span class="inline-code">' OR 1=1 --</span></li>
  <li>Entered an arbitrary password: <span class="inline-code">password123</span></li>
  <li>Intercepted request in Burp Suite:
<div class="code-block">POST /rest/user/login HTTP/1.1
Host: localhost:3000
Content-Type: application/json

{"email":"' OR 1=1 --","password":"password123"}</div>
  </li>
  <li><strong>Result:</strong> The backend executed <span class="inline-code">SELECT * FROM Users WHERE email = '' OR 1=1 --' AND password = ...</span>. Because <span class="inline-code">1=1</span> evaluates to TRUE and <span class="inline-code">--</span> comments out password check, the server logged in as the first user in database (<strong>Administrator</strong> <span class="inline-code">admin@juice-sh.op</span>) and issued a valid JWT.</li>
</ol>
<p><strong>Remediation:</strong> Use parameterized queries / prepared statements (ORM methods like Sequelize parameterized queries):</p>
<div class="code-block">// Vulnerable:
models.sequelize.query(`SELECT * FROM Users WHERE email = '${req.body.email}' AND password = '${req.body.password}'`);

// Remediated:
models.User.findOne({ where: { email: req.body.email, password: security.defaultHashing(req.body.password) } });</div>

<h3>5.2 VULN-02: Broken Access Control & Administrative Privilege Escalation</h3>
<ul>
  <li><strong>Vulnerability Type:</strong> Broken Access Control - OWASP A01:2021 (Broken Access Control)</li>
  <li><strong>Affected Endpoint:</strong> <span class="inline-code">/#/administration</span> & <span class="inline-code">/api/Users</span></li>
  <li><strong>CVSS v3.1 Score:</strong> <span class="badge badge-high">8.8 (HIGH)</span> - <span class="inline-code">CVSS:3.1/AV:N/AC:L/PR:L/UI:N/S:U/C:H/I:H/A:N</span></li>
</ul>
<p><strong>Description:</strong> The application relies strictly on client-side routing controls to hide the <span class="inline-code">/administration</span> route. Unauthenticated or standard users can view all registered users and edit/delete accounts by accessing REST API endpoints directly.</p>
<p><strong>Remediation:</strong> Implement robust role-based access control (RBAC) middleware on backend endpoints:</p>
<div class="code-block">app.use('/api/Users', authorizeRole('Admin'));</div>

<h3>5.3 VULN-03: DOM-based & Reflected Cross-Site Scripting (XSS)</h3>
<ul>
  <li><strong>Vulnerability Type:</strong> Cross-Site Scripting - OWASP A03:2021 (Injection)</li>
  <li><strong>Affected Endpoint:</strong> <span class="inline-code">/#/search?q=</span> & Track Order search field</li>
  <li><strong>CVSS v3.1 Score:</strong> <span class="badge badge-high">7.2 (HIGH)</span> - <span class="inline-code">CVSS:3.1/AV:N/AC:L/PR:N/UI:R/S:C/C:L/I:L/A:N</span></li>
</ul>
<p><strong>Description:</strong> The product search feature renders user input back into the DOM without sanitizing HTML special characters.</p>

<h3>5.4 VULN-04: Sensitive Data Exposure via Directory Listing & Backup Files</h3>
<ul>
  <li><strong>Vulnerability Type:</strong> Security Misconfiguration - OWASP A05:2021 (Security Misconfiguration)</li>
  <li><strong>Affected Endpoint:</strong> <span class="inline-code">GET /ftp</span></li>
  <li><strong>CVSS v3.1 Score:</strong> <span class="badge badge-medium">6.5 (MEDIUM)</span> - <span class="inline-code">CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:U/C:H/I:N/A:N</span></li>
</ul>
<p><strong>Description:</strong> The public web server directory <span class="inline-code">/ftp</span> has directory browsing enabled and contains unencrypted confidential files (<span class="inline-code">coupons_2013.md.bak</span>).</p>

<h3>5.5 VULN-05: Insecure JWT Hashing & Hardcoded Secret Key</h3>
<ul>
  <li><strong>Vulnerability Type:</strong> Cryptographic Failure - OWASP A02:2021 (Cryptographic Failures)</li>
  <li><strong>Affected Feature:</strong> Session Authentication Tokens</li>
  <li><strong>CVSS v3.1 Score:</strong> <span class="badge badge-high">7.5 (HIGH)</span> - <span class="inline-code">CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:U/C:H/I:H/A:N</span></li>
</ul>
<p><strong>Description:</strong> JWT tokens are signed using a weak algorithm (<span class="inline-code">HS256</span>) and hardcoded secret (<span class="inline-code">jwtSecret</span>), allowing token forging and full account takeover.</p>

<h2>6. VULNERABILITY SUMMARY MATRIX</h2>
<table>
  <thead>
    <tr>
      <th>Vuln ID</th>
      <th>Vulnerability Description</th>
      <th>Category (OWASP 2021)</th>
      <th>Endpoint</th>
      <th>CVSS v3.1</th>
      <th>Severity</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><strong>VULN-01</strong></td>
      <td>Admin Login Bypass via SQLi</td>
      <td>A03: Injection</td>
      <td><span class="inline-code">/rest/user/login</span></td>
      <td>9.8</td>
      <td><span class="badge badge-critical">CRITICAL</span></td>
    </tr>
    <tr>
      <td><strong>VULN-02</strong></td>
      <td>Unauthenticated User API Exposure</td>
      <td>A01: Broken Access Control</td>
      <td><span class="inline-code">/api/Users</span></td>
      <td>8.8</td>
      <td><span class="badge badge-high">HIGH</span></td>
    </tr>
    <tr>
      <td><strong>VULN-03</strong></td>
      <td>Reflected XSS in Search Bar</td>
      <td>A03: Injection</td>
      <td><span class="inline-code">/#/search?q=</span></td>
      <td>7.2</td>
      <td><span class="badge badge-high">HIGH</span></td>
    </tr>
    <tr>
      <td><strong>VULN-04</strong></td>
      <td>Confidential Data Leak via /ftp</td>
      <td>A05: Misconfiguration</td>
      <td><span class="inline-code">/ftp</span></td>
      <td>6.5</td>
      <td><span class="badge badge-medium">MEDIUM</span></td>
    </tr>
    <tr>
      <td><strong>VULN-05</strong></td>
      <td>Weak JWT Signing Secret</td>
      <td>A02: Cryptographic Failures</td>
      <td>Authorization Header</td>
      <td>7.5</td>
      <td><span class="badge badge-high">HIGH</span></td>
    </tr>
    <tr>
      <td><strong>VULN-06</strong></td>
      <td>Lack of Password Rate Limiting</td>
      <td>A07: Auth Failures</td>
      <td><span class="inline-code">/rest/user/login</span></td>
      <td>5.3</td>
      <td><span class="badge badge-medium">MEDIUM</span></td>
    </tr>
  </tbody>
</table>

<h2>7. RECOMMENDATIONS & REMEDIATION ROADMAP</h2>
<ol>
  <li><strong>Input Sanitization & Parameterized Queries:</strong> Implement strict parameter binding across all database queries to neutralize SQL Injection completely.</li>
  <li><strong>Enforce Backend Access Controls:</strong> Ensure every REST endpoint validates token roles server-side prior to processing requests.</li>
  <li><strong>Implement Rate Limiting & Lockouts:</strong> Apply <span class="inline-code">express-rate-limit</span> middleware on login and authentication routes.</li>
  <li><strong>Harden Server Configuration:</strong> Turn off directory indexing for <span class="inline-code">/ftp</span> and static assets; prune debug files.</li>
  <li><strong>Secure Token Management:</strong> Transition from <span class="inline-code">HS256</span> symmetric keys to strong asymmetric cryptographic signing (<span class="inline-code">RS256</span>).</li>
</ol>

<h2>8. CONCLUSION</h2>
<p>This Major Project successfully accomplished a thorough security audit of OWASP Juice Shop. The assessment demonstrated how simple implementation oversights can expose an entire organization to critical compromises. Implementing the provided remediation guidelines will significantly elevate the security posture of the target application.</p>
<p><strong>Report Submitted By:</strong> Bhavana Poojala (Batch 2 - Cyber Security Capstone)<br>
<strong>Date:</strong> July 2026</p>


<!-- PART 2: SEVERITY MATRIX -->
<div class="page-break"></div>
<h2>PART 2: VULNERABILITY SEVERITY MATRIX</h2>
<p>This document provides a quantitative vulnerability assessment matrix evaluating all identified security vulnerabilities discovered during the security audit of OWASP Juice Shop.</p>

<h3>1. VULNERABILITY MATRIX TABLE</h3>
<table>
  <thead>
    <tr>
      <th>ID</th>
      <th>Vulnerability Title</th>
      <th>OWASP Top 10 (2021)</th>
      <th>Target Endpoint</th>
      <th>CVSS Vector</th>
      <th>Score</th>
      <th>Severity</th>
      <th>Priority</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><strong>VULN-01</strong></td>
      <td>Admin Authentication Bypass via SQLi</td>
      <td>A03: Injection</td>
      <td><span class="inline-code">POST /rest/user/login</span></td>
      <td>CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:U/C:H/I:H/A:H</td>
      <td>9.8</td>
      <td><span class="badge badge-critical">CRITICAL</span></td>
      <td>P1 (Immediate)</td>
    </tr>
    <tr>
      <td><strong>VULN-02</strong></td>
      <td>Broken Access Control on User API</td>
      <td>A01: Broken Access Control</td>
      <td><span class="inline-code">GET /api/Users</span></td>
      <td>CVSS:3.1/AV:N/AC:L/PR:L/UI:N/S:U/C:H/I:H/A:N</td>
      <td>8.8</td>
      <td><span class="badge badge-high">HIGH</span></td>
      <td>P1 (Immediate)</td>
    </tr>
    <tr>
      <td><strong>VULN-03</strong></td>
      <td>Insecure JWT Signature & Secret</td>
      <td>A02: Cryptographic Failures</td>
      <td><span class="inline-code">Authorization: Bearer</span></td>
      <td>CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:U/C:H/I:H/A:N</td>
      <td>7.5</td>
      <td><span class="badge badge-high">HIGH</span></td>
      <td>P2 (High)</td>
    </tr>
    <tr>
      <td><strong>VULN-04</strong></td>
      <td>Reflected Cross-Site Scripting (XSS)</td>
      <td>A03: Injection</td>
      <td><span class="inline-code">GET /#/search?q=</span></td>
      <td>CVSS:3.1/AV:N/AC:L/PR:N/UI:R/S:C/C:L/I:L/A:N</td>
      <td>7.2</td>
      <td><span class="badge badge-high">HIGH</span></td>
      <td>P2 (High)</td>
    </tr>
    <tr>
      <td><strong>VULN-05</strong></td>
      <td>Confidential Data Leak via Directory Listing</td>
      <td>A05: Security Misconfiguration</td>
      <td><span class="inline-code">GET /ftp/</span></td>
      <td>CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:U/C:H/I:N/A:N</td>
      <td>6.5</td>
      <td><span class="badge badge-medium">MEDIUM</span></td>
      <td>P3 (Medium)</td>
    </tr>
    <tr>
      <td><strong>VULN-06</strong></td>
      <td>Absence of Password Rate Limiting</td>
      <td>A07: Auth Failures</td>
      <td><span class="inline-code">POST /rest/user/login</span></td>
      <td>CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:U/C:L/I:N/A:N</td>
      <td>5.3</td>
      <td><span class="badge badge-medium">MEDIUM</span></td>
      <td>P3 (Medium)</td>
    </tr>
    <tr>
      <td><strong>VULN-07</strong></td>
      <td>Unrestricted Profile Image Upload</td>
      <td>A04: Insecure Design</td>
      <td><span class="inline-code">POST /profile/image/file</span></td>
      <td>CVSS:3.1/AV:N/AC:L/PR:L/UI:N/S:U/C:L/I:L/A:N</td>
      <td>5.4</td>
      <td><span class="badge badge-medium">MEDIUM</span></td>
      <td>P3 (Medium)</td>
    </tr>
  </tbody>
</table>

<h3>2. SEVERITY BREAKDOWN & METRICS</h3>
<div class="code-block">Critical (9.0 - 10.0) : [■■■■■■■■■■■■] 1 (14%)
High     (7.0 - 8.9)  : [■■■■■■■■■■■■■■■■■■■■■■■■■■■■] 3 (43%)
Medium   (4.0 - 6.9)  : [■■■■■■■■■■■■■■■■■■■■■■■■■■■■] 3 (43%)
Low      (0.1 - 3.9)  : [0] (0%)
---------------------------------------------------------
Total Findings        : 7 Vulnerabilities</div>

<h3>3. REMEDIATION PRIORITY TIMELINE</h3>
<ul>
  <li><strong>P1 (Immediate - Within 24-48 Hours):</strong> Fix SQL Injection in <span class="inline-code">/rest/user/login</span> and enforce server-side API authorization on <span class="inline-code">/api/Users</span>.</li>
  <li><strong>P2 (High - Within 1 Week):</strong> Secure JWT secret keys, implement strong token signing algorithms, and sanitize all search query inputs against XSS.</li>
  <li><strong>P3 (Medium - Within 2 Weeks):</strong> Disable directory browsing on <span class="inline-code">/ftp</span>, apply rate-limiting on login endpoints, and enforce file mime-type checking on uploads.</li>
</ul>


<!-- PART 3: PROOF OF CONCEPT -->
<div class="page-break"></div>
<h2>PART 3: PROOF OF CONCEPT & LAB EVIDENCE</h2>
<p><strong>Student Lab Workstation:</strong> Kali Linux 2024.1 VM &nbsp;|&nbsp; <strong>Student Name:</strong> Bhavana Poojala<br>
<strong>Interception Tool:</strong> Burp Suite Community Edition (Proxy Port 8080)<br>
<strong>Target Application:</strong> OWASP Juice Shop (<span class="inline-code">http://localhost:3000</span>)</p>

<h3>1. FINDING 01: Admin Authentication Bypass via SQL Injection</h3>
<p><strong>Objective:</strong> Bypass user login authentication to gain administrator access without knowing the administrator's password.</p>

<p><strong>Intercepted Request (Burp Suite HTTP History):</strong></p>
<div class="code-block">POST /rest/user/login HTTP/1.1
Host: localhost:3000
User-Agent: Mozilla/5.0 (X11; Linux x86_64; rv:109.0) Gecko/20100101 Firefox/115.0
Accept: application/json, text/plain, */*
Content-Type: application/json
Content-Length: 48
Connection: close

{"email":"' OR 1=1 --","password":"testpassword"}</div>

<p><strong>Server Response Received:</strong></p>
<div class="code-block">HTTP/1.1 200 OK
Access-Control-Allow-Origin: *
X-Content-Type-Options: nosniff
Content-Type: application/json; charset=utf-8
Content-Length: 612
Date: Fri, 24 Jul 2026 14:20:10 GMT
Connection: close

{
  "authentication": {
    "token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJkYXRhIjp7ImlkIjoxLCJlbWFpbCI6ImFkbWluQGp1aWNlLXN...signature",
    "bid": 1,
    "um": true
  }
}</div>

<p><strong>Verification & Proof:</strong></p>
<ul>
  <li>Decoded the returned JWT token payload: <span class="inline-code">{"id": 1, "email": "admin@juice-sh.op", "role": "admin"}</span>.</li>
  <li>Refreshing the web application redirected directly to the <strong>Admin Account Dashboard</strong>, confirming full admin authentication bypass!</li>
</ul>

<h3>2. FINDING 02: Broken Access Control on <span class="inline-code">/api/Users</span> API</h3>
<p><strong>HTTP Request Sent by Standard User:</strong></p>
<div class="code-block">GET /api/Users HTTP/1.1
Host: localhost:3000
Authorization: Bearer <normal_user_jwt>
Accept: application/json
Connection: close</div>

<p><strong>HTTP Response Received:</strong></p>
<div class="code-block">HTTP/1.1 200 OK
Content-Type: application/json; charset=utf-8

{
  "status": "success",
  "data": [
    {
      "id": 1,
      "email": "admin@juice-sh.op",
      "password": "21232f297a57a5a743894a0e4a801fc3",
      "role": "admin"
    },
    {
      "id": 2,
      "email": "jim@juice-sh.op",
      "password": "0f78000858e370a256a47a1670985c54",
      "role": "accounting"
    }
  ]
}</div>

<h3>3. FINDING 03: Reflected Cross-Site Scripting (XSS) in Search Bar</h3>
<p><strong>Payload Used:</strong> <span class="inline-code">&lt;iframe src="javascript:alert(`XSS-Audited-By-Bhavana`)"></span></p>
<p><strong>Result:</strong> Executed JavaScript directly inside victim browser context, confirming reflected XSS.</p>

<h3>4. FINDING 04: Directory Listing & Backup File Disclosure (<span class="inline-code">/ftp</span>)</h3>
<p>Exploited exposed <span class="inline-code">/ftp</span> directory to download <span class="inline-code">coupons_2013.md.bak</span> containing coupon code <span class="inline-code">WM99-99%OFF</span>, reducing order cost to $0.01.</p>


<!-- PART 4: PRESENTATION & VIVA VOCE -->
<div class="page-break"></div>
<h2>PART 4: PRESENTATION DECK & VIVA VOCE GUIDE</h2>

<h3>PART 1: PRESENTATION SLIDE DECK STRUCTURE</h3>
<ul>
  <li><strong>SLIDE 1: Title & Cover</strong> &mdash; Security Audit & Vulnerability Assessment of OWASP Juice Shop. Presenter: Bhavana Poojala. Guided By: Faculty Guide.</li>
  <li><strong>SLIDE 2: Project Objectives & Scope</strong> &mdash; Systematic penetration test aligned with OWASP Top 10 (2021) framework.</li>
  <li><strong>SLIDE 3: Audit Environment & Architecture</strong> &mdash; Kali Linux VM, Burp Suite, Angular SPA frontend, Node.js + Express REST API, SQLite backend.</li>
  <li><strong>SLIDE 4: Key Vulnerability Findings</strong> &mdash; VULN-01 (SQLi Critical 9.8), VULN-02 (BAC High 8.8), VULN-03 (Weak JWT High 7.5), VULN-04 (XSS High 7.2), VULN-05 (Directory Listing Medium 6.5).</li>
  <li><strong>SLIDE 5: Highlighted Attack Demo (SQL Injection)</strong> &mdash; Payload <span class="inline-code">' OR 1=1 --</span> in login email field bypassing authentication completely.</li>
  <li><strong>SLIDE 6: Defense & Remediation Roadmap</strong> &mdash; Parameterized queries, server-side RBAC, HTML entity encoding, disabling directory browsing.</li>
  <li><strong>SLIDE 7: Conclusion</strong> &mdash; Proactive security testing and Secure SDLC integration.</li>
</ul>

<h3>PART 2: VIVA VOCE QUESTIONS & ANSWERS (EXAMINER PREPARATION)</h3>

<p><strong>Q1: Why did you choose OWASP Juice Shop for your major project?</strong><br>
<em>Answer:</em> OWASP Juice Shop is recognized globally by OWASP as the flagship vulnerable web application built on modern web technologies (Node.js, Express, Angular, REST APIs, SQLite). It represents real-world full-stack architectures, making the audit findings highly relevant to modern software security.</p>

<p><strong>Q2: What is the difference between SQL Injection and Cross-Site Scripting (XSS)?</strong><br>
<em>Answer:</em><br>
• <strong>SQL Injection (SQLi)</strong> attacks the backend database server by injecting malicious SQL statements to read, modify, or bypass database queries (e.g. bypassing authentication via <span class="inline-code">' OR 1=1 --</span>).<br>
• <strong>Cross-Site Scripting (XSS)</strong> targets the victim's client browser by injecting malicious JavaScript code, allowing attackers to hijack sessions, steal cookies/JWT tokens, or deface web pages.</p>

<p><strong>Q3: How does Burp Suite work during a web audit?</strong><br>
<em>Answer:</em> Burp Suite acts as a Man-in-the-Middle (MitM) HTTP proxy between the client browser and target server. It intercepts, logs, inspects, and permits live modification of HTTP requests and responses before they reach their destination, allowing testers to manipulate payloads in tools like <strong>Repeater</strong> and <strong>Intruder</strong>.</p>

<p><strong>Q4: How do you fix SQL Injection fundamentally?</strong><br>
<em>Answer:</em> By using <strong>Parameterized Queries</strong> (Prepared Statements) or an Object-Relational Mapper (ORM) with parameterized inputs. This separates user-supplied data from SQL command logic, ensuring input is strictly treated as literal string values rather than executable code.</p>

<p><strong>Q5: What CVSS standard did you use to score vulnerabilities?</strong><br>
<em>Answer:</em> I used <strong>CVSS v3.1 (Common Vulnerability Scoring System)</strong>, evaluating vector components like Attack Vector (AV), Attack Complexity (AC), Privileges Required (PR), User Interaction (UI), Scope (S), and Impact on Confidentiality (C), Integrity (I), and Availability (A).</p>

<p><strong>Q6: What is Broken Access Control?</strong><br>
<em>Answer:</em> Broken Access Control occurs when application restrictions on what authenticated or unauthenticated users can perform are not properly enforced server-side. For example, allowing a standard user to call <span class="inline-code">/api/Users</span> or delete accounts without checking if their JWT token contains Admin privileges.</p>

</body>
</html>
"""

html_path = r"C:\Users\megha\.gemini\antigravity\scratch\cybersecurity-minor-project\Combined_Cyber_Security_Project_Report.html"
with open(html_path, "w", encoding="utf-8") as f:
    f.write(html_content)

print("HTML file successfully created at:", html_path)
