# CyberTrap — Déploiement automatisé d'un Honeypot & SIEM léger (SAÉ 5.02)

Déploiement automatisé et idempotent via Ansible d'une architecture de détection d'intrusion modulaire sur VM Debian 12 (VirtualBox).

## Architecture & Stack figée
- **Honeypot (`CT-honeypot-web`) :** Application Web Flask (`python:3.12-slim`) exposée sur le port `8080` + leurre SSH (`cowrie/cowrie:2.6.1`) prévu sur le port `2222`.
- **Pipeline de logs (`CT-analyzer`) :** `timberio/vector:0.42.0-alpine` (collecte des logs JSON en lecture seule).
- **Base de données (`CT-db`) :** `postgres:16-alpine` (réseau interne isolé, port `5432`).
- **Visualisation & TLS (`CT-dashboard` / `CT-proxy`) :** `grafana/grafana:11.3.0` derrière `nginx:1.27-alpine` en HTTPS (port `443`).

## Cloisonnement réseau
- `cybertrap_dmz_net` (`192.168.100.0/24`) : isole les conteneurs leurres exposés.
- `cybertrap_internal_net` (`192.168.101.0/24`, `internal: true`) : héberge Vector, PostgreSQL, Grafana et Nginx.

## Déploiement
```bash
ansible-playbook site.yml --ask-vault-pass
