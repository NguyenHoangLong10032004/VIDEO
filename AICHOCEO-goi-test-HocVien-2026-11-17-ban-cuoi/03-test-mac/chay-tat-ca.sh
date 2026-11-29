#!/bin/bash
# Chạy bộ test T1–T8 theo thứ tự, rồi gom kết quả vào ket-qua/BAO-CAO-MAY.md.
#   bash chay-tat-ca.sh            # đầy đủ (khoảng 30–90 phút tùy máy)
#   bash chay-tat-ca.sh --nhanh    # bản rút gọn để thử bộ test có chạy không (vài phút)
# T7 (chạy nền) cần thao tác tay nên chạy riêng: bash t7_chay_nen.sh
set -uo pipefail
HERE="$(cd "$(dirname "$0")" && pwd)"
cd "$HERE"
source "$HERE/env.sh"
F="${1:-}"
mkdir -p ket-qua
for t in t1_moi_truong t2_gpu t3_toc_do t4_ma_hoa t5_so_khung t6_song_song t8_phim_vi_du; do
  echo; echo "=================== $t ==================="
  python3 "$t.py" $F 2>&1 | tee "ket-qua/$t.log"
done
python3 tong_hop.py
echo; echo "Xong. Kết quả: $HERE/ket-qua/BAO-CAO-MAY.md (gửi cả thư mục ket-qua/ về Bluebolt, trừ các file .mp4 lớn nếu cần)."
