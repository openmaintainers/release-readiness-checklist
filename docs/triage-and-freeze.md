# Triage & Code Freeze Guide

## Triage Labels
- `release-blocker`: Must be fixed before tagging. Use sparingly.
- `deferred`: Valid issue, intentionally pushed to the next release.
- `regression`: Behavior that worked in the previous release and is now broken.

## Freeze Cadence
- **Standard release:** 2–3 day soft freeze (bug fixes & docs only).
- **Major release:** 14-day release-candidate (RC) freeze.
- **Security patch:** Immediate branch from latest supported tag; minimal diff only.

## Saying "No" Gracefully
When a feature PR arrives during freeze:
> "Thanks for putting this together! We're in code freeze for the upcoming release, so we'll review and target this for the next minor cycle."
