# Incident Response Plan (Template)

## Purpose & Scope
This plan defines steps to identify, contain, eradicate, and recover from web-application compromises.

## Roles & Responsibilities
- **IR Lead:** TODO: Name/role
- **Comms:** TODO
- **Forensics:** TODO
- **App Owner:** TODO

## Phases & Playbook
### 1) Identification
- Triage alerts; confirm IOCs via logs and EDR.
- Assign severity; start an incident ticket and timeline.

### 2) Containment
- Short-term: WAF rule to block exploit; isolate host/pod; revoke risky tokens.
- Long-term: Patch vulnerable component; rotate secrets/keys.

### 3) Eradication
- Remove malware/backdoors; clean startup scripts; reimage if needed.
- Validate no lateral persistence remains.

### 4) Recovery
- Restore from clean images; re-enable traffic gradually.
- Heightened monitoring; confirm KPIs/SLIs.

### 5) Lessons Learned
- Root cause analysis; control gaps; backlog action items; update runbooks.

## Communication Plan
- Internal: security@, on-call channels, leadership updates at agreed cadence.
- External: as required by policy/compliance and legal guidance.
