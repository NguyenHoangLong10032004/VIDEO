#!/bin/bash
# T7 · Chạy nền: so GPU và Media Engine khi chạy tương tác, khi chạy bằng LaunchAgent, (tùy chọn) qua SSH và lúc màn hình khóa.
#   bash t7_chay_nen.sh                 # tương tác + LaunchAgent
#   bash t7_chay_nen.sh --ssh           # thêm qua SSH vào chính máy này (bật Remote Login, có khóa SSH không cần mật khẩu)
#   bash t7_chay_nen.sh --khoa-man-hinh # thêm lần chạy LaunchAgent lúc màn hình đang khóa
set -uo pipefail
HERE="$(cd "$(dirname "$0")" && pwd)"
cd "$HERE"
[[ "$(uname -s)" == "Darwin" ]] || { echo "T7 chỉ chạy trên macOS."; exit 1; }
source "$HERE/env.sh"
LABEL="com.hocvien.aichoceo.t7"
PLIST="$HOME/Library/LaunchAgents/$LABEL.plist"
UIDN="$(id -u)"

chay_agent () {   # $1 = tên ngữ cảnh
  local NC="$1"
  rm -f "$HERE/ket-qua/t7_$NC.json"
  mkdir -p "$HOME/Library/LaunchAgents"
  cat > "$PLIST" <<EOF
<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
<plist version="1.0">
<dict>
  <key>Label</key><string>$LABEL</string>
  <key>ProgramArguments</key>
  <array>
    <string>/bin/bash</string><string>-c</string>
    <string>cd "$HERE" &amp;&amp; source env.sh &amp;&amp; python3 t7_kiem_nen.py $NC</string>
  </array>
  <key>RunAtLoad</key><true/>
  <key>StandardOutPath</key><string>$HERE/_nhap/t7_$NC.log</string>
  <key>StandardErrorPath</key><string>$HERE/_nhap/t7_$NC.log</string>
</dict>
</plist>
EOF
  launchctl bootout "gui/$UIDN/$LABEL" 2>/dev/null
  launchctl bootstrap "gui/$UIDN" "$PLIST" || { echo "Không nạp được LaunchAgent."; return 1; }
  for i in $(seq 1 120); do
    [[ -f "$HERE/ket-qua/t7_$NC.json" ]] && break
    sleep 5
  done
  launchctl bootout "gui/$UIDN/$LABEL" 2>/dev/null
  rm -f "$PLIST"
  [[ -f "$HERE/ket-qua/t7_$NC.json" ]] && cat "$HERE/ket-qua/t7_$NC.json" || { echo "LaunchAgent không ra kết quả; xem _nhap/t7_$NC.log"; }
}

echo "· tương tác"; python3 t7_kiem_nen.py tuong-tac
echo "· LaunchAgent"; chay_agent launchagent
if [[ " $* " == *" --ssh "* ]]; then
  echo "· SSH vào chính máy này"
  ssh -o BatchMode=yes "$(whoami)@localhost" "cd '$HERE' && source env.sh && python3 t7_kiem_nen.py ssh" || echo "SSH không chạy được (bật System Settings > General > Sharing > Remote Login, thêm khóa SSH)."
fi
if [[ " $* " == *" --khoa-man-hinh "* ]]; then
  echo "· Khóa màn hình ngay bây giờ (Ctrl + Cmd + Q). Bắt đầu sau 20 giây; mở khóa sau khoảng 2 phút."
  sleep 20
  chay_agent khoa-man-hinh
fi
python3 t7_kiem_nen.py --tong-hop
