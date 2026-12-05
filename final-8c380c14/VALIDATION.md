# Final candidate validation

Base: `322f98c317322c1ac12541093719c890507b51b0`; candidate: `8c380c14c6dd43fd84f919b54250c59a2711a826`.

The complete locked-dependency Python run **failed**: 3752 passed, 121 skipped, 4 failed (3877 collected). Inventory accounting passed: 171 modules exactly once. This is local Linux Python3.12.3/pytest9.1.1 evidence, not hosted CI approval. `python-full.log` retains all failures and skip reasons. No assertions or deadlines were relaxed.

Commands: `python -m pytest tests -q -ra --junitxml=... --ci-profile=...`; source PYTHONPATH points at the candidate packages/core/src and apps/api/src. Dependencies installed from requirements.txt excluding its editable source line. Chromium1248 enabled through OPENDIRECTOR_CHROME_BIN; CJK fontconfig enabled. The 121 skips require Windows APIs or unavailable/opt-in native harnesses.

`candidate-triage.log` and `main-triage.log` run the same complete test_assistant_conversations.py and test_capability_acceptance.py modules plus test_motion_wave1.py::test_wave1_real_headless_chrome_export_audio_sync_stage_upload_and_cancel against candidate and exact archived main respectively. Each reports 73 passed/2 failed. Chrome has the identical 30-second timeout. Capability failures affect different parameters, so the original download-paused failure is not proven to have the same root cause. Assistant focused runs pass; full-run expiry decreases17.8323seconds and remains unexplained. `main-benchmark.log` independently reproduces the cold-open session_expired baseline failure.

Frontend1121passed; focused inventory/scope/trace/wait124passed; build, static hooks, generated contracts, i18n/browser manifests, four architecture contracts, wheel build/install and installed smoke passed. Six bilingual browser scenarios pass with mock provider HTTP and synthetic media (see adjacent artifacts). No paid provider calls. Hosted required checks, desktop installers and other browser engines are not certified here.
