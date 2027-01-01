# LL Battle Sim V2

A browser-based Loomian Legacy battle simulator and damage-calculator workspace.

## Run locally
Open `index.html` in a modern browser. The main battle simulator is self-contained and does not require a build step.

## Project layout
- `index.html` — playable battle simulator (main entry point).
- `data/` — Loomian, move, ability, item, and source-reference data.
- `damage-calculator/` — standalone SauceSoy-derived damage calculator and its required scripts, styles, and vendor libraries.

## Implementation status
The simulator is an evolving project. Not every competitive battle interaction is implemented yet; consult the in-app behavior and project data before assuming complete game parity.

## Deployment
This is a static site. For Netlify, use the repository's `main` branch, leave the build command blank, and set the publish directory to `.`.

## Attribution and licensing
The damage calculator is derived from the SauceSoy Loomian Legacy Damage Calculator project. Its upstream license and third-party notices are retained under `damage-calculator/LICENSE` and `damage-calculator/THIRD_PARTY_NOTICES.md`. Review those notices before redistributing or modifying the calculator.
