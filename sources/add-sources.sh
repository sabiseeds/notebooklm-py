#!/usr/bin/env bash
# Add latest IKI Village / An Khai Hung & HCMC real estate sources to NotebookLM
# Run: bash sources/add-sources.sh
# Requires: notebooklm login (already done), venv activated

set -e

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
NB1="fedff7a0-887a-485c-bb52-7f7174c9c429"  # IKI Village / An Khai Hung
NB2="c12f14d9-2ae4-41d5-bdcc-38843b4d0498"  # HCMC real estate market

echo "=== Notebook 1: IKI Village / An Khải Hưng ==="

# Text summary (compiled from search results 29/04/2026)
notebooklm source add -n "$NB1" \
  "$SCRIPT_DIR/iki-village-an-khai-hung-2026.txt" \
  --title "IKI Village & An Khải Hưng - Tổng hợp cập nhật 29/04/2026"

# URL sources
notebooklm source add -n "$NB1" \
  "https://vnexpress.net/vanh-dai-3-tp-hcm-tao-loi-the-cho-can-ho-iki-village-5066388.html" \
  --title "VnExpress: Vành đai 3 tạo lợi thế cho IKI Village"

notebooklm source add -n "$NB1" \
  "https://vietnamnet.vn/khoi-cong-du-an-iki-village-tai-cua-ngo-phia-dong-tp-hcm-2507810.html" \
  --title "VietnamNet: Khởi công IKI Village tại cửa ngõ phía Đông TP.HCM"

notebooklm source add -n "$NB1" \
  "https://cafef.vn/vanh-dai-3-mo-truc-ket-noi-iki-village-dinh-hinh-an-tru-thinh-vuong-188260424170723056.chn" \
  --title "CafeF: Vành đai 3 mở trục kết nối, IKI Village định hình An Trú–Thịnh Vượng"

notebooklm source add -n "$NB1" \
  "https://nhipcaudautu.vn/su-kien-doanh-nghiep/an-khai-hung-khoi-cong-iki-village-he-sinh-thai-an-tru-thinh-vuong-3364886/" \
  --title "Nhịp Cầu Đầu Tư: An Khải Hưng khởi công IKI Village"

notebooklm source add -n "$NB1" \
  "https://vir.com.vn/an-khai-hung-launches-iki-village-residential-project-in-ho-chi-minh-city-150942.html" \
  --title "Vietnam Investment Review: An Khai Hung launches IKI Village (EN)"

notebooklm source add -n "$NB1" \
  "https://thuonggiaonline.vn/an-khai-hung-khoi-cong-du-an-iki-village-tai-khu-dong-tp-ho-chi-minh-post569603.html" \
  --title "Thương Gia Online: An Khải Hưng khởi công IKI Village khu Đông"

notebooklm source add -n "$NB1" \
  "https://www.bachy-soletanche.vn/en/strategic-partnership-signing-ceremony-for-iki-village-crafting-enduring-values/" \
  --title "Bachy Soletanche VN: Strategic Partnership for IKI Village"

notebooklm source add -n "$NB1" \
  "https://baoquocte.vn/chinh-thuc-khoi-cong-du-an-iki-village-383033.html" \
  --title "Báo Quốc Tế: Chính thức khởi công dự án IKI Village"

notebooklm source add -n "$NB1" \
  "https://doanhnhansaigon.vn/iki-village-dem-toi-trai-nghiem-song-biet-thu-giua-tang-khong-335831.html" \
  --title "Doanh Nhân Sài Gòn: IKI Village - biệt thự giữa tầng không"

notebooklm source add -n "$NB1" \
  "https://giadinhonline.vn/iki-village-noi-thien-nhien-cham-ngo-binh-yen-o-lai-d211809.html" \
  --title "Gia Đình Online: IKI Village - nơi thiên nhiên chạm ngõ"

echo ""
echo "=== Notebook 2: Bất động sản TP.HCM ==="

# Text summary (compiled from search results 29/04/2026)
notebooklm source add -n "$NB2" \
  "$SCRIPT_DIR/bds-hcm-quy1-2026.txt" \
  --title "Thị trường BĐS chung cư TP.HCM Q1/2026 - Tổng hợp 29/04/2026"

# URL sources
notebooklm source add -n "$NB2" \
  "https://thuongtruong.com.vn/news/thi-truong-bat-dong-san-quy-i2026-gia-can-ho-lap-dinh-thanh-khoan-suy-giam-162690.html" \
  --title "Thương Trường: Giá căn hộ lập đỉnh, thanh khoản suy giảm Q1/2026"

notebooklm source add -n "$NB2" \
  "https://baodauthau.vn/bat-dong-san-tphcm-quy-i2026-thanh-khoan-suy-yeu-thi-truong-tu-sang-loc-post196963.html" \
  --title "Báo Đấu Thầu: BĐS TP.HCM Q1/2026 - thanh khoản suy yếu, thị trường tự sàng lọc"

notebooklm source add -n "$NB2" \
  "https://baodauthau.vn/giai-ma-nut-that-gia-nha-tphcm-2026-khi-thi-truong-dung-hinh-vi-gia-ao-va-lai-that-post195853.html" \
  --title "Báo Đấu Thầu: Giải mã nút thắt giá nhà TP.HCM 2026"

notebooklm source add -n "$NB2" \
  "https://cafef.vn/ap-luc-lai-suat-keo-thi-truong-bat-dong-san-tphcm-giam-nhiet-trong-quy-1-2026-188260410202324302.chn" \
  --title "CafeF: Áp lực lãi suất kéo thị trường BĐS TP.HCM giảm nhiệt Q1/2026"

notebooklm source add -n "$NB2" \
  "https://nhadautu.vn/nam-2026-thi-truong-chuyen-dich-theo-gia-tri-thuc-d104103.html" \
  --title "Nhà Đầu Tư: Thị trường BĐS 2026 chuyển dịch theo giá trị thực"

notebooklm source add -n "$NB2" \
  "https://nhadautu.vn/gia-can-ho-tphcm-tang-3-sau-moi-quy-d104210.html" \
  --title "Nhà Đầu Tư: Giá căn hộ TP.HCM tăng 3% sau mỗi quý"

notebooklm source add -n "$NB2" \
  "https://24hmoney.vn/news/thi-truong-bat-dong-san-quy-i-2026-gia-nha-lap-dinh-nhung-thanh-khoan-cham-lai-c3a2771117.html" \
  --title "24HMoney: Giá nhà lập đỉnh nhưng thanh khoản chậm lại Q1/2026"

notebooklm source add -n "$NB2" \
  "https://plo.vn/bat-dong-san-nha-o-tphcm-dau-nam-lai-suat-siet-chat-thanh-khoan-post903263.html" \
  --title "PLO: BĐS nhà ở TP.HCM đầu năm - lãi suất siết chặt thanh khoản"

notebooklm source add -n "$NB2" \
  "https://nhipsongnhadat.vn/mxh/gia-chung-cu-tp-hcm-quy-i-2026-du-an-cao-cap-van-neo-rat-cao.html" \
  --title "Nhịp Sống Nhà Đất: Giá chung cư TP.HCM Q1/2026 - dự án cao cấp neo rất cao"

notebooklm source add -n "$NB2" \
  "https://vietnamnet.vn/biet-thu-tphcm-nham-toi-gioi-sieu-giau-2505617.html" \
  --title "VietnamNet: Biệt thự TP.HCM nhắm tới giới siêu giàu"

notebooklm source add -n "$NB2" \
  "https://sukien.batdongsan.com.vn/khac/toan-canh-thi-truong-bat-dong-san-quy-1-2026-ev10255" \
  --title "BatDongSan.com.vn: Toàn cảnh thị trường BĐS Q1/2026"

echo ""
echo "=== Hoàn thành! ==="
echo "Notebook 1 (IKI Village): https://notebooklm.google.com/notebook/fedff7a0-887a-485c-bb52-7f7174c9c429"
echo "Notebook 2 (BĐS TP.HCM): https://notebooklm.google.com/notebook/c12f14d9-2ae4-41d5-bdcc-38843b4d0498"
