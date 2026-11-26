<!-- ═══════════════════════════════════════════════════════════════════
     ethanlacerenza / README.md
     assets/*.svg  → animazioni CSS custom (header glitch, terminale, divider)
     profile/stats.svg → card stats generata dalla GitHub Action (.github/workflows)
     ═══════════════════════════════════════════════════════════════════ -->

<p align="center">
  <img src="assets/header.svg" width="100%" alt="ETHAN LACERENZA — Red Team Lead"/>
</p>

<p align="center">
  <a href="https://github.com/ethanlacerenza">
    <img src="https://readme-typing-svg.demolab.com?font=Fira+Code&weight=500&size=20&duration=2800&pause=900&color=FF1F3D&center=true&vCenter=true&width=720&height=40&lines=%5B*%5D+initializing+payload...;%5B%2B%5D+access+granted+%E2%80%94+welcome+operator;Break+%E2%86%92+Understand+%E2%86%92+Defend;Custom+implants+%C2%B7+loaders+%C2%B7+C2+infrastructure;Authorized+engagements+only." alt="typing intro"/>
  </a>
</p>

<p align="center">
  <img src="https://komarev.com/ghpvc/?username=ethanlacerenza&style=for-the-badge&color=ff1f3d&label=TARGETS+ACQUIRED" alt="profile views"/>
  <img src="https://img.shields.io/badge/STATUS-ON__ENGAGEMENT-ff1f3d?style=for-the-badge&labelColor=07070b" alt="status"/>
  <img src="https://img.shields.io/badge/OPSEC-AUTHORIZED__ONLY-39ff88?style=for-the-badge&labelColor=07070b" alt="opsec"/>
</p>

<p align="center"><img src="assets/divider.svg" width="100%" alt=""/></p>

## `> whoami`

<p align="center">
  <img src="assets/terminal.svg" width="100%" alt="root@redteam:~$ whoami — Ethan Lacerenza, Red Team Lead"/>
</p>

<table>
<tr>
<td width="50%" valign="top">

**💼 Day job**
- Red Team Leader
- Penetration Tester / DevSecOps
- Offensive security engineer with an automation obsession and a threat-driven mindset

</td>
<td width="50%" valign="top">

**🎮 Off the clock**
- 🏋️ Gym rat
- 🤘 Metal head
- 🍥 Anime fan
- 💀 Relentless hacker

</td>
</tr>
</table>

> *"If I can't break it, I can't protect it."*

<p align="center"><img src="assets/divider.svg" width="100%" alt=""/></p>

## `> ls ~/arsenal`

<p align="center">
  <img src="assets/arsenal.svg" width="100%" alt="Red team arsenal by kill-chain phase: Recon (Nmap, Nuclei, Amass, ffuf), Phishing (GoPhish, Evilginx, Burp Suite), C2 (Cobalt Strike, Sliver, Mythic, Havoc, Metasploit), Payload/Evasion (custom Rust loaders, Donut), AD/Identity (BloodHound CE, NetExec, Impacket, Rubeus, Certipy), Credentials (Mimikatz, Responder, Hashcat), Cloud (AzureHound, ROADtools, Pacu), Infra (Terraform, Ansible, Docker, NGINX redirectors)"/>
</p>

<details>
<summary><b>🔗 <code>cat /opt/arsenal/README</code></b> — link ai progetti</summary>
<br/>

| phase | tools |
|---|---|
| `01` **Recon** | [Nmap](https://nmap.org) · [Nuclei](https://github.com/projectdiscovery/nuclei) · [Amass](https://github.com/owasp-amass/amass) · [ffuf](https://github.com/ffuf/ffuf) |
| `02` **Phishing** | [GoPhish](https://github.com/gophish/gophish) · [Evilginx](https://github.com/kgretzky/evilginx2) · [Burp Suite](https://portswigger.net/burp) |
| `03` **C2** | [Cobalt Strike](https://www.cobaltstrike.com) · [Sliver](https://github.com/BishopFox/sliver) · [Mythic](https://github.com/its-a-feature/Mythic) · [Havoc](https://github.com/HavocFramework/Havoc) · [Metasploit](https://github.com/rapid7/metasploit-framework) |
| `04` **Payload / Evasion** | custom Rust loaders · [Donut](https://github.com/TheWover/donut) |
| `05` **AD / Identity** | [BloodHound CE](https://github.com/SpecterOps/BloodHound) · [NetExec](https://github.com/Pennyw0rth/NetExec) · [Impacket](https://github.com/fortra/impacket) · [Rubeus](https://github.com/GhostPack/Rubeus) · [Certipy](https://github.com/ly4k/Certipy) |
| `06` **Credentials** | [Mimikatz](https://github.com/gentilkiwi/mimikatz) · [Responder](https://github.com/lgandx/Responder) · [Hashcat](https://hashcat.net) |
| `07` **Cloud** | [AzureHound](https://github.com/SpecterOps/AzureHound) · [ROADtools](https://github.com/dirkjanm/ROADtools) · [Pacu](https://github.com/RhinoSecurityLabs/pacu) |
| `08` **Infra** | [Terraform](https://www.terraform.io) · [Ansible](https://www.ansible.com) · [Docker](https://www.docker.com) · NGINX redirectors |

</details>

<p align="center"><img src="assets/divider.svg" width="100%" alt=""/></p>

## `> ./ops --status`

| status | operation | notes |
|:---:|---|---|
| ![](https://img.shields.io/badge/ACTIVE-39ff88?style=flat-square&labelColor=07070b) | 🖤 **Fileless Rust loaders** | EDR evasion R&D for red-team engagements |
| ![](https://img.shields.io/badge/ACTIVE-39ff88?style=flat-square&labelColor=07070b) | ☁️ **Serverless C2 on AWS Lambda** | scaling, resilient, disposable infra |
| ![](https://img.shields.io/badge/RESEARCH-ffb000?style=flat-square&labelColor=07070b) | 🤖 **LLM-assisted phishing** | red-team POV → better awareness & detection |

<details>
<summary><b>⛓️ <code>cat methodology.md</code></b> — break → understand → defend</summary>
<br/>

```mermaid
flowchart LR
    R[🔍 Recon]:::off --> W[🧪 Weaponize]:::off --> IA[🚪 Initial Access]:::off
    IA --> EX[⚙️ Execute & Persist]:::off --> LM[🕸️ Lateral Movement]:::off --> OBJ[🎯 Objectives]:::off
    OBJ --> REP[📄 Report]:::bridge --> DET[🛡️ Detection Engineering]:::def --> HARD[🔒 Hardening]:::def
    HARD -. next engagement .-> R

    classDef off fill:#1a0508,stroke:#ff1f3d,color:#ffd6dc,stroke-width:2px
    classDef bridge fill:#1a1405,stroke:#ffb000,color:#ffe8b0,stroke-width:2px
    classDef def fill:#05140c,stroke:#39ff88,color:#c9ffe0,stroke-width:2px
```

</details>

<p align="center"><img src="assets/divider.svg" width="100%" alt=""/></p>

## `> cat /var/log/activity`

<p align="center">
  <img src="profile/stats.svg" height="170" alt="GitHub stats"/>
</p>

<p align="center">
  <img src="https://streak-stats.demolab.com?user=ethanlacerenza&background=07070B&border=FF1F3D&stroke=FF1F3D&ring=FF1F3D&fire=FF1F3D&currStreakNum=E6EDF3&sideNums=E6EDF3&currStreakLabel=FF1F3D&sideLabels=8B949E&dates=8B949E&hide_border=true" alt="GitHub streak"/>
</p>

<p align="center">
  <img src="https://raw.githubusercontent.com/ethanlacerenza/ethanlacerenza/output/snake-dark.svg" width="100%" alt="contribution snake"/>
</p>

<p align="center"><img src="assets/divider.svg" width="100%" alt=""/></p>

> [!CAUTION]
> **Ethical disclaimer** — Everything published on this profile is **for educational and lab use only** and is designed for **fully authorized engagements**.
> Any misuse is entirely outside the responsibility of the author or contributors.

<details>
<summary><b>🔐 <code>gpg --decrypt secret.txt.gpg</code></b></summary>
<br/>

```text
gpg: encrypted with 4096-bit RSA key
gpg: decryption failed: No secret key

[!] Nice try. Want the real thing? Scope it, sign it, and let's talk. ↓
```

</details>

## `> nc -lvnp 443`

<p align="center">
  <a href="https://github.com/ethanlacerenza"><img src="https://skillicons.dev/icons?i=github" width="48" alt="GitHub"/></a>&nbsp;
  <a href="https://www.linkedin.com/in/ethan-lacerenza-2633421ab/"><img src="https://skillicons.dev/icons?i=linkedin" width="48" alt="LinkedIn"/></a>&nbsp;
  <a href="mailto:contact@ethanredteam.io"><img src="https://skillicons.dev/icons?i=gmail" width="48" alt="Email"/></a>
</p>

<p align="center">
  <sub><code>[ connection closed by foreign host ]</code></sub>
</p>
