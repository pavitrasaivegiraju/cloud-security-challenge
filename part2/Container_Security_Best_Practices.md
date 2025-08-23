# Container Security Best Practices (5)

1. **Minimal, pinned base images** – Smaller surface area and deterministic builds.
2. **Run as non-root** – Use a dedicated UID/GID; apply least-privilege.
3. **No secrets in images** – Use runtime secret stores (AWS Secrets Manager, etc.).
4. **Harden runtime** – Read-only root FS, drop Linux capabilities, disable privilege escalation, enable seccomp/apparmor.
5. **Continuous scanning** – Scan images and dependencies in CI; fail the build on critical issues.
