# Dream Team code reverse-engineering notes

Updated: 2 January 2027

## Scope

Investigate publicly shared Loomian Legacy Dream Team import codes for use in LL Battle Sim. The goal is a genuine offline decoder that reconstructs team members and their set fields, not a heuristic that guesses from competitive builds.

## Public sample corpus

- 166 unique individual-set code samples extracted from Ephraibe's public `Speed-Creep-Calculator/scripts/data/FreeSetsRaw.txt`.
- 3 full-team codes copied from Kilson video descriptions.
- 1 additional individual-set code from Speedersonicv's Slivyce showcase description.
- Exact sample strings and source attribution are stored in `tools/dream-team-decoder/samples.json`.

Sources:
- https://github.com/Ephraibe/Speed-Creep-Calculator/blob/main/scripts/data/FreeSetsRaw.txt
- https://www.youtube.com/watch?v=ThdiNAoY4hU
- https://www.youtube.com/watch?v=4fsl74OuDB4
- https://www.youtube.com/watch?v=mmW_VfA-_3E
- https://www.youtube.com/watch?v=KfMPa4msEBc

## Initial format findings

1. The corpus contains two distinct apparent classes: short individual-set codes and longer full-team codes. They must be analysed independently.
2. Some short codes are 29 characters long. A 29-character payload cannot be standard Base64 because its unpadded data length has remainder 1 modulo 4. It may use a custom alphabet/packing scheme, include a check character, or use a different encoding.
3. The 199-character Kilson full-team sample is structurally valid standard Base64 and decodes to 149 bytes after padding. That does not mean the payload itself is plaintext or compressed.
4. The 149-byte sample does not begin with common gzip, zlib, ZIP or XZ signatures. Initial attempts with standard zlib/gzip/LZMA decompression did not succeed.
5. No publicly indexed repository implementation of the Dream Team decoder was found in this pass.

## What is not established

- No encryption algorithm or key has been identified.
- No field offsets, IDs, serialization schema, checksum, or version marker have been confirmed.
- The byte payload has not been shown to contain directly readable Loomian IDs, moves, items, abilities, personalities, TPs or UPs.
- No code is yet decoded into a verified team. Do not represent any sample as decoded.

## Next reverse-engineering steps

1. Expand the paired corpus: collect codes where the exact individual set or full six-Loomian team is independently visible.
2. Compare payload lengths and byte-level differences across controlled variants of the same set, ideally changing only one field at a time.
3. Test likely outer wrappers and custom alphabets separately for individual and full-team codes.
4. Search public client documentation/community research for the import/export implementation or documented format. Do not rely on exploit executors or unauthorized access to private game systems.
5. Only implement a production decoder after it passes round-trip or known-answer tests on multiple independent samples.

## Reproducible probe

Run `node tools/dream-team-decoder/probe.js` to reproduce the current character-set, Base64 and compression-signature checks. The harness is intentionally diagnostic; it does not fabricate decoded data.
