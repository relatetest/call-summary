# Working in call-summary

A public repository (MIT) with one agent skill, `skills/call-summary/`. People install it by giving their agent the link to `INSTALL.md`, which downloads the latest release. Speech recognition is a separate tool, relatetest/transcribe.

## Rules

- **Everything here is public.** No client or project names, no words from a real call (not even with names changed), no recordings or transcripts, no personal paths or emails. Every example in the skill is invented. Before a push, read the changed examples as someone from outside would: a search for names is not enough.
- **Releases are what people get.** INSTALL.md downloads the latest release, so a change reaches people only with a new tag `vX.Y.Z`, a GitHub Release and a CHANGELOG entry; the version in `.claude-plugin/plugin.json` matches (a test checks it). INSTALL.md itself is read from `main`: keep it working with the latest release.
- **Keep it light.** The skill carries no speech model and its scripts use the Python standard library only. Do not add a model or a dependency without the owner asking.
- **Keep README.md true,** «Как устроено» first: a new network call or script goes there in the same change.
- Docs for people are in Russian; the skill body is in English. Never move a published tag.
- Tests: `python -I -m unittest discover -s tests -t .` (no packages, no models, no recordings).
- Commit or push only when the person asks. Conventional Commits.
