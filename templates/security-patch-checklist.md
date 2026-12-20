# Security Patch Checklist: {{VERSION}}

- **Target date:** {{DATE}}
- **Release type:** Security / Hotfix
- **Advisory / CVE:** (link or TBD)
- **Release Captain:** @handle

## 1. Containment & Fix Verification
- [ ] Patch strictly minimal — no unrelated features or refactors included
- [ ] Regression test added reproducing the vulnerability and confirming the fix
- [ ] Affected version ranges verified and backported if still supported

## 2. Review & Privacy
- [ ] Fix reviewed by at least one additional maintainer
- [ ] Disclosure coordinated in a private advisory until release artifacts are live
- [ ] `CHANGELOG.md` entry prepared (`[{{VERSION_NUM}}]`)

## 3. Publish & Disclosure
- [ ] Patched artifacts built, signed, and published
- [ ] Artifact installation verified from a clean environment
- [ ] Security advisory / CVE published after packages are available
- [ ] Users notified of upgrade path and any temporary mitigations
