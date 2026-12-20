# Major Release Checklist: {{VERSION}}

- **Target date:** {{DATE}}
- **Release type:** Major (Breaking Changes)
- **Release Captain:** @handle
- **Shadow:** @handle

## 1. Breaking Changes & Migration Readiness
- [ ] All breaking changes documented in a dedicated **Migration Guide**
- [ ] Deprecation warnings were shipped in the prior minor series (or waiver documented)
- [ ] Automated codemods or upgrade scripts tested against a real-world project (if applicable)

## 2. Community & Freeze Window
- [ ] Minimum 14-day pre-release / RC feedback period completed
- [ ] Downstream maintainers / key users notified of upcoming breaking changes
- [ ] All RC blockers resolved or explicitly deferred

## 3. Quality, Security & Docs
- [ ] Full CI matrix green on all supported environments
- [ ] Security audit / dependency scan completed with no unmitigated critical/high CVEs
- [ ] `CHANGELOG.md` updated with `[{{VERSION_NUM}}]` and `{{DATE}}`
- [ ] README, quickstart, and API docs updated to reflect `{{VERSION}}`

## 4. Publish & Support Plan
- [ ] Previous major branch marked clearly as LTS, maintenance-only, or EOL
- [ ] Tag `{{VERSION}}` created and signed
- [ ] Artifacts verified on registry/mirror
- [ ] Announcement published with migration link and feedback issue
