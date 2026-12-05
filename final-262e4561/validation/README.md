# Candidate validation

Head: `262e45619eda351082292b82f9b90b7ea0268a0c`
Base: `3d5a6e76953c8d153d2fe5110af39c3a93bc2c76`

Full unfiltered pytest: **3854 passed, 121 skipped, 2 failed**, 1555.02 seconds. Python 3.12.3, pytest 9.1.1, locked repository requirements, Linux. `python.json` records all 3977 collected identities, outcomes and metadata. Complete inventory audit passed; all 152 protected representative cases passed. The full suite did not pass.

1. Batch-result workflow `[False]`: the additional accepted submission reached `recover -> directory -> _find(db)` during a competing publication and raised filelock Timeout. The single case passed separately on candidate and base; all 13 workflow tests passed on base. No natural same-failure baseline reproduction is established. Cause remains unresolved.
2. Real Chrome motion export: no terminal state within 30 seconds (`final_status is None`). The same test failed at the identical assertion on exact base; see `chrome-main.log`. No assertion or deadline was changed.

The single-case and full-module probes are diagnostic only; they do not replace the failed complete run. Skips cover unavailable/opt-in runtimes and platform coverage; inspect the full log for reasons.

Other validation: 170 focused Python tests, 1139 frontend tests, whole-PR static checks, four architecture contracts, production build, i18n, generated contracts, clean wheel install and installed smoke without Node passed. Browser artifacts in the parent directory use mock provider HTTP and synthetic media. No paid provider calls were made. Hosted final-head Release checks and other required statuses remain pending.
