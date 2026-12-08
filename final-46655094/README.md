# PR #685 security and main synchronization evidence

Candidate: `4665509458159b0560c0c663c0a48a66ecb73ce7`.
Base/main: `9f36272b3190177912e15fbb4326235363d51854`.

The acceptance report keeps canonical project/job/asset UUIDs and constant locale/scenario/route values. Five focused tests pass. The original mapping extracted from f94e7e05 fails four malformed-input rejection tests and passes identity preservation. Whole-PR static checks,156 focused Python tests,1179 frontend tests,build,i18n,contracts/imports and module registration pass. These are focused checks, not a current full-Python-suite claim.

Six final bilingual scenarios use actual OpenDirector/shared commands with simulated provider HTTP: text, public image URL and local image. State/output hashes and acceptance IDs are correlated; six output videos and two recordings are fully decoded. Outputs are silent four-second320x180 test patterns;1080P is a request parameter. No paid-service or native-audio claim is made.

The initial successful run lacked CJK fonts. The first font-enabled rerun timed out waiting for a node after reload; its log is retained, with no claim to have established the cause. The unchanged script completed all six scenarios on a subsequent diagnostic run with CJK fonts; final artifacts come from that run. Hosted CodeQL alert clearance and required checks are separate gates.

Reproduce: run tests/browser/nextlabs_server.py on8599 with an isolated root, Vite on5599, then tests/browser/nextlabs_upload.mjs with CREATION_API_URL,CREATION_WEB_URL,CREATION_SCREENSHOTS and a CJK-capable FONTCONFIG_FILE. Chromium headless shell1248 and Playwright1.61.1 were used.

中英文六个场景使用真实界面与共享命令，供应商HTTP为模拟。校验报告中的项目、任务、素材ID与持久化状态和输出哈希一致。完整解码六份模拟产物及两份录屏。保留缺字体和刷新超时的早期记录，不将后者认定为基线偶发故障。当前验证为定向回归，并非新版本全量Python测试通过；CodeQL与必需检查仍需在GitHub确认。
