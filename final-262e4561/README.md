# Final-candidate bilingual browser evidence

Source: `262e45619eda351082292b82f9b90b7ea0268a0c`; merged main: `3d5a6e76953c8d153d2fe5110af39c3a93bc2c76`.

Six scenarios passed: text, public image URL, and local image in English and Chinese. Actual OpenDirector UI, shared commands, provider adapter, persistence, adoption and reload are exercised; provider HTTP is mocked. Public links survive another parameter edit. Each output's SHA-256 matches the persisted job and asset; all six outputs and both workflow recordings fully decode. Chinese and English screenshots were inspected with local CJK fonts enabled.

Outputs are four-second 320×180 silent test patterns. 1080P is a submitted parameter, not the output dimensions of this fixture. These artifacts do not demonstrate paid provider calls, native1080p, native audio quality or real NextLabs upload. No private creative materials or real credentials are included.

Reproduce using tests/browser/nextlabs_server.py on port8547, Vite on5547 and tests/browser/nextlabs_upload.mjs, with Playwright1.61.1/Chromium1248 and FONTCONFIG_FILE configured for CJK fonts. acceptance.json connects each scenario to its persisted state and output bytes. Required hosted CI remains a separate gate.

六个场景覆盖中英文的文生视频、公开图片链接和本地图片输入。真实界面、共享命令、适配器、持久化、采纳和重开均参与验证，供应商 HTTP 为模拟。输出为四秒320×180无声测试图案；1080P仅是请求参数，不证明真实服务、原生音频或真实上传。产物哈希与保存的任务和资产对应，八个视频全部解码通过。
