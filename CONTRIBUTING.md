# Contributing to `release-readiness-checklist`

Thanks for helping improve maintainer tooling!

## Ways to Contribute
- **Refine checklists:** Keep items concrete, verifiable, and concise. Avoid adding checklist bloat.
- **Improve automation:** Scripts in `scripts/` intentionally use the Python standard library only so they run anywhere with zero install steps.
- **Share patterns:** Submit practical triage, freeze, or sustainability workflows in `docs/`.

## Pull Request Expectations
1. Keep PRs focused on a single improvement.
2. Run `python3 scripts/check_release.py --help` and test any modified scripts locally.
3. Update `CHANGELOG.md` under `[Unreleased]`.
