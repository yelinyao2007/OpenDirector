# Candidate validation

Candidate: `fd2cf9923209b0dc4e34c81a09a4856521463532`; base: `3d5a6e76953c8d153d2fe5110af39c3a93bc2c76`.

A deterministic test pauses a real publication after journaling, resumes an already accepted job and checks exactly one generated result plus preserved hidden-canvas state. It fails with publication-lock Timeout on the original candidate and exact main, and passes after reusing the published-manifest read path. This verifies the mechanism; it does not claim the controlled schedule was observed in the earlier full run.

148 related Python tests and all1139 frontend tests passed. Whole-PR static checks, production build, i18n3956keys, browser locale/manifest, generated contracts, four architecture contracts, isolated wheel build, fresh locked installation and installed smoke without Node passed. The six browser scenarios and all eight decoded videos are in the parent directory; provider HTTP is mocked.

The unchanged real Chrome export/audio-sync/stage-upload/cancel test passes with the installed dedicated Chromium headless shell156.0.8078.4: candidate4.34s and main4.13s. The ordinary Chrome executable of the same version fails the original30s terminal-state deadline on both revisions. Read-only sampling observed a hidden render page awaiting seekAndReady at frame0; experimental focus emulation permits frame progress but still misses the deadline. No renderer changes, relaxed assertions or increased timeouts were committed. Ordinary-Chrome compatibility remains separately recorded.

The complete3978-case run using dedicated headless shell is still running. Earlier fd2cf992 attempts were interrupted, not passed. Do not interpret focused results as a full-suite pass or successful hosted CI. The prior262e4561 full failed run remains preserved in its own directory.

Wheel SHA256: `950c02fea532f9e991aa6166873168100bee1089cf44d57476fc5d4cc16e3446`.
