# Same-order diagnostic full run

Candidate `fd2cf9923209b0dc4e34c81a09a4856521463532`, target main `3d5a6e76953c8d153d2fe5110af39c3a93bc2c76`.

The complete, unfiltered 3978-case run finished **3856 passed, 121 skipped, 1 failed** in1673.02seconds. Inventory accounting passes; **151 protected representatives passed and 1 failed**. The failed case is `test_request_capability_acceptance.py::test_minimax_fixed_response_format_is_checked_before_acceptance[False-http]`, at the assertion that the HTTP command is rejected. Actual receipt was accepted. This is not a passing full suite or execution gate.

This run uses the same test order and source snapshot as the prior run, with dedicated Chromium headless shell156.0.8078.4. `pr685_full_observe.py` adds read-only wall/monotonic clock sampling and assistant renewal observation; it does not inject clock values or alter assertions. The prior assistant failure, publication-lock recovery case and complete Chrome export case passed in this run. The earlier failed full run remains in ../validation and is not replaced.

The observer records a backward wall-clock jump of18.168445seconds during the failing MiniMax case, with monotonic time continuing. The separate `pr685_capability_clock_replay.py` intentionally injects that offset only at capability observation to test the mechanism. On both candidate and main, it produces observation_time_invalid, discards the declaration, and fails the same accepted-versus-rejected assertion. Natural isolated controls pass on both. The controlled replay is not another natural reproduction; the original full run did not record the probe's internal reason, so correlation plus this sufficient mechanism is not claimed as exhaustive proof of that event's cause. No assertion, production timeout, or application clock was changed.

The baseline-integrity report compares695 tracked application/test blobs with main. The only difference is the additional publication-lock regression in test_creation_generation_service.py; that file is not the target of these capability checks. Application code, the target test and its helper sources match pinned main.

Reproduce the complete run from the candidate checkout with `PYTHONPATH=/tmp:packages/core/src:apps/api/src`, placing the observer module on that Python path, setting `PR685_DIAGNOSTICS`, `OPENDIRECTOR_CHROME_BIN` to the dedicated headless shell and `FONTCONFIG_FILE` to the local CJK font configuration; run `python -m pytest -p pr685_full_observe tests -q -ra --junitxml=full-observed.xml --ci-profile=full-observed.json`. The controlled replay uses `-p pr685_capability_clock_replay`, `PR685_CLOCK_REPLAY_LOG`, and only the exact failing node ID. Omit the plugin for natural controls. Provider HTTP in this test is mocked; no paid provider calls occurred.

完整诊断运行仍失败：3856通过、121跳过、1失败；受保护代表用例151通过、1失败。失败用例运行期间记录到墙上时钟回退约18.17秒。候选与main上的受控回放均复现同一断言，普通单测对照均通过。这证明一种足以触发失败的机制，不将其描述为完整运行的全部根因证据，也不以单测通过替代完整测试或最终SHA的CI。
