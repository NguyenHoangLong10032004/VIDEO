#!/bin/bash
# Cài môi trường cho kit và bộ test trên Mac (Apple Silicon). Chạy một lần:  bash setup-mac.sh
# Cần: macOS 14 trở lên, Homebrew (https://brew.sh), mạng Internet.
set -euo pipefail
HERE="$(cd "$(dirname "$0")" && pwd)"
cd "$HERE"

[[ "$(uname -s)" == "Darwin" ]] || { echo "Script này chỉ chạy trên macOS."; exit 1; }
[[ "$(uname -m)" == "arm64" ]] || echo "CẢNH BÁO: máy không phải Apple Silicon. -q:v của VideoToolbox và MLX sẽ không chạy."
command -v brew >/dev/null || { echo "Chưa có Homebrew. Cài theo https://brew.sh rồi chạy lại."; exit 1; }

echo "· ffmpeg (bản Homebrew có VideoToolbox)"
brew list ffmpeg >/dev/null 2>&1 || brew install ffmpeg
echo "· Python 3.12"
brew list python@3.12 >/dev/null 2>&1 || brew install python@3.12
PY="$(brew --prefix python@3.12)/bin/python3.12"

echo "· môi trường Python riêng: $HERE/.venv"
[[ -d .venv ]] || "$PY" -m venv .venv
source .venv/bin/activate
python -m pip install -q -U pip
python -m pip install -q numpy pillow playwright psutil
python -m pip install -q mlx || echo "  (MLX không cài được: chỉ ảnh hưởng phép thử cộng blur trên GPU)"
python -m pip install -q sherpa-onnx || echo "  (sherpa-onnx không cài được: chỉ ảnh hưởng lệnh align khớp giọng, bộ test không cần)"

echo "· Chromium cho Playwright (bản headless gọn và bản đầy đủ)"
python -m playwright install chromium

echo "· kiểm nhanh"
ffmpeg -hide_banner -encoders 2>/dev/null | grep -E "h264_videotoolbox|hevc_videotoolbox|prores_videotoolbox" || echo "  ffmpeg KHÔNG có VideoToolbox"
python - <<'EOF'
from playwright.sync_api import sync_playwright
with sync_playwright() as pw:
    b = pw.chromium.launch(); print("  Chromium", b.version); b.close()
EOF
echo
echo "Xong. Mỗi lần mở Terminal mới:  source $HERE/env.sh"
echo "Chạy cả bộ test:                 bash $HERE/chay-tat-ca.sh"
