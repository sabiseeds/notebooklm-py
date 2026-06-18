#!/usr/bin/env bash
# Script: Thêm nguồn tin ngày 18/06/2026 vào NotebookLM
# Yêu cầu: Đã đăng nhập bằng `notebooklm login`
# Hoặc đặt biến môi trường: export NOTEBOOKLM_AUTH_JSON='...'

set -e

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

NOTEBOOK_IKI="fedff7a0-887a-485c-bb52-7f7174c9c429"
NOTEBOOK_BDS="c12f14d9-2ae4-41d5-bdcc-38843b4d0498"

echo "=== Thêm nguồn cho Notebook: IKI Village & An Khai Hung ==="
echo "Notebook ID: $NOTEBOOK_IKI"

# Thêm bản tóm tắt văn bản tổng hợp
notebooklm source add -n "$NOTEBOOK_IKI" \
  "$SCRIPT_DIR/2026-06-18-iki-village-an-khai-hung.txt" \
  --title "Tổng hợp IKI Village & An Khai Hung - 18/06/2026"

# Thêm các URL nguồn
echo "Đang thêm các URL nguồn..."

notebooklm source add -n "$NOTEBOOK_IKI" \
  "https://vnexpress.net/vanh-dai-3-tp-hcm-tao-loi-the-cho-can-ho-iki-village-5066388.html" \
  --title "[VnExpress] Vành đai 3 tạo lợi thế cho IKI Village"

notebooklm source add -n "$NOTEBOOK_IKI" \
  "https://vietnamnet.vn/khoi-cong-du-an-iki-village-tai-cua-ngo-phia-dong-tp-hcm-2507810.html" \
  --title "[VietnamNet] Khởi công IKI Village cửa ngõ phía Đông"

notebooklm source add -n "$NOTEBOOK_IKI" \
  "https://nhipcaudautu.vn/su-kien-doanh-nghiep/an-khai-hung-khoi-cong-iki-village-he-sinh-thai-an-tru-thinh-vuong-3364886/" \
  --title "[Nhịp Cầu Đầu Tư] An Khải Hưng - IKI Village hệ sinh thái An Trú"

notebooklm source add -n "$NOTEBOOK_IKI" \
  "https://vir.com.vn/an-khai-hung-launches-iki-village-residential-project-in-ho-chi-minh-city-150942.html" \
  --title "[VIR EN] An Khai Hung launches IKI Village"

notebooklm source add -n "$NOTEBOOK_IKI" \
  "https://doanhnghiepkinhtexanh.vn/an-khai-hung-khoi-cong-du-an-iki-village-bo-sung-nguon-cung-can-ho-song-xanh-tai-khu-dong-tphcm-a47167.html" \
  --title "[DN Kinh Tế Xanh] IKI Village nguồn cung căn hộ sống xanh"

notebooklm source add -n "$NOTEBOOK_IKI" \
  "https://baoquocte.vn/chinh-thuc-khoi-cong-du-an-iki-village-383033.html" \
  --title "[Báo Quốc Tế] Chính thức khởi công IKI Village"

echo ""
echo "=== Thêm nguồn cho Notebook: Thị trường BĐS TP.HCM ==="
echo "Notebook ID: $NOTEBOOK_BDS"

# Thêm bản tóm tắt văn bản tổng hợp
notebooklm source add -n "$NOTEBOOK_BDS" \
  "$SCRIPT_DIR/2026-06-18-bdstphcm.txt" \
  --title "Tổng hợp BĐS Chung Cư TPHCM - Tháng 06/2026"

# Thêm các URL nguồn
echo "Đang thêm các URL nguồn..."

notebooklm source add -n "$NOTEBOOK_BDS" \
  "https://thoibaotaichinhvietnam.vn/tp-ho-chi-minh-dan-dau-nhu-cau-tim-kiem-bat-dong-san-toan-quoc-trong-5-thang-dau-nam-199265.html" \
  --title "[TBTCVN] TPHCM dẫn đầu nhu cầu tìm kiếm BĐS 5 tháng đầu 2026"

notebooklm source add -n "$NOTEBOOK_BDS" \
  "https://tapchikinhtetaichinh.vn/thi-truong-can-ho-chung-cu-quy-i2026-lech-cung-can-ho-hang-a-ap-dao-153950.html" \
  --title "[TCKT-TC] Thị trường căn hộ Q1/2026 - lệch cung hạng A áp đảo"

notebooklm source add -n "$NOTEBOOK_BDS" \
  "https://doanhnghiephoinhap.vn/bat-dong-san-tphcm-quy-ii2026-thi-truong-nin-tho-cho-luc-cau-gia-van-chua-ha-nhiet-132477.html" \
  --title "[DN Hội Nhập] BĐS TPHCM Q2/2026 - giá chưa hạ nhiệt"

notebooklm source add -n "$NOTEBOOK_BDS" \
  "https://nhadautu.vn/gia-can-ho-tphcm-tang-3-sau-moi-quy-d104210.html" \
  --title "[Nhà Đầu Tư] Giá căn hộ TPHCM tăng 3% sau mỗi quý"

notebooklm source add -n "$NOTEBOOK_BDS" \
  "https://nld.com.vn/gia-chung-cu-tphcm-lai-lap-dinh-moi-19626060309165785.htm" \
  --title "[NLĐ] Giá chung cư TPHCM lập đỉnh mới - tháng 6/2026"

notebooklm source add -n "$NOTEBOOK_BDS" \
  "https://vneconomy.vn/hon-60-can-ho-hang-a-tuong-lai-tai-khu-dong-tphcm-metro-va-do-thi-tich-hop-tao-gia-tri-bat-dong-san-moi.htm" \
  --title "[VN Economy] 60%+ căn hộ hạng A tương lai tại khu Đông TPHCM"

notebooklm source add -n "$NOTEBOOK_BDS" \
  "https://tienphong.vn/ly-do-gia-can-ho-chung-cu-o-tphcm-tang-vot-nam-2026-post1813376.tpo" \
  --title "[Tiền Phong] Lý do giá chung cư TPHCM tăng vọt năm 2026"

notebooklm source add -n "$NOTEBOOK_BDS" \
  "https://nld.com.vn/56-nguon-cung-can-ho-o-tphcm-vuot-110-trieu-dong-m-196260407135037718.htm" \
  --title "[NLĐ] 56% nguồn cung chung cư TPHCM vượt 110 triệu/m²"

echo ""
echo "=== Hoàn thành! Đã thêm sources cho cả 2 notebooks ==="
