# Skills cho Claude Code

Hai skill giúp Claude viết prompt video tốt hơn:

- `video-prompt/`: quy trình và mẫu prompt cho Google Flow (Omni / Veo), lỗi hay gặp, checklist soát clip.
- `cinematic-video-prompt/`: từ điển góc máy, ánh sáng, bố cục, màu, cảm xúc (giấy phép MIT, tác giả ghi trong `LICENSE`).

## Cài

Chép hai thư mục vào thư mục skills của Claude Code:

```powershell
# Windows (PowerShell), chạy trong thư mục flow-video-kit
New-Item -ItemType Directory -Force "$env:USERPROFILE\.claude\skills" | Out-Null
Copy-Item -Recurse -Force skills\video-prompt, skills\cinematic-video-prompt "$env:USERPROFILE\.claude\skills\"
```

```bash
# macOS / Linux
mkdir -p ~/.claude/skills && cp -r skills/video-prompt skills/cinematic-video-prompt ~/.claude/skills/
```

Mở lại Claude Code. Gõ `/video-prompt` hoặc chỉ cần nói "viết prompt video …", skill tự nạp.
