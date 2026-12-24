# Development instructions
- For UI/UX work read skills/ui-design-workflow/SKILL.md; preserve each target app's existing DESIGN.md and functionality. Do not copy proprietary visual assets or exact third-party interfaces.
- Keep appdesign_core.py dependency-free; run python -m unittest -v before and after making changes.
- When publishing a new core version, update VERSION and test dependent projects separately. Do not change other app repositories without a request.

- Use issue/PR templates and the local githubbot classifier; do not enable paid or automatic Actions without approval.
- Record verified results in DEVELOPMENT.md or CHANGELOG.md. Keep secrets and private app data out of commits.
