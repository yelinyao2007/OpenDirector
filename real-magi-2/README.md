# User-supplied MAGI-2 sample / 用户提供的 MAGI-2 实测样片

[Original video bytes / 原始视频](video-8.mp4) · [Preview / 预览](preview.jpg) · [Media probe / 媒体信息](ffprobe.json) · [Verification / 核验记录](verification.json)

The PR author supplied `视频 8.mp4` and identified it as their own 1080p MAGI-2 generation test. The published copy preserves the exact original bytes. This is separate from the synthetic browser fixtures in the parent directory.

PR 作者提供 `视频 8.mp4`，说明它是本人使用 MAGI-2 进行 1080p 生成自测的产物。发布副本与原文件字节完全一致，与上级目录的模拟浏览器测试产物分别标注。

## Verified file properties / 已核验的文件属性

- H.264 video, 1920×1080, 25 fps; duration 5.2 seconds; 4,380,242 bytes.
- AAC audio, 44.1 kHz, stereo; non-silent signal (mean −19.3 dBFS, peak −0.5 dBFS).
- Full video and audio decoding completed without errors. Sampled frames show two characters in period costume, with the reclining character sitting up.
- 已完整解码视频与音频且无错误；文件为 1920×1080、25 帧/秒、5.2 秒，含非静音 AAC 双声道音轨。抽帧可见古装人物及起身动作。

SHA-256: `74387d655bcd5e6374c1a8525c6dc6d1aed98b7e25be5e63048bc75c9eb0a9b0`.

## Provenance limits / 来源核验范围

MAGI-2 origin is reported by the user. The MP4 independently establishes dimensions, decodability and the presence of an audio signal, but does not identify the generating commit, prompt, reference assets, provider task ID or receipts. No NextLabs upload receipt accompanies this sample. The audio track alone does not establish native MAGI-2 audio generation or audio quality. No new billed provider call was made while preparing this evidence. The sample is an output artifact, not a recording of the OpenDirector workflow.

MAGI-2 来源由用户说明。MP4 可独立核验分辨率、可解码性及音轨信号，但不能确定生成时的代码版本、提示词、参考素材、服务商任务 ID 或回执；目前未附 NextLabs 上传回执。存在音轨不等于已证明 MAGI-2 原生音频生成或音频质量。本次整理证据没有发起新的付费调用。样片是生成产物，不是 OpenDirector 操作录屏。

## Reproduce file checks / 复用文件检查

```sh
sha256sum video-8.mp4
ffprobe -v error -show_entries format=duration,size:stream=index,codec_name,codec_type,width,height,r_frame_rate,sample_rate,channels -of json video-8.mp4
ffmpeg -v error -i video-8.mp4 -f null -
ffmpeg -hide_banner -i video-8.mp4 -af volumedetect -vn -f null -
```

## Same-run local record summary / 同次实测本地记录摘要

[Sanitized correlation summary](provenance-summary.json) links the published video SHA-256 to a succeeded MAGI-2 application job, two input-image hashes, the accepted input fingerprint, requested 1080P/audio settings, adoption, and seven checkpoint hashes. These are selected local application facts independently checked against the original files; the original prompt, images and raw records remain private. This summary is not an original provider receipt. Exact generating application SHA/dirty-tree state and the same-job NextLabs completion receipt remain unavailable. It does not complete the real-service provenance chain.

[脱敏关联摘要](provenance-summary.json) 将已公开视频的 SHA-256 与本地成功的 MAGI-2 任务、两张输入图哈希、接受的输入指纹、1080P/音频请求参数、结果采纳和七个检查点哈希对应。已对照本地原文件检查；原始提示词、图片和原始记录仍未公开。摘要不是服务商原始回执；实测运行代码 SHA/未提交状态及同次 NextLabs 上传确认仍缺失，不能据此声称完整的真实服务来源链已经成立。
