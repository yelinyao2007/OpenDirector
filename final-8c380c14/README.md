# Final candidate browser evidence / 最终候选版本浏览器证据

Source: `8c380c14c6dd43fd84f919b54250c59a2711a826`; merged main: `322f98c317322c1ac12541093719c890507b51b0`.

[English workflow](workflow-en-US.mp4) · [中文工作流](workflow-zh-CN.mp4)

Six scenarios passed: text, public image and local image generation in English and Chinese. These use actual OpenDirector UI, shared commands, adapters and persistence with mocked MAGI/NextLabs HTTP. Local input uses the file picker; public input uses the link editor and survives changing the audio parameter. Each result is adopted, decoded and checked after reload, without a duplicate submission. `acceptance.json` maps cases to job and output identities; `state-*.json` and `output-*.mp4` contain matching saved snapshots and bytes.

Inputs: `A slow camera push through a forest`, `Animate the linked image`, `Animate the local image`; four seconds, 16:9, 1080P request, audio disabled. The mock returns a four-second 320×180 silent test pattern. Public reference: `https://assets.example.org/image.png`; local reference: synthetic solid-color PNG. This is not real service, native 1080p, audio-quality, or upload acceptance evidence. No private creative references or real provider credentials are included.

六个场景全部通过，覆盖中英文的文生视频、公开图片链接和本地图片输入。使用真实应用界面、共享命令、适配器和持久化，服务端 HTTP 为模拟。生成结果已采纳并在重开后核验；公开链接在修改音频参数后仍保留。输出是四秒 320×180 无声测试图案，1080P 仅是请求参数。本组证据不证明真实服务调用、原生 1080p、音频质量或真实上传成功；不含私人创作素材或真实凭据。

Reproduce with `tests/browser/nextlabs_server.py`, Vite and `tests/browser/nextlabs_upload.mjs` on the source SHA above. Fixture API port 8537, Vite port 5537. Playwright 1.61.1, Chromium 1248; six cases passed. Separate Release checks remain required.

The recording enables local CJK fonts through FONTCONFIG_FILE. Initial screenshots without these fonts were discarded from this bundle; unchanged source passed all six scenarios again with readable Chinese text.

录制环境通过 FONTCONFIG_FILE 加载本机中文字体，本组已替换缺字截图；应用源码未变，六场景再次通过。
