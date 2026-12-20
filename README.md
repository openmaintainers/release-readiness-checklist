# OpenMaintainers: `release-readiness-checklist`

Practical pre-release validation templates, governance docs, triage guides, and lightweight automation for open-source maintainers.

Part of the **OpenMaintainers** toolkit — built to reduce release stress, prevent preventable regressions, and keep maintainer workloads sustainable.

## What's Inside

```text
release-readiness-checklist/
├── .github/
│   ├── ISSUE_TEMPLATE/
│   │   ├── config.yml
│   │   └── release-issue.md
│   ├── PULL_REQUEST_TEMPLATE.md
│   └── workflows/
│       └── release-readiness.yml
├── docs/
│   ├── sustainability-guide.md
│   └── triage-and-freeze.md
├── examples/
│   └── sample-v1.2.0-checklist.md
├── governance/
│   ├── GOVERNANCE.md
│   ├── MAINTAINERS.md
│   └── RELEASE_ROLES.md
├── scripts/
│   ├── check_release.py
│   └── generate_checklist.py
├── templates/
│   ├── major-release-checklist.md
│   ├── release-checklist.md
│   ├── release-notes-template.md
│   └── security-patch-checklist.md
├── CHANGELOG.md
├── CODE_OF_CONDUCT.md
├── CONTRIBUTING.md
├── LICENSE
└── SECURITY.md
```

## Quick Start

### 1. Generate a release checklist
```bash
python3 scripts/generate_checklist.py --version v1.3.0 --type standard --output release-v1.3.0.md
```
Available `--type` options: `standard`, `major`, `security`.

### 2. Validate readiness before tagging
```bash
python3 scripts/check_release.py --version 1.3.0 --changelog CHANGELOG.md --checklist release-v1.3.0.md
```

### 3. Enable GitHub Actions automation
Copy `.github/workflows/release-readiness.yml` into your repository. It runs automatically on pull requests targeting `release/*` branches, on `v*` tags, or manually via **Actions → Release Readiness → Run workflow**.

## License

MIT — see [LICENSE](LICENSE).
