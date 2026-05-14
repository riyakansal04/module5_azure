# HealthCare+ Data Platform — Branching Strategy & PR Process

## Branch Structure
main                  → Production code. Protected. No direct commits.
dev                   → Development and testing branch.
feature/*             → Individual feature branches created from dev.

## Workflow
1. Developer creates feature branch from dev:
   git checkout -b feature/my-feature dev

2. Developer makes changes and commits:
   git add .
   git commit -m "Add new feature"

3. Developer raises PR from feature → dev
   - PR title must describe the change
   - PR must include test results screenshot
   - PR must include notebook run output

4. PR Approval Requirements:
   - Minimum 1 reviewer approval required
   - All data quality checks must pass
   - No merge conflicts

5. After PR approved → merge feature into dev
6. After testing in dev → raise PR from dev → main
7. Main branch merge triggers ADF pipeline automatically

## Commit Message Convention
feat: add new feature
fix: bug fix
docs: documentation update
refactor: code restructure
test: add tests

## Protection Rules
main branch:
  - Direct commits blocked
  - PR required with 1 approval
  - Branch must be up to date before merge

dev branch:
  - PR required from feature branches
  - No approval required for dev merges
