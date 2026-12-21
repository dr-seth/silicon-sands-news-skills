# Silicon Sands News skills

The instructions that produce [Silicon Sands News](https://siliconsandstudio.substack.com), a weekly newsletter on AI and investment by Dr. Seth Dobrin. They are written as Claude skills: each folder holds a `SKILL.md` an AI model reads before it works on an issue.

They are published as a worked example of how an AI-assisted publication is run. They are specific to one newsletter and one writer, so treat them as a pattern to adapt.

## What is here

| Folder | What it does |
|---|---|
| `silicon-sands-production/` | The issue format: template, titles, topic selection, sourcing, charts, cover, handoff, and how the format is measured. |
| `substack-publisher/` | The writer's voice with examples from the archive, the fixed welcome and disclaimer wording, and the cover image script. |
| `silicon-sands-standards/` | The pre-publication gate and `voicecheck.py`, a linter that fails a draft on banned words, phrases and sentence patterns. |
| `writing-rules/` | The full writing rules, including section 3G on why banned lists produce substitutes and how to stop it. |
| `tools/history.py` | Keeps one text file per published issue so topic research can check what has already been covered. |

## How the pieces fit

1. A scheduled task proposes three topics each Sunday, after reading the recent issues from the history folder.
2. The writer picks one.
3. A second task researches, drafts to the template, runs the linter, builds charts through the Datawrapper API (unpublished) and renders the cover.
4. The writer reviews, edits, approves the charts and publishes. Nothing here can publish on its own.

## What was removed

Audience figures and the name of the secret that holds the chart API token were removed before publishing. Where the skills refer to a secret, substitute your own.

## License

Copyright Dr. Seth Dobrin. Licensed under [Creative Commons Attribution-NonCommercial 4.0 International](https://creativecommons.org/licenses/by-nc/4.0/) (CC BY-NC 4.0). You may share and adapt this material for non-commercial purposes with attribution. See `LICENSE`.
