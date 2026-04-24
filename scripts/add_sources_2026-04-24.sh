#!/bin/bash
# Script thêm nguồn tin mới nhất vào 2 notebook NotebookLM
# Chạy sau khi đã đăng nhập: notebooklm login
# Ngày cập nhật: 24/04/2026

set -e

NOTEBOOK_IKI="fedff7a0-887a-485c-bb52-7f7174c9c429"
NOTEBOOK_HCMC="c12f14d9-2ae4-41d5-bdcc-38843b4d0498"

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

echo "============================================="
echo "THÊM NGUỒN TIN MỚI NHẤT - 24/04/2026"
echo "============================================="

# ---- NOTEBOOK 1: IKI VILLAGE & AN KHẢI HƯNG ----
echo ""
echo "📚 NOTEBOOK 1: IKI Village & An Khải Hưng"
echo "   ID: $NOTEBOOK_IKI"
echo "---------------------------------------------"

# Thêm tóm tắt văn bản tổng hợp
echo "  ➜ Thêm tóm tắt tổng hợp..."
notebooklm source add "$SCRIPT_DIR/notebooklm_data/iki_village_update_2026-04-24.txt" \
  -n "$NOTEBOOK_IKI" \
  --title "IKI Village - Cập nhật 24/04/2026 (Khởi công + Tóm tắt)"

# Thêm các URL tin tức
echo "  ➜ Thêm URL VietnamNet..."
notebooklm source add "https://vietnamnet.vn/khoi-cong-du-an-iki-village-tai-cua-ngo-phia-dong-tp-hcm-2507810.html" \
  -n "$NOTEBOOK_IKI"

echo "  ➜ Thêm URL Nhịp Cầu Đầu Tư..."
notebooklm source add "https://nhipcaudautu.vn/su-kien-doanh-nghiep/an-khai-hung-khoi-cong-iki-village-he-sinh-thai-an-tru-thinh-vuong-3364886/" \
  -n "$NOTEBOOK_IKI"

echo "  ➜ Thêm URL CafeLand..."
notebooklm source add "https://cafeland.vn/du-an/iki-village-du-an-can-ho-tai-tphcm-5359.html" \
  -n "$NOTEBOOK_IKI"

echo "  ➜ Thêm URL Doanh Nhân Sài Gòn..."
notebooklm source add "https://doanhnhansaigon.vn/iki-village-dem-toi-trai-nghiem-song-biet-thu-giua-tang-khong-335831.html" \
  -n "$NOTEBOOK_IKI"

echo "  ➜ Thêm URL Thương Gia Online..."
notebooklm source add "https://thuonggiaonline.vn/an-khai-hung-khoi-cong-du-an-iki-village-tai-khu-dong-tp-ho-chi-minh-post569603.html" \
  -n "$NOTEBOOK_IKI"

echo "  ➜ Thêm URL SkyReal (Pháp lý)..."
notebooklm source add "https://skyreal.com.vn/du-an/iki-village/" \
  -n "$NOTEBOOK_IKI"

echo "  ✅ Notebook 1 hoàn thành!"

# ---- NOTEBOOK 2: BĐS TP.HCM ----
echo ""
echo "📚 NOTEBOOK 2: Thị trường BĐS TP.HCM"
echo "   ID: $NOTEBOOK_HCMC"
echo "---------------------------------------------"

# Thêm tóm tắt văn bản tổng hợp
echo "  ➜ Thêm tóm tắt tổng hợp..."
notebooklm source add "$SCRIPT_DIR/notebooklm_data/hcmc_realestate_update_2026-04-24.txt" \
  -n "$NOTEBOOK_HCMC" \
  --title "BĐS TP.HCM - Cập nhật 24/04/2026 (Quý I & Tháng 4)"

# Thêm các URL tin tức
echo "  ➜ Thêm URL Tạp chí KTTC (Quý I)..."
notebooklm source add "https://tapchikinhtetaichinh.vn/thi-truong-can-ho-chung-cu-quy-i2026-lech-cung-can-ho-hang-a-ap-dao-153950.html" \
  -n "$NOTEBOOK_HCMC"

echo "  ➜ Thêm URL Báo Đấu Thầu (Thanh khoản)..."
notebooklm source add "https://baodauthau.vn/bat-dong-san-tphcm-quy-i2026-thanh-khoan-suy-yeu-thi-truong-tu-sang-loc-post196963.html" \
  -n "$NOTEBOOK_HCMC"

echo "  ➜ Thêm URL CafeF (Giá kỷ lục)..."
notebooklm source add "https://cafef.vn/tphcm-gia-can-ho-van-rat-cao-khu-vuc-trung-tam-len-toi-278-trieu-dong-m-188260424064516877.chn" \
  -n "$NOTEBOOK_HCMC"

echo "  ➜ Thêm URL NLD (56% nguồn cung >110tr)..."
notebooklm source add "https://nld.com.vn/56-nguon-cung-can-ho-o-tphcm-vuot-110-trieu-dong-m-196260407135037718.htm" \
  -n "$NOTEBOOK_HCMC"

echo "  ➜ Thêm URL Người Đưa Tin (Hụt hơi đầu 2026)..."
notebooklm source add "https://www.nguoiduatin.vn/bat-dong-san-tphcm-hut-hoi-dau-2026-nguon-cung-bung-no-nguoi-mua-quay-lung-vi-lai-suat-cao-204260419105825394.htm" \
  -n "$NOTEBOOK_HCMC"

echo "  ➜ Thêm URL VietnamNet (Lãi suất vay)..."
notebooklm source add "https://vietnamnet.vn/vay-mua-nha-nam-2026-lai-suat-cao-dieu-kien-con-ngat-ngheo-hon-2487612.html" \
  -n "$NOTEBOOK_HCMC"

echo "  ➜ Thêm URL Doanh Nghiệp Hội Nhập (Dự báo Q2)..."
notebooklm source add "https://doanhnghiephoinhap.vn/bat-dong-san-tphcm-quy-ii2026-thi-truong-nin-tho-cho-luc-cau-gia-van-chua-ha-nhiet-132477.html" \
  -n "$NOTEBOOK_HCMC"

echo "  ➜ Thêm URL PLO (Tiền sử dụng đất)..."
notebooklm source add "https://plo.vn/tien-su-dung-dat-moi-de-nang-gia-can-ho-so-cap-bat-tang-post904935.html" \
  -n "$NOTEBOOK_HCMC"

echo "  ➜ Thêm URL Nhân Dân (Nhu cầu 50% cả nước)..."
notebooklm source add "https://nhandan.vn/dau-2026-nhu-cau-tim-kiem-bat-dong-san-thanh-pho-ho-chi-minh-chiem-50-ca-nuoc-post945905.html" \
  -n "$NOTEBOOK_HCMC"

echo "  ✅ Notebook 2 hoàn thành!"

echo ""
echo "============================================="
echo "✅ HOÀN THÀNH - Tất cả sources đã được thêm!"
echo "   Kiểm tra tại: https://notebooklm.google.com"
echo "============================================="
