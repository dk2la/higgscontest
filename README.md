# higgscontest

Assets and scenarios for video generation in Higgsfield AI.

## Structure

```
assets/              source material for generation
  characters/        character sheets and references
  locations/         locations and backgrounds
  props/             objects and props
  references/        style references, moodboards
previz/              box blockouts rendered in Blender
scenarios/           generation scenarios
  _template.md       scenario template
```

## Branches

| Branch      | Purpose                                            |
|-------------|----------------------------------------------------|
| `master`    | stable version; changes arrive only through a PR   |
| `develop`   | integration branch; PRs to `master` open from here |
| `scenarios` | scenario work                                      |
| `assets`    | asset work                                         |

Flow: `scenarios` / `assets` → `develop` → PR → `master`.

## Naming

- Scenarios: `scenarios/NN-short-name.md` (for example, `01-intro.md`).
- Assets: lowercase Latin letters, digits and hyphens: `assets/characters/hero-front.png`.
