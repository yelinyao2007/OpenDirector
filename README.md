# OpenDirector PR #685 review evidence

Tested source: `526afd6b4d0ef152169b1f78dc219111a1a60ac6`.
Target main: `93bd25b08a53633c08a9d904b1043e8cf6c2de65`.

The workflow artifacts described below are synthetic, isolated fixtures. The real OpenDirector application, shared business commands, file validation, provider adapter and persistence run against mocked NextLabs/MAGI HTTP. No real provider account, upload, billing, generation quality, audio output or provider latency is verified. Generated MP4s contain a four-second 320x180 test pattern, not native 1080p model output. Audio generation is disabled.

## Supplemental user-run sample

[Real MAGI-2 sample reported by the user](real-magi-2/README.md): original 1920×1080 video, media probe and checksum. Keep its user-attested provider provenance distinct from the independently checked file properties and the mocked workflows below. The source revision and provider/upload receipts for this sample are not available.

[用户实测补充](real-magi-2/README.md)：保留原始 1080p 视频，附媒体检查与校验和；区分用户提供的服务商来源说明、独立核验的文件属性和下方模拟工作流。尚未提供样片对应的代码版本及生成／上传回执。

## Workflows

- [English recording](workflow-en-US.mp4)
- [Chinese recording](workflow-zh-CN.mp4)

Each recording configures the MAGI-2 service and separate upload token, then exercises text-only, public-image-link and local-image-reference generation. Local PNGs use the real browser file picker. Generation objects and local reference relationships are prepared through the shared creation client; the recording does not claim manual dragging/wiring. Audio is disabled through the settings UI, Generate is clicked, the adopted video is decoded, and the page is reloaded to verify persistence and absence of repeated submission. Public URLs are entered using the actual link editor.

Inputs: `A slow camera push through a forest`, `Animate the linked image`, `Animate the local image`; four seconds, 16:9, 1080P request, audio disabled. Remote image URL: `https://assets.example.org/image.png` (mocked). Local image: synthetic 320x180 solid RGB PNG.

For each `text`, `remote`, `local` case and `en-US`, `zh-CN` locale, `output-CASE-LOCALE.mp4` is the exact downloaded/adopted artifact and `state-CASE-LOCALE.json` is the saved project snapshot. The test double intentionally returns the same bytes for each case. `acceptance.json` identifies corresponding projects, jobs and adopted assets. PNGs show service setup, parameters and reloaded results.

## Reproduction

Run `tests/browser/nextlabs_server.py --port 8507` with the project Python environment, Vite with `OPENDIRECTOR_API_URL=http://127.0.0.1:8507` on port 5507, and `node tests/browser/nextlabs_upload.mjs` with Playwright/Chromium installed. See the repository validation guide for browser environment overrides.

The first merged-candidate run timed out waiting for the settings capability label; rerunning unchanged source passed. A subsequent expanded public-link scenario exposed actual reference loss after editing audio (`1 !== 2` submitted parts). Commit `526afd6b` fixes that boundary; the six-scenario browser run passes. `magiSettings.test.ts` also fails on original PR head `55d699f2` with `referenceMediaUrls` becoming undefined and passes after the fix. The upload-token API test fails with HTTP 422 on original head and passes after implementation.

Seedance uses the existing Ark adapter. [English preset recording](seedance-en-US.mp4) and [Chinese preset recording](seedance-zh-CN.mp4) show selecting, saving and reloading its connection preset on the same tested source. Its generation wire format is unit-tested with mocked HTTP; this bundle does not claim browser generation or live-service acceptance for Seedance. Full Release checks remain a separate CI gate.
