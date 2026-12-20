# Release Checklist: {{VERSION}}

- **Target date:** {{DATE}}
- **Release type:** Standard (Minor / Patch)
- **Release Captain:** @handle
- **Shadow:** @handle

## 1. Code & Triage Freeze
- [ ] Release branch or target commit confirmed (`main` / `release/{{VERSION}}`)
- [ ] All release-blocker issues closed or explicitly deferred to the next milestone
- [ ] No unresolved high-severity bugs introduced since the previous release

## 2. Quality & Security Validation
- [ ] CI test suite passes on all supported runtimes/OS targets
- [ ] Linting, formatting, and type checks pass
- [ ] Dependency and security vulnerability scans reviewed (no unaddressed critical/high issues)
- [ ] Manual smoke test completed on the primary user workflow

## 3. Documentation & Metadata
- [ ] `CHANGELOG.md` updated with section `[{{VERSION_NUM}}]` and release date `{{DATE}}`
- [ ] Version number bumped consistently across package manifests/configs
- [ ] Public docs updated for any new features or changed behavior

## 4. Packaging & Verification
- [ ] Pre-release artifacts/packages built cleanly
- [ ] Checksums/signatures generated (if applicable)
- [ ] Git tag `{{VERSION}}` prepared on the verified commit

## 5. Publish & Post-Release
- [ ] Release published and artifacts verified downloadable/installable
- [ ] Release notes published using `templates/release-notes-template.md`
- [ ] Monitoring/issue tracker checked for 24h after release
- [ ] `[Unreleased]` section restored in `CHANGELOG.md`
