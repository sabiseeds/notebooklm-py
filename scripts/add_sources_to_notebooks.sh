#!/usr/bin/env bash
# Script: add_sources_to_notebooks.sh
# Mục đích: Thêm thông tin cập nhật IKI Village, An Khai Hung và BDS TP HCM vào NotebookLM
# Ngày: Tháng 5/2026
# Cách dùng: bash scripts/add_sources_to_notebooks.sh

set -e

SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"
NOTEBOOK1_ID="fedff7a0-887a-485c-bb52-7f7174c9c429"
NOTEBOOK2_ID="c12f14d9-2ae4-41d5-bdcc-38843b4d0498"
TODAY=$(date +"%Y-%m-%d")

echo "=================================================="
echo "  Thêm sources vào NotebookLM - $TODAY"
echo "=================================================="

# Kiểm tra auth
echo ""
echo "[1/4] Kiểm tra xác thực..."
notebooklm list > /dev/null 2>&1 || {
    echo "ERROR: Chưa đăng nhập NotebookLM."
    echo "Vui lòng thực hiện một trong các cách sau:"
    echo "  1. Chạy: notebooklm login"
    echo "  2. Đặt biến môi trường: export NOTEBOOKLM_AUTH_JSON='...'"
    echo "  3. Copy file: cp /path/to/storage_state.json ~/.notebooklm/profiles/default/storage_state.json"
    exit 1
}
echo "✓ Xác thực thành công"

# ==============================================================
# NOTEBOOK 1: IKI Village & An Khai Hung
# ==============================================================
echo ""
echo "[2/4] Thêm sources vào Notebook 1: IKI Village & An Khai Hung"
echo "  Notebook ID: $NOTEBOOK1_ID"

# Thêm text tổng hợp
echo "  → Thêm nội dung tổng hợp IKI Village (text)..."
notebooklm source add \
    --notebook "$NOTEBOOK1_ID" \
    --title "Tổng hợp IKI Village & An Khai Hung - $TODAY" \
    "$(cat "$SCRIPT_DIR/content_iki_village.txt")"

# Thêm các URL báo chí
echo "  → Thêm URL bài báo Dân Trí..."
notebooklm source add \
    --notebook "$NOTEBOOK1_ID" \
    "https://dantri.com.vn/bat-dong-san/du-an-iki-village-mat-tien-vanh-dai-3-tphcm-chinh-thuc-khoi-cong-20260417214111369.htm" || echo "    (Bỏ qua nếu URL không truy cập được)"

echo "  → Thêm URL bài báo VnExpress..."
notebooklm source add \
    --notebook "$NOTEBOOK1_ID" \
    "https://vnexpress.net/vanh-dai-3-tp-hcm-tao-loi-the-cho-can-ho-iki-village-5066388.html" || echo "    (Bỏ qua nếu URL không truy cập được)"

echo "  → Thêm URL bài báo VietnamNet..."
notebooklm source add \
    --notebook "$NOTEBOOK1_ID" \
    "https://vietnamnet.vn/khoi-cong-du-an-iki-village-tai-cua-ngo-phia-dong-tp-hcm-2507810.html" || echo "    (Bỏ qua nếu URL không truy cập được)"

echo "  → Thêm URL bài báo CafeF..."
notebooklm source add \
    --notebook "$NOTEBOOK1_ID" \
    "https://cafef.vn/vanh-dai-3-mo-truc-ket-noi-iki-village-dinh-hinh-an-tru-thinh-vuong-188260424170723056.chn" || echo "    (Bỏ qua nếu URL không truy cập được)"

echo "  → Thêm URL Nhịp Cầu Đầu Tư..."
notebooklm source add \
    --notebook "$NOTEBOOK1_ID" \
    "https://nhipcaudautu.vn/su-kien-doanh-nghiep/an-khai-hung-khoi-cong-iki-village-he-sinh-thai-an-tru-thinh-vuong-3364886/" || echo "    (Bỏ qua nếu URL không truy cập được)"

echo "  ✓ Notebook 1 hoàn thành"

# ==============================================================
# NOTEBOOK 2: BDS TP HCM
# ==============================================================
echo ""
echo "[3/4] Thêm sources vào Notebook 2: Thị trường BDS TP HCM"
echo "  Notebook ID: $NOTEBOOK2_ID"

# Thêm text tổng hợp
echo "  → Thêm nội dung tổng hợp BDS TP HCM (text)..."
notebooklm source add \
    --notebook "$NOTEBOOK2_ID" \
    --title "Thị trường BDS Chung cư TP HCM - $TODAY" \
    "$(cat "$SCRIPT_DIR/content_bds_hcm.txt")"

# Thêm các URL báo chí
echo "  → Thêm URL DoanhnghiepHoiNhap (Quý II/2026)..."
notebooklm source add \
    --notebook "$NOTEBOOK2_ID" \
    "https://doanhnghiephoinhap.vn/bat-dong-san-tphcm-quy-ii2026-thi-truong-nin-tho-cho-luc-cau-gia-van-chua-ha-nhiet-132477.html" || echo "    (Bỏ qua nếu URL không truy cập được)"

echo "  → Thêm URL Reatimes (nguồn cung vs lãi suất)..."
notebooklm source add \
    --notebook "$NOTEBOOK2_ID" \
    "https://reatimes.vn/thi-truong-bat-dong-san-buoc-vao-quy-ii-2026-nguon-cung-tang-thanh-khoan-hut-hoi-duoi-ap-luc-lai-suat-202260417165913433.htm" || echo "    (Bỏ qua nếu URL không truy cập được)"

echo "  → Thêm URL VnExpress (BDS 2026)..."
notebooklm source add \
    --notebook "$NOTEBOOK2_ID" \
    "https://vnexpress.net/bat-dong-san-2026-nam-sang-loc-dau-co-huong-ve-nhu-cau-o-thuc-5041618.html" || echo "    (Bỏ qua nếu URL không truy cập được)"

echo "  → Thêm URL TienPhong (lý do giá tăng)..."
notebooklm source add \
    --notebook "$NOTEBOOK2_ID" \
    "https://tienphong.vn/ly-do-gia-can-ho-chung-cu-o-tphcm-tang-vot-nam-2026-post1813376.tpo" || echo "    (Bỏ qua nếu URL không truy cập được)"

echo "  → Thêm URL NhaDauTu (giá tăng 3%/quý)..."
notebooklm source add \
    --notebook "$NOTEBOOK2_ID" \
    "https://nhadautu.vn/gia-can-ho-tphcm-tang-3-sau-moi-quy-d104210.html" || echo "    (Bỏ qua nếu URL không truy cập được)"

echo "  ✓ Notebook 2 hoàn thành"

# ==============================================================
# HOÀN THÀNH
# ==============================================================
echo ""
echo "[4/4] Kiểm tra sources đã thêm..."
echo "  Notebook 1 (IKI Village):"
notebooklm source list --notebook "$NOTEBOOK1_ID" 2>/dev/null || echo "  (Không thể liệt kê)"
echo ""
echo "  Notebook 2 (BDS TP HCM):"
notebooklm source list --notebook "$NOTEBOOK2_ID" 2>/dev/null || echo "  (Không thể liệt kê)"

echo ""
echo "=================================================="
echo "  ✅ HOÀN THÀNH! Sources đã được thêm vào cả 2 notebooks"
echo "  Notebook 1: https://notebooklm.google.com/notebook/fedff7a0-887a-485c-bb52-7f7174c9c429"
echo "  Notebook 2: https://notebooklm.google.com/notebook/c12f14d9-2ae4-41d5-bdcc-38843b4d0498"
echo "=================================================="
