# Release Checklist: v1.2.0

- **Target date:** 2026-12-20
- **Release type:** Standard (Minor / Patch)
- **Release Captain:** @example-maintainer
- **Shadow:** @example-shadow

## 1. Code & Triage Freeze
- [x] Release branch or target commit confirmed (`main`)
- [x] All release-blocker issues closed or explicitly deferred to the next milestone
- [x] No unresolved high-severity bugs introduced since the previous release

## 2. Quality & Security Validation
- [x] CI test suite passes on all supported runtimes/OS targets
- [x] Linting, formatting, and type checks pass
- [x] Dependency and security vulnerability scans reviewed
- [x] Manual smoke test completed on the primary user workflow

## 3. Documentation & Metadata
- [x] `CHANGELOG.md` updated with section `[1.2.0]` and release date `2026-12-20`
- [x] Version number bumped consistently across package manifests/configs
- [x] Public docs updated for any new features or changed behavior

## 4. Packaging & Verification
- [x] Pre-release artifacts/packages built cleanly
- [x] Checksums/signatures generated
- [x] Git tag `v1.2.0` prepared on the verified commit

## 5. Publish & Post-Release
- [x] Release published and artifacts verified downloadable/installable
- [x] Release notes published using `templates/release-notes-template.md`
- [x] Monitoring/issue tracker checked for 24h after release
- [x] `[Unreleased]` section restored in `CHANGELOG.md`
