# ADLabBuilder (scaffold) - LAB USE ONLY

This scaffold helps create a *local* Active Directory lab for red team practice.
It uses Vagrant (VirtualBox) to create 2 VMs:
 - dc : Windows Server acting as Domain Controller (placeholder)
 - kali : Linux attacker box (Kali / Debian)

**IMPORTANT:** You must provide your own Windows evaluation Vagrant box and license. Run only in an isolated environment.

Files:
 - Vagrantfile           : defines VMs
 - ansible/              : contains playbooks and inventory
 - docs/                 : notes & attack-path mapping

Usage:
 - Install VirtualBox & Vagrant
 - Place a suitable Windows Server Vagrant box and update Vagrantfile 'box' names
 - From this folder: `vagrant up`

