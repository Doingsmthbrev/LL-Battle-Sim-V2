# Dream Team code research harness

This is an offline analysis harness for publicly shared Loomian Legacy Dream Team codes. It does not connect to Roblox, automate a Roblox client, or claim to decode encrypted payloads.

## Run
```sh
node tools/dream-team-decoder/probe.js
```

The probe reports character length, alphabet validity, whether the string is structurally valid standard Base64, decoded byte length, and a few common compression signatures. These are format clues, not proof of the underlying algorithm.

## Corpus
`samples.json` preserves public sample strings and their source attribution. Individual set codes and full-team codes are kept as separate classes because the samples do not share one obvious representation.

## Current limitation
A valid Base64 outer layer only exposes bytes. It does not establish whether the payload is encrypted, compressed, checksummed, or custom-serialized. The decoder must not emit guessed Loomian builds. A real parser will be added only after it can reproduce known reference sets/teams.
