# higgscontest

Assets and scenarios for a contest video generated with Higgsfield AI.

## Language

- Everything stored in this repository is written in English: scenarios, prompts, dialogue, docs, file names, commit messages, PR titles and descriptions.
- Reply to the user in the language they write in.

## Branches

- `master` — stable. Never push directly; changes arrive only through a pull request from `develop`.
- `develop` — integration branch.
- `scenarios` — scenario work.
- `assets` — asset work.

Flow: `scenarios` / `assets` → `develop` → PR → `master`. Push freely to every branch except `master`.

## Layout

- `assets/characters/`, `assets/locations/`, `assets/props/`, `assets/references/` — source images fed to Higgsfield as references.
- `previz/` — box blockouts rendered in Blender, with the scripts that build them.
- `scenarios/NN-short-name.md` — one file per scenario, created from `scenarios/_template.md`.

Asset file names: lowercase Latin letters, digits and hyphens.

## Generation constraints

- The video model generates clips of at least 4 seconds. Shots that are shorter in the edit are generated at 4 seconds and trimmed, so scenarios list edit lengths and generation lengths separately.

## Direction

- Background characters are alive. In any wide shot every visible person does something different, at a different moment; nobody is frozen and no two people move in sync. Prompts for wide shots name concrete background actions.
