# PR 685 final merge validation

Candidate: `aeb7124e67e0f008f7adc020d4affbb8526574b3`. Target main: `3e9a1495de4edad5976defd23f2bfe122faea097`.

Actual OpenDirector UI/shared commands, local mocked HTTP only. Six outputs are synthetic silent 320x180, four-second patterns. They do not demonstrate live MAGI-2 quality, native audio or real NextLabs receipts. Workflow recordings show English/Chinese settings, text/public-link/local-image input, adoption and reload. Acceptance IDs/hashes match six persisted project snapshots. All eight output/recording MP4s fully decode.

Run inputs: tests/browser/nextlabs_server.py and tests/browser/nextlabs_upload.mjs; Playwright1.58.2/Chromium145, with CJK fonts. Python: 181 passed,1skipped; optional aiohttp installed only into temporary validation storage, then the skipped auth test passed separately. Frontend1181 passed; build,4101-key i18n and static checks passed. merge-regression-before.log reproduces the earlier unresolved static-reader merge, not this candidate.

Not a complete Python-suite run, live model run, GPU execution or native desktop installation qualification. Earlier evidence remains attributed to its original SHA.
