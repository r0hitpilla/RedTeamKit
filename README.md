# RedTeamKit — Safe, Educational Red Team Projects (Lab Only)

**RedTeamKit** is a collection of safe, educational offensive security projects and lab scaffolds for learning Active Directory attacks, web application vulnerabilities, and C2/beacon concepts.  
**Intended use:** isolated lab environments only. Never run these projects on production or public networks.

---

## Contents / High-level overview

- `adlabbuilder/` — ADLabBuilder: Vagrant + Ansible scaffold to build an isolated Active Directory lab (DC + attacker VM). Includes playbook stubs to create intentionally weak accounts and misconfigurations for learning attack & detection.
- `websec_playground/` — WebSec-Playground: lightweight Flask app with intentionally vulnerable endpoints (reflected XSS, SQLi, insecure file upload) + a challenge mode and a GitHub Actions ZAP scan workflow.
- `c2lite/` — C2-Lite: safe C2 / beacon simulator (server & client). No remote shell execution — informational tasks only. Useful to teach beaconing, jitter, and logging.
- `detections/` — Sigma templates and example detection rules (ransomware behavior, Kerberoast hints).
- `docs/` — supplemental docs and attack path notes.

---

## Safety notice (READ FIRST)

These projects intentionally **simulate insecure configurations and offensive techniques** for training and detection engineering.  
**DO NOT** run on production, shared, or public networks. Always use isolated network segments (VirtualBox host-only, private VLAN, or an air-gapped lab). You are responsible for lawful and ethical use.

---

## Quickstart (prereqs)

- Install required tools depending on projects you want to run:
  - Python 3.8+ (`python -m venv venv` recommended)
  - pip packages (see per-project `requirements.txt`)
  - Docker & Docker Compose (for optional SIEM stacks)
  - Vagrant & VirtualBox (for ADLabBuilder)
  - nmap (for optional discovery in lab)
- Recommended: run each subproject in its own environment (VM/container).

---

## Quickstart — per subproject

### ADLabBuilder (lab scaffold)
**Purpose:** build an isolated AD lab (DC + attacker) for red-team practice.

```bash
# from repo root
cd adlabbuilder

# Edit Vagrantfile to point to a valid Windows Server Vagrant box
# (You must provide a licensed/valid Windows evaluation box)
vagrant up

# After VMs come up, configure WinRM on the Windows VM for Ansible and run example playbook:
cd ansible
ansible-playbook -i inventory.ini create_weak_user.yml
