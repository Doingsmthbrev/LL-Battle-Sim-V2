## 2 January 2027 — Team Preview roster visibility correction
- Moved “Your seven-Loomian roster” above the Loomian search area so added team members are visible without scrolling past search results.
- After adding a Loomian, Team Preview now scrolls the selected roster into view.
- Updated the search hint to explain where selected Loomians appear.
- Implementation commit: `6b1b5b5980e6113358806cb53a481b0cb8e9080f`. Render deployment: pending verification.

## 2 January 2027 — Opponent move editor markup correction
- Corrected a malformed value attribute in Opponent Team's four move inputs; the input now retains the selected move and its search/Details controls render correctly.
- Confirmed Obsidrugon is present in the species roster and now has explicit base stats instead of generic fallback values.
- Render deployment: pending verification.

## 2 January 2027 — Unified Showdown-style team builder and Obsidrugon roster repair
- Reworked Player Profile Loomian cards to use the same team-slot and expanded loadout layout as My Team.
- Standardised move search and Details previews across My Team, Opponent Team and Player Profiles.
- Hardened move-slot updates so a move selection is validated and stored without removing or rerendering the Loomian.
- Added Obsidrugon’s verified current base stats to the roster stat map: 99 HP, 100 Energy, 100 Melee Attack, 124 Melee Defense, 72 Ranged Attack, 65 Ranged Defense and 65 Speed.
- JavaScript syntax and browser interaction testing: pending verification. Implementation commit: pending; Render deployment: pending.

## 2 January 2027 — Loomipedia Loomian description popups
- Changed every Loomian card's description/details action to open a centred popup instead of expanding a panel beneath the catalogue.
- Added delayed hover and keyboard-focus previews alongside click-to-open; the popup can be dismissed with its close button or by moving the pointer away from a hover preview.
- Set the popup surface to white with black text, including stat rows and ability descriptions, for clear contrast on desktop and mobile.
- Preserved the existing roster data and ability descriptions; no unsupported Loomian flavour text was invented.
- Frontend implementation commit: `97b3fe37c7ba7ca4847e07c04f64d242a923e69f`. Render deployment: pending verification.

## 2 January 2027 — Team Builder button reliability
- Audited and hardened create, select, rename, duplicate, delete and save workflows.
- Added feedback for actions requiring a selected team and maintained selected-team state after updates.
- Both Save team and Save changes use the same save handler.
- GitHub implementation commit: pending; Render deployment: pending verification.

## 2 January 2027 — Loomian Legacy Team Builder
- Added a Pokémon Showdown-inspired team-management workflow to My Team: create, select, rename, duplicate, delete and save teams.
- Selecting a saved team loads its seven Loomian slots, loadouts, lead and battle picks into the existing editor.
- Retained Loomian-specific move, ability, personality, item, UP/TP and sprite controls.
- GitHub implementation commit: pending; Render deployment: pending verification.

## 2 January 2027 — Restored Team Preview navigation
- Restored one top-level **Team Preview** menu containing exactly two subtabs: **My Team** and **Opponent Team**.
- Removed the independent My Team and Opponent Team navigation buttons.
- No other menus or team features added.
- GitHub implementation commit: pending; Render deployment: pending verification.

## 2 January 2027 — Removed Team Preview menu
- Removed the Team Selection / Team Preview container and nested side tabs completely.
- Promoted **My Team** and **Opponent Team** to independent top-level navigation pages.
- Preserved existing roster, loadout, opponent profile and battle-selection controls.
- GitHub implementation commit: pending; Render deployment: pending verification.

## 2 January 2027 — Showdown-style team builder layout
- Reworked My Team and Opponent Team entries into compact horizontal Loomian rows inspired by Pokémon Showdown.
- Grouped sprite, identity and battle controls on the left; arranged move, ability, personality, item and calculated-stat controls in aligned columns.
- Added responsive stacking for narrow screens while retaining existing loadout and battle logic.
- GitHub implementation commit: pending; Render deployment: pending verification.

## 2 January 2027 — Simplified team workspace
- Removed the Team Preview heading and extra framing so the workspace presents only the **My Team** and **Opponent Team** sections.
- Retained the existing roster management, loadout editing, profile loading, battle selection and saved-team controls.
- GitHub implementation commit: pending; Render deployment: pending verification.

## 2 January 2027 — Complete Loomian personality support
- Replaced the single Speed-nature control in My Team and Opponent Team loadouts with a full personality-format selector and individual trait selectors.
- Normal Loomians support: one Very positive + two negative traits; two positive + one Very negative trait; one positive + one negative; one regular trait; or Indifferent.
- Roamers, fossils and the existing restricted/non-rallyable species group support: one regular positive + one regular negative; one regular positive or negative trait; or Indifferent. Very traits and three-trait Totem formats are not offered to this group.
- Added all six personality stat pairs: Hyper/Dull (Energy), Brawny/Frail (Melee Attack), Robust/Tender (Melee Defense), Smart/Clumsy (Ranged Attack), Clever/Foolish (Ranged Defense), and Nimble/Sluggish (Speed). Regular traits apply ±10%; Very traits apply ±20%. Health has no personality trait.
- Battle stat generation now applies the selected personality modifiers to the corresponding calculated stats for both teams. Existing saved Speed-nature-only configurations migrate to compatible single regular traits.
- Validation: inline JavaScript syntax checks passed; isolated runtime tests confirmed the legal mode lists, default trait uniqueness, stat modifiers and legacy migration.
- GitHub commits: `ec900b3`, `52299e6`, `24b4458`, `465b4c2`, `bd1efd2`, `0461004`, `8ec28bc`.
- Render frontend deployment: `dep-dcsen53hi61s73aghlb0` — LIVE.

## 2 January 2027 — Team Preview usability and team persistence
- Moved **Find a Loomian to Add** above the player's roster so the search and add workflow is immediately accessible.
- Added per-Loomian **Minimise details / Expand details** controls. The compact card retains the sprite, identity, types, battle-pick state and roster actions; the loadout details can be hidden without removing the Loomian.
- Added **Save team** in My Team. It stores the current roster, lead, selected five and complete loadouts in **Saved Teams** using the existing browser save store.
- Kept the existing Saved Teams **Load** action and strengthened it to restore the selected saved roster into Team Preview, including its saved battle picks and loadouts.
- Removed the automatic battle-end duplicate save. The prepared player roster remains in Team Preview, and the full seven-member opponent preview roster is restored when returning from a finished battle (including when loading a saved team first).
- Validation: both inline JavaScript blocks passed syntax compilation. Interactive browser battle/save/load testing remains to be completed after deployment.
- GitHub implementation commits: `116e51e1c3bc6b99c078647ba00152c44f254fcd`, `9f22478008689bc050571ba6ddb3be5a284cddb9`, `8c5a91193369a281fa2c5dc7d80f793d9d3836c7`.
- Render frontend deployment: `dep-dcsf0lnhf2fs73ftupm0` — LIVE.

## 2 January 2027 — Screenshot sprite extraction through #398
- Processed the supplied screenshot catalogue for Loomians #266–398 and produced 369 Base/Alpha/Gamma crops covering 123 listed Loomians. The crops were enlarged 2x with nearest-neighbour resampling and a restrained unsharp mask to keep pixel-art edges crisp; no generative detail was invented.
- The screenshot set does not provide reliable triads for #360–366. #372 and #384 are unlisted roster slots; #385 Cosmiore shows multiple special states without a clear Base/Alpha/Gamma mapping. These are explicitly excluded rather than guessed.
- Enhanced archive created: `loomian_sprites_266-398_enhanced.zip`. It is ready for repository import, but has not been merged into the live `sprites/` folder because the current GitHub file tools cannot transfer the local binary archive directly.
- The expanded wiki workflow completed successfully but found no new unique assets beyond the existing collection. The previous 507 original wiki assets were preserved; the manifest still reports 231 missing Base sprites.
- Live UI remains deployed on Render. Latest Render deploy after the changelog update: `dep-dcsda80473hc73fqqdv0` (LIVE, commit `f6a84b8d11a0d489590271beb3c3e2be6630235b`).

## 2 January 2027 — Sprite index fallback and manifest preservation
- The wiki collector now checks both the individual Loomian page and the community-maintained Loomian Menu Sprites index pages for Base, Alpha, Gamma and Halloween image titles.
- Collection runs merge with the previous manifest and verify that each referenced file exists, preventing a partial or rate-limited response from removing already collected sprites.
- A first expanded-page run completed but returned fewer assets than the earlier collection; the 507 previously recorded assets were preserved in the manifest. The next run tests the sprite-index fallback.

## 2 January 2027 — Sprite rendering clarity
- Set sprite artwork to pixelated image interpolation at display sizes, preserving crisp pixel-art edges rather than browser-smoothing tiny source sprites.
- The screenshot-derived crop enhancement work uses pixel-preserving enlargement; it does not invent new sprite details.
- UI deployment: LIVE on Render, service `srv-dcsaqle8bjmc738441d0`, deploy `dep-dcsd2e6k1f9s73c57ns0` (commit `83183eb79a9436630725775724475fb6fc8b7360`).

## 2 January 2027 — Expanded individual-page sprite discovery
- Extended the wiki collector to inspect the image list on every Loomian's own wiki page after checking known Base/Alpha/Gamma/Halloween filename conventions.
- Fallback matching is variant-aware and excludes holiday/event artwork from Base, avoiding unrelated form substitutions.
- The collection workflow runs automatically from this collector update. Additional asset counts and remaining missing Base entries will be recorded after completion.

## 2 January 2027 — Damage Calculator sprite viewer and All Loomians gallery styling
- Added a Sprite button beside both Loomian selectors in the bundled Damage Calculator. The viewer supports Base, Alpha, Gamma and Halloween, falling back to Base if a requested variant is unavailable.
- Applied a soft blue background and coordinated sprite tile styling to the All Loomians catalogue.
- Screenshot-derived sprite extraction through #265 is available as a separate archive; those crops have not yet been merged into the site assets. The remaining roster extraction and crop QA are still in progress.
- Commit and Render deployment status: pending.

## 2 January 2027 — Loomian sprite assets collected and appearance selector integrated
- Successfully committed 507 original wiki sprite files for the 398-entry roster: 167 Base, 164 Alpha, 164 Gamma and 12 Halloween forms. 231 roster entries currently have no matching Base file under the collector's title patterns; these remain explicitly missing, not replaced with unrelated artwork.
- `sprites/manifest.json` records each collected form, individual Loomian wiki page, source file title and original image URL. Original WebP format is preserved.
- Updated the frontend sprite renderer to use the bundled `-base.webp` assets by default and select Alpha, Gamma or Halloween assets from the appearance setting, falling back to Base when a special form is unavailable.
- GitHub Actions run `53279033421` — SUCCESS. Asset commit: see current `main` history. Earlier upload race was resolved by committing generated files before rebasing and pushing.
- Frontend changes committed in `b2a38b9` and `22937ba`. Render deployment: pending verification.

## 2 January 2027 — Sprite asset retrieval and push recovery
- The corrected collector successfully retrieved 441 original wiki assets across the permitted forms: 145 Base, 142 Alpha, 142 Gamma and 12 Halloween variants. The wiki currently exposes matching assets for only part of the 398-entry roster; no missing forms are fabricated.
- The first asset commit was rejected because concurrent changelog commits advanced `main` while the collection job was running. Updated the workflow to rebase on the latest `main` before pushing, then triggered a fresh collection run.
- The generated files were not yet confirmed in the repository at this log entry; successful push and manifest verification are still pending.
- Collector fix: `375d789917adbfd5569a3488f10a94205d875dad`; push-race recovery: `8eda6059ecaa597127a6df0229d2c5c73b7604ed`.

## 2 January 2027 — Sprite collection format and variant correction
- Replaced the PNG-only collector with support for original PNG, WebP and GIF image payloads; the previous run returned 0 assets because the wiki served WebP despite the `.png` file-title suffix.
- Restricted collection targets to Base, Alpha, Gamma and Halloween variants only. The manifest records each available form, individual Loomian wiki page, source file title and original image URL; unavailable forms are reported rather than fabricated.
- The user supplied a 38 MB ZIP containing 82 screenshots of the sprite catalogue. These screenshots are being treated as a visual reference for allowed variant labels; no screenshot-derived sprite crops are represented as integrated yet.
- GitHub collector fix commit: `375d789917adbfd5569a3488f10a94205d875dad`. Collection workflow: triggered by this change; asset count and Render deployment remain pending verification.

## 2 January 2027 — Loomian Legacy Wiki sprite collection pipeline
- Confirmed the current repository had no dedicated Loomian sprite directory or prior standalone sprite files; there was therefore no previous sprite collection to delete.
- Added a GitHub Actions workflow that queries the Loomian Legacy Fandom MediaWiki API for each roster entry's `File:<Loomian>-menu.png` asset, downloads available PNGs, and writes a manifest with each wiki page and source image URL.
- Added local sprite rendering to search results, team and opponent previews, the All Loomians dex, and battle cards. The UI hides missing images rather than substituting unrelated artwork.
- Roster source: `data/loomians.json`; collection covers all current entries (398 at time of implementation).
- GitHub: pipeline/frontend integration committed in `b68a881fe1c46b39a6edfaebaa38ac6033f6a000`; Render deployment `dep-dcsbcsu7bikc73fiparg` is live. First GitHub Actions collection attempt failed before producing assets; the collector has been hardened to query each individual Loomian page alongside its menu file and always commit a diagnostic manifest. Retry pending.

## 2 January 2027 — Frontend startup repair
- Fixed a stale event-handler binding to the removed `useProfile` control in `index.html`.
- The missing element caused a runtime exception during script initialization, preventing later UI/data initialization. The binding is now conditional, so the removed control no longer blocks startup.
- Updated the visible **Update Log → Development Changelog** with this repair.
- JavaScript syntax validation: passed. Browser interaction/data verification: pending deployment.
- GitHub commit: pending; Render deployment: pending.

## 2 January 2027 — Clean Incognito cloud-backup API rebuild
- Created a separate Render Node.js web service, `ll-battle-sim-backup-api-v2`, from the canonical repository on `main` in Singapore, with `/healthz` health checks.
- Isolated the new cloud backup at `backups/incognito-cloud-v1.json`; the previous backup file is not read, imported, overwritten or deleted.
- Updated the frontend to use the new API URL and changed cloud-backup status text to describe cloud storage rather than the legacy GitHub endpoint.
- The API uses the existing private GitHub-backed storage pattern for this first rebuild; no old saved data is migrated. It requires fresh `APP_PASSWORD`, `SESSION_SECRET`, and a GitHub token with Contents read/write access to the backup repository.
- Deployment and authenticated save/restore test: pending.

## 2 January 2027 — Dream Team decoder research started
- Added an attributed public sample corpus covering 166 unique individual-set codes, three full-team codes from Kilson videos, and one additional individual-set code.
- Added an offline Node.js probe for character-set checks, standard Base64 structural validity, decoded byte lengths, and common compression signatures.
- Initial finding: short individual-set samples and longer full-team samples appear to require separate format analysis. A 29-character sample is not valid standard Base64; one 199-character full-team sample is valid Base64 and yields 149 bytes, but no plaintext schema or compression format has been established.
- No team is guessed or labelled decoded. Further paired samples and controlled field-difference analysis are required before implementing the production decoder.
- Validation: probe harness syntax checked and sample corpus JSON parsed; no interactive simulator decoder UI yet.
- Render deployment: pending/unverified. The currently connected Render workspace lists no LL Battle Sim service, so the new repository commits have not been confirmed live.

## 2 January 2027 — Move descriptions and data completeness audit
- Added 352 move descriptions: 252 matched by exact move name and type from Swoldex 2.0, plus 100 additional matches from the LoomBase community dataset.
- Added per-move `descriptionSource` attribution and display in move details. Unverified moves are explicitly labelled instead of showing an inaccurate generic effect.
- 101/121 Support moves now have descriptions. The remaining 20 Support and 94 non-Support descriptions are itemised in `data/MOVE_DESCRIPTION_SOURCES.md` for follow-up verification.
- Audited other reference fields: 292/292 ability descriptions and 57/57 item effects are populated. Flagged disputed/missing move strength data without guessing.
- Official Wiki access was blocked during this pass; community-source descriptions are attributed and are not represented as official Wiki text.
- JavaScript syntax validation: passed for both script blocks (syntax-only; no interactive browser test). Implementation: `d8f433cb423a061b5ab792bda5281b3c9e0c7fa3` — Render LIVE (`dep-dcs6jbqfngtc73evu8d0`). Source audit: `4a7b2a7c04ee64b330d3911c24808f183fcf6a66` — Render LIVE (`dep-dcs6jccaqiuc73an6evg`).
## 2 January 2027 — Training Arena repair and named Player Profile teams
- Fixed Training Arena navigation lifecycle: leaving the Training Arena now cleanly ends the active training view, returns the battle panel to its normal mount, clears pending half-turn choices and preserves all completed training records.
- Added an explicit **End Training** control with confirmation; completed training data remains saved in the selected Player Profile.
- Added named saved teams inside each Player Profile. Save, load and delete team presets; each preset retains its Loomians, moves, abilities, items, UPs and TPs. Partial teams (1–7 Loomians) are supported.
- Updated the in-game Development Changelog and root `CHANGELOG.md`.
- JavaScript syntax validation: passed for both script blocks (syntax check only; no interactive browser test). Implementation commit: `9733058bdc95927b3f3befc6ad44dd4822647eb3` · Render deployment: `dep-dcs6f0c0916s73ccplvg` — LIVE.
## 2 January 2027 — Searchable Player Profiles and simplified profile workspace
- Renamed the main AI Profiles tab and Agent Profiles subtab to **Player Profiles**; updated the workspace heading and training selector terminology.
- Added live search within each player's Training Sessions folder across session names, Loomians, move names, opponent actions, side and session date.
- Removed duplicate profile-level shortcuts to use a profile as opponent and launch training; those workflows remain in their dedicated Team Selection and Training Arena interfaces.
- Removed the redundant built-in PvP knowledge information card to reduce clutter while retaining the underlying game data access.
- Updated visible Development Changelog. JavaScript syntax validation passed.
- GitHub commit: pending; Render deployment: pending.

## 2 January 2027 — Per-agent training folders and paired coaching records
- Added a dedicated `Training Sessions` folder to every AI agent profile; sessions are owned by that agent and remain separate from other agents' sessions.
- Each completed turn is stored as a paired example: the selected agent-side action (the playstyle being taught) and the opposing-side action (the opponent behaviour demonstrated), with Loomian identities, HP context, action type and move/switch detail.
- Added an expandable folder view under each agent showing recent examples in two columns: how the agent plays and the opponent behaviour it has been shown.
- Updated turn undo to remove both sides of the paired coaching record together.
- Runtime session data remains in the agent profile's browser storage and is included in profile backups. The repository folder documents the per-agent data structure; live sessions are not silently committed to the source repository.
- GitHub commit: pending; Render deployment: pending.

# LL Battle Sim — Development Changelog

All dates are 2 January 2027 (project-local development date).

## 2 January 2027 — Two-sided AI training sessions
- Added **Load AI Agent in Training Mode**.
- Added manual action controls for both sides; training no longer delegates the unselected side to the battle AI.
- Added LEFT/RIGHT training-side selection so only the chosen side's decisions are recorded for the selected agent.
- Added a name prompt and per-session decision history.
- Added an in-simulator summary of bundled PvP reference knowledge.
- GitHub commit: `740f1e5582785301c68917e704758c9da51f042c`.
- Render deployment: `dep-dcs1fso473hc73febi50` — LIVE.

## 2 January 2027 — Visible development changelog
- Added a **Development Changelog** subtab under **Update Log** in the simulator.
- Added dated entries with commit references and deployment notes.
- GitHub commit: `e1a6ba54a09351e34e228503423b31a7184b2b48`.
- Render deployment: pending verification.

## 2 January 2027 — Team Preview tab visibility fix
- Fixed the Team Preview grid overriding the generic hidden state, which caused Team Preview to remain visible over other tabs.
- GitHub commit: `3c273273889eacd065446669b303b06a842443a2`.
- Render deployment: LIVE at the time; superseded by later deployments.

## 2 January 2027 — Mecha19 separation
- Kept Mecha19 as a separate AI Trainer subtab and collective final-boss intelligence, distinct from individual AI Agent profiles.
- GitHub commit: `a7625ea1b988d50cc86bcb39605af8d57d71c528`.
- Render deployment: completed; superseded by later deployments.

## 2 January 2027 — AI Trainer layout and navigation repairs
- Repaired AI Trainer tab layout and restored main-tab navigation during startup errors.
- GitHub commits: `8a45c066a219fde2250243e88512acafde4edf05`, `228a29eac2447d04f264c4c1c7b6cd2b4600b1d3`.
- Render deployments: completed; superseded by later deployments.

## Earlier project work
- Calculator backups and recall, including Loomian identity, moves, ability, item and TP data.
- Calculator default zoom set to 50%; Energy Breakpoint layout adjusted.
- Team Builder layout refinements and saved team workflow.
- Consult **Update Log → Patch Notes** in the simulator for the consolidated feature history.

## 2 January 2027 — Dedicated Training Arena redesign
- Added a separate **Training Arena** subtab under AI Trainer, with an AI-agent selector and named training sessions.
- Added an independent two-sided team preview. Choose the agent's side, prepare the practice roster, and select five from each seven-Loomian team.
- Added a dedicated training battle workspace while keeping normal battles separate.
- Added **Undo last turn**, which restores both teams, active Loomians, HP/Energy, battle log and the selected agent's training records/learning state. If only one side has queued an action, Undo clears the pending choices.
- Polished the responsive training controls and corrected team-side loadout assignment.
- GitHub commits: `2853188b04cbffff964be887c79526767e4a78fe`, `95e174987b93e2154bc4c8680e966583bafef22a`, `e07a4fed7eb363c22a548b7dedf18218202c7485`.
- Render deployment: LIVE after deployment `dep-dcs1iu67bikc73f8gg4g`; subsequent changelog commits deploy automatically.

## 2 January 2027 — Screenshot sprite archives imported
- Imported the supplied Base, Alpha and Gamma sprite PNGs for the roster ranges #090–265 and #266–398 into the bundled `sprites/` directory, preserving existing wiki-sourced assets and their provenance in `sprites/manifest.json`.
- The importer skips any ID/variant already represented in the manifest and does not guess missing or ambiguous forms. Uploaded ZIP archives are removed after successful extraction to avoid keeping duplicate binary payloads in the repository.
- GitHub Actions performs the import; Render deployment status is recorded after the frontend deploy is verified.

## 2 January 2027 — Loomian type sprite interface
- Updated the playable roster's type badges to render image-backed icons from `types/<type>.png`, while retaining text labels as an accessible fallback.
- Prepared 17 cropped type icons from the user-provided Loomian Legacy type chart. The icon archive is awaiting upload to the repository before the images can appear in the live simulator.
- Render deployment status: pending verification after the type asset upload.

## 2 January 2027 — Screenshot sprite archives imported
- Imported the supplied Base, Alpha and Gamma sprite PNGs for the roster ranges #090–265 and #266–398 into the bundled `sprites/` directory, preserving existing wiki-sourced assets and their provenance in `sprites/manifest.json`.
- The importer skips any ID/variant already represented in the manifest and does not guess missing or ambiguous forms. Uploaded ZIP archives are removed after successful extraction to avoid keeping duplicate binary payloads in the repository.
- GitHub Actions performs the import; Render deployment status is recorded after the frontend deploy is verified.


## 2 January 2027 — Type and Loomian sprite import deployed
- Fixed the sprite-import workflow: it now stages imported files and removed source archives together, avoiding the previous Git pathspec and unstaged-deletion failures.
- Confirmed all 17 type PNGs exist under `types/`; the existing Loomian screenshot imports remain preserved in `sprites/`.
- Updated the in-game type-pill renderer to display the type icons with text fallbacks.
- GitHub import commit: `0661b7212a7e2cf687c4843609e2fa53524b0900`; interface/status commit: `fd5954656f5a513b60356df4546a75642689ee0b`.
- Render frontend deployment: `dep-dcsdr9mc6qcc73b71ph0` — LIVE.


## 2 January 2027 — Sprite contrast, team picker and Damage Calculator viewer
- Changed sprite tile surfaces to pale neutral white-blue with defined borders, contrasting against the light-blue All Loomians cards; replaced the dark team-menu sprite backgrounds.
- Team Selection now displays only each Loomian’s Base sprite. Clicking it opens a Base / Alpha Gleaming / Gamma Gleaming / Halloween picker; a successfully loaded selection updates that Loomian’s loadout appearance for battle. Removed the duplicate appearance dropdown from loadout settings.
- Repaired the Damage Calculator sprite viewer path to `../sprites/`, with PNG-first and WebP fallback. The Sprite button is inserted beside each Loomian selector, accounting for Select2-rendered controls.
- JavaScript syntax validation passed for all inline scripts in both `index.html` and `damage-calculator/index.html`.
- GitHub commits: `bc5d2769f2733e607202fcde6a27bef6d0f7c7a0`, `35811ec30c9d1f1aa49b37bd8f15159e16436237`, `86e612261b61157660af703a5cc79b910c7b71d7`, `f5cf2067a87183be0e8c6b3c5cad2fd1332e5d29`.
- Render frontend deployment `dep-dcsdv2h3iqcc7387fpe0` — LIVE.


## 2 January 2027 — Damage Calculator alignment and Player Profile sprite coverage
- Shifted the Damage Calculator page and its main wrapper to the left edge, with no left page margin; renamed the adjacent sprite action to **View Sprite**.
- Applied the All Loomians pale-blue gradient sprite tile treatment to the team preview and Player Profile team cards.
- Added clickable Base sprite previews to each Player Profile team member. The shared picker changes the profile member's appearance among Base, Alpha, Gamma and Halloween; successful selections are stored on the profile and flow into saved teams and training battles.
- Added Base sprite previews to named saved teams and Training Arena team previews.
- Improved move selection cards, input contrast, focus states, touch target sizing and Details buttons in the main simulator and Player Profile loadouts.
- JavaScript syntax validation passed: 2 inline blocks in `index.html`, 10 inline blocks in `damage-calculator/index.html`.
- GitHub commits: `3724aa41cbeb3952bf1b7d230088cf0609414edc`, `bb2763c66b1523067cb7fece1f965a743bf5404e`, `37a13fb40d502c30267a70cbd01889a991aecebe`, `bcb0b48cafb5fa9a1c1269d46d89d6492804cd43`.
- Render deployment: pending verification.


## 2 January 2027 — Sprite rendering corrections
- Applied the pale-blue sprite tile treatment globally across the simulator so sprite cards for Loomians #266+ no longer inherit the dark background.
- Team preview now renders the selected appearance stored in the loadout (Base remains the initial default). The sprite tile opens the appearance picker; choosing a successfully loaded variant updates the loadout and team preview.
- Removed the redundant Damage Calculator sprite action. A compact sprite preview now appears automatically beside each Loomian selector and updates when the selected Loomian changes (including Select2 changes).
- Audit found that the current GitHub repository contains **zero sprite assets for Loomians #175–265**. The range is absent from both the sprite manifest and the tracked sprite files. No archive/PDF containing that range is currently present in the repository root. These assets cannot be restored from the current repo state; the screenshot/PDF archive must be re-uploaded or made accessible before I can import them.
- JavaScript syntax validation passed for both updated pages.
- Commits: `2e6be771c770a1849934ffc555c0d25965217f6c`, `efb7922f4a34a27cd530144089aa6697619759ef`.
- Render deployment status: pending verification.

## 2 January 2027 — Damage Calculator visual alignment redesign
- Replaced the legacy floated, left-anchored layout with a balanced responsive grid: mirrored Loomian panels, paired result summaries, a full-width damage report and a centred Field section.
- Refined the visual hierarchy with consistent card surfaces, borders, spacing, typography, control heights and stat-table alignment.
- Added responsive single-column behaviour for mobile and compact tablet layouts; retained existing calculator IDs and event handlers.
- Moved zoom controls to the upper-right on desktop and kept them clear of the title on mobile.
- GitHub implementation commit: 70f103655814079dfb4e36e6386176d7032608d3; Render deployment: pending verification.

## 2 January 2027 — Team Preview side subtabs
- Split Team Preview into dedicated **My Team** and **Opponent Team** subtabs, each with its own roster management and selection interface.
- Moved opponent roster controls, profile loading, randomisation, loadout editing and weakness audit into Opponent Team; player's roster, Loomian search and loadout editing remain in My Team.
- Added responsive tab styling and accessible tab selection state. Existing roster data and battle-selection logic are preserved.
- GitHub implementation commit: b10775f71975a00dc38b660b2d997201d8878356; Render deployment: pending verification.

## 2 January 2027 — Damage Calculator alignment correction
- Reverted the previous broad layout redesign and restored the calculator's original structure, sizing, panels, colours and responsive behaviour.
- Kept only alignment corrections: centred the existing calculator content and title, restored balanced outer margins, and moved the zoom controls to the right. No calculator controls or calculation logic changed.
- GitHub implementation commit: e33ac9339b2dfe5221476e31364c41b80aa8a5dd; Render deployment: pending verification.

## 2 January 2027 — TP and UP regulator controls
- Replaced number-only Training Point (TP) and Unique Point (UP) inputs in both My Team and Opponent Team loadouts with paired range sliders and editable numeric boxes.
- Dragging a slider or typing a number synchronises the adjacent control immediately. TP remains bounded to 0–200; UP remains bounded to 0–40.
- Preserved the existing loadout data structure and saved-team/profile compatibility.
- Frontend implementation commit: `b2fdeafca4630a00ea5b19dc9f931a18a93687cc`; Render deployment `dep-dcsebdp3iqcc7387niqg` — LIVE. Changelog documentation commit: pending deployment verification.

## 2 January 2027 — Team Preview builder, stat readouts and Soul Burst reference
- Restyled TP/UP range controls with grey tracks and light-blue thumbs.
- Added level-50 calculated stat summaries to My Team and Opponent Team loadouts, using the existing battle-stat formula and showing each stat's difference from a 0-UP / 0-TP baseline.
- Made TP/UP adjustment groups expandable and minimisable inside each loadout.
- Reorganised My Team and Opponent Team into a more compact, side-by-side team-builder layout inspired by Pokémon Showdown while retaining the simulator's existing styling and data model.
- Added a per-Loomian detail action in Loomipedia with type, base stats and ability descriptions. The bundled roster does not currently contain individual flavour descriptions; this is stated in the details panel rather than inventing text.
- Reformatted `data/soul-burst-source.txt` into paired regular/Soul Burst comparison tables with abilities, Soul Moves and stat rows.
- JavaScript syntax validation passed for the updated inline scripts.
- GitHub implementation commits: `3899702`, `72590f2`, `4f4f331`, `06d6e06`, `2a704df`; Soul Burst table commits: `9be898f`, `bc245bf`.
- Render frontend deployment: `dep-dcsen53hi61s73aghlb0` — LIVE.

## 2 January 2027 — Correct Loomian personality mechanics
- Reworked Team Preview personality selection so choosing a format creates empty, correctly constrained trait slots instead of inserting arbitrary default traits.
- Normal rallyable Loomians support: one Very positive + two regular negative traits; two regular positive + one Very negative trait; one regular positive + one regular negative; one regular positive or negative trait; or indifferent.
- Roamers and fossils support: one regular positive + one regular negative; one regular positive or negative trait; or indifferent. Added Dakuda to the restricted species list.
- Every trait option now identifies its affected stat and exact modifier (for example, Very Smart — +20% Ranged Attack; Frail — −10% Melee Attack).
- Personality effects are included in the live calculated stat summary against a neutral, untrained baseline, alongside UP/TP effects. Health remains unaffected by personality.
- Validation prevents duplicate stat targets and traits with the wrong polarity or strength. Legacy Very Nimble/Very Sluggish speed-only values are normalised to their legal pure-trait equivalents.
- Tests passed for all five normal formats, all three restricted formats, stat calculations, option labels, invalid combinations, duplicate-stat rejection, and JavaScript syntax.
- GitHub implementation commits: `ab27903`, `b1e9f41`, `63b1f72`. Render frontend deployment: `dep-dcsev3i04igs73a9onb0` — LIVE.

## 2 January 2027 — Personality builder correction
- Replaced generic format labels with the actual Loomian Legacy setups: Scowling Totem (one Very positive + two regular negatives), Smiling Totem (two regular positives + one Very negative), Standard (one positive + one negative), Pure (one regular trait), and Indifferent.
- Roamers/fossils are restricted to Standard, Pure, and Indifferent; Totem arrangements are not offered for them.
- Fixed a slot-indexing bug: blank trait slots are now preserved, so selecting the second or third trait first no longer shifts it into a different slot.
- Fixed legacy Opponent Team mode migration and filtered unselected slots out of battle calculations.
- Kept the actual trait-to-stat mapping and ±10%/±20% modifiers in the battle-stat calculation. Runtime tests verified all six stat pairings, both Totem layouts, restricted-species options, slot preservation, and mode inference; inline JavaScript syntax passed.
- GitHub correction commits: `00e066f`, `b430d97`, `5fdf315`. Render deployment: pending verification.

## 2 January 2027 — Personality trait selectors visible by default
- New and legacy loadouts without a saved personality setup now open on the Standard setup, exposing the two actual trait dropdowns immediately instead of defaulting to Indifferent and hiding all trait selectors.
- Explicitly saved Indifferent and other selected formats remain respected. Verified the generated Team Builder markup contains two selectable trait slots for a new regular Loomian loadout; JavaScript syntax passed.
- GitHub implementation commit: `1d79bf2`. Render deployment: pending verification.

## 2 January 2027 — Team Preview startup and card-rendering repair
- Fixed malformed escaping in the Loomian information popup that caused the main inline JavaScript to fail parsing and prevented all simulator initialisation, including Loomian search.
- Corrected an extra closing tag in My Team Loomian cards so each loadout remains inside its Loomian card.
- Validated both inline script blocks and ran mocked-DOM smoke tests for Team Preview search, add/remove, and card rendering. Interactive browser testing was not available in this environment.
- GitHub implementation commit: `3e4e29a`; documentation commit: `cd363c9`. Render implementation deployment: LIVE (`dep-dcsfo0c0916s73cmoff0`); changelog deployment: LIVE (`dep-dcsfo17iq4ic73eugcf0`).

## 2 January 2027 — Team Preview button action binding hardened
- The previous delegated click handler did not resolve the reported live interaction failure. Replaced it with an explicit, namespaced `window.llBattleSimRosterAction` entry point invoked directly by each Add and Remove button, avoiding reliance on event bubbling or the generic `toggle` name.
- Both actions continue through one state-update function that synchronizes the chosen roster, battle picks, lead, visible cards and status feedback.
- Validation: both inline JavaScript blocks pass syntax checks; targeted action-path tests confirm Falkyrie is added (1/7), removed, and status text updates. A full live browser click-through could not be run from this environment. Render implementation deploy `dep-dcsfvl8jo6nc73cc0a30` is live; changelog deploy pending.
