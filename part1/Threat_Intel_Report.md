# Threat Intelligence Report (Template)

**Context:** TODO: Summarize the incident and the vulnerable application (1–2 sentences).

## Likely Attack Types
- SQL Injection and/or Remote Code Execution exploiting vulnerable inputs
- Credential stuffing/brute-force on exposed endpoints
- Server-Side Request Forgery (SSRF) / Deserialization / Path traversal (pick what fits your narrative)
- Privilege escalation, lateral movement, and data exfiltration post-compromise

## Exploit Chain (How Access Was Gained)
1. TODO: Describe initial vector (e.g., unsanitized parameter hits a vulnerable component).
2. TODO: Explain execution/privilege obtained on the web server or app container.
3. TODO: Mention pivoting potential and data at risk.

## Preventive Measures
- **Patch & SBOM:** Maintain regular patching cadence and track dependencies via SBOM.
- **WAF & IDS/IPS:** Block common exploit payloads, detect anomalous patterns.
- **Least Privilege & IAM:** Restrict service roles and rotate credentials.
- **Secure SDLC:** Linting, SAST/DAST, and image/package scans in CI/CD; block on high risk.
- **Network Controls:** Segmentation and egress filtering to reduce blast radius.

## Indicators of Compromise (Examples)
- Suspicious web server logs, new outbound connections, unexpected processes
- Unusual IAM activity (temporary credential creation, policy changes)
- Integrity issues (file hashes changed, persistence via cron/systemd)
