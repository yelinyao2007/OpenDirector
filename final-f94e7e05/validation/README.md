# Final-head validation

Application head f94e7e05a1a62a957c025f39b1aed3b2cf88fbb7; main cf22c00507abaab5bbc1917698022ee6b2a2d021.

Three complete CPU shards: core 2765 passed /95 skipped, agent-cli 480 passed /26 skipped, media 768 passed. Total 4013 passed /121 skipped /0 failed. The require-executed audit matches all 4134 collected identities, all 181 modules exactly once and all 152 protected representatives passed. Skip reasons are retained in each complete log. Profiles contain the exact candidate SHA. Source was copied from the index and compared before execution.

Run each resolved list from scripts/ci/check_test_layers.py --list-shard with pytest -q -ra -m cpu --ci-profile=<shard>.json, using absolute source PYTHONPATH and isolated basetemp/cache directories. Collect tests --collect-only -q -m cpu to an inventory profile, then run check_test_layers.py --profile <inventory> --shard-profiles <core> <agent-cli> <media> --require-executed. Python3.12.3, pytest9.1.1, Node24.22.1. OPENDIRECTOR_CHROME_BIN points to Chromium1248 dedicated headless shell. The full runs do not load the controlled clock plugin.

The separate controlled_clock_probe.py changes only a probe's default wall-clock dependency for diagnosis; explicit test clocks are retained. Under its nominal -15.28-second offset, old main de48ba14 gives8failed, prior candidate c1027a4e gives7failed/1passed, corrected final candidate gives8passed. Host wall time itself is unstable; do not infer every historical failure's cause from these controls. The eight original negative-evidence/recovery assertions remain intact. The original full failures and clock observations are preserved in ../../sync-dec7/validation, attributed to c1027a4e rather than this head.

All1166 frontend tests, build, static checks, i18n3978keys, browser manifests/locales, contracts and4import boundaries pass. Six bilingual UI scenarios pass. The first current-head browser attempt failed on reload with ERR_NETWORK_CHANGED; its log is preserved. The unchanged script's subsequent full run passed. Fixtures are synthetic and provider HTTP is mocked; browser recordings and outputs do not establish live provider generation or native audio.

Final-head hosted CI, native Windows, other browser engines and installed-package qualification remain separate gates. Historical real-sample application SHA and same-job NextLabs completion receipt remain unavailable.
