#!/usr/bin/env bash
# Script: add_daily_news_sources.sh
# Mục đích: Thêm tin tức mới nhất về IKI Village, An Khai Hung và BDS HCMC vào NotebookLM
# Yêu cầu: Đã chạy 'notebooklm login' thành công

set -e

NOTEBOOK1="fedff7a0-887a-485c-bb52-7f7174c9c429"  # IKI Village & An Khai Hung
NOTEBOOK2="c12f14d9-2ae4-41d5-bdcc-38843b4d0498"  # BDS TP HCM

echo "=== Kiểm tra xác thực ==="
notebooklm auth check || { echo "Lỗi: Chưa đăng nhập. Chạy 'notebooklm login' trước."; exit 1; }

echo ""
echo "=== NOTEBOOK 1: IKI Village & An Khai Hung ==="
echo "Thêm các nguồn tin tức mới nhất (cập nhật tháng 5/2026)..."

# Nguồn chính thức
notebooklm source add \
  --notebook "$NOTEBOOK1" \
  "https://ankhaihung.vn/du-an/iki-vn/" \
  2>/dev/null && echo "✓ ankhaihung.vn/du-an/iki-vn" || echo "⚠ Bỏ qua (đã tồn tại hoặc lỗi)"

# Tin tức khởi công dự án (tháng 4/2026)
notebooklm source add \
  --notebook "$NOTEBOOK1" \
  "https://vnexpress.net/vanh-dai-3-tp-hcm-tao-loi-the-cho-can-ho-iki-village-5066388.html" \
  2>/dev/null && echo "✓ vnexpress.net: Vành đai 3 và IKI Village" || echo "⚠ Bỏ qua"

notebooklm source add \
  --notebook "$NOTEBOOK1" \
  "https://cafef.vn/vanh-dai-3-mo-truc-ket-noi-iki-village-dinh-hinh-an-tru-thinh-vuong-188260424170723056.chn" \
  2>/dev/null && echo "✓ cafef.vn: Vành đai 3 kết nối IKI Village" || echo "⚠ Bỏ qua"

notebooklm source add \
  --notebook "$NOTEBOOK1" \
  "https://thuonggiaonline.vn/an-khai-hung-khoi-cong-du-an-iki-village-tai-khu-dong-tp-ho-chi-minh-post569603.html" \
  2>/dev/null && echo "✓ thuonggiaonline.vn: An Khải Hưng khởi công IKI Village" || echo "⚠ Bỏ qua"

notebooklm source add \
  --notebook "$NOTEBOOK1" \
  "https://nhipcaudautu.vn/su-kien-doanh-nghiep/an-khai-hung-khoi-cong-iki-village-he-sinh-thai-an-tru-thinh-vuong-3364886/" \
  2>/dev/null && echo "✓ nhipcaudautu.vn: An Khải Hưng khởi công IKI Village" || echo "⚠ Bỏ qua"

notebooklm source add \
  --notebook "$NOTEBOOK1" \
  "https://doanhnghiepkinhtexanh.vn/an-khai-hung-khoi-cong-du-an-iki-village-bo-sung-nguon-cung-can-ho-song-xanh-tai-khu-dong-tphcm-a47167.html" \
  2>/dev/null && echo "✓ doanhnghiepkinhtexanh.vn: An Khải Hưng - IKI Village" || echo "⚠ Bỏ qua"

notebooklm source add \
  --notebook "$NOTEBOOK1" \
  "https://tcdulichtphcm.vn/tin-trong-nuoc/khoi-cong-du-an-iki-village-tai-mat-tien-vanh-dai-3-c6a112273.html" \
  2>/dev/null && echo "✓ tcdulichtphcm.vn: Khởi công IKI Village" || echo "⚠ Bỏ qua"

notebooklm source add \
  --notebook "$NOTEBOOK1" \
  "https://vccinews.vn/news/63142/an-khai-hung-khoi-cong-iki-village-he-sinh-thai-%E2%80%9Can-tru-%E2%80%93-thinh-vuong%E2%80%9D.html" \
  2>/dev/null && echo "✓ vccinews.vn: An Khải Hưng khởi công IKI Village" || echo "⚠ Bỏ qua"

notebooklm source add \
  --notebook "$NOTEBOOK1" \
  "https://doanhnhansaigon.vn/iki-village-dem-toi-trai-nghiem-song-biet-thu-giua-tang-khong-335831.html" \
  2>/dev/null && echo "✓ doanhnhansaigon.vn: IKI Village trải nghiệm sống" || echo "⚠ Bỏ qua"

notebooklm source add \
  --notebook "$NOTEBOOK1" \
  "https://vir.com.vn/an-khai-hung-launches-iki-village-residential-project-in-ho-chi-minh-city-150942.html" \
  2>/dev/null && echo "✓ vir.com.vn: An Khai Hung launches IKI Village (EN)" || echo "⚠ Bỏ qua"

notebooklm source add \
  --notebook "$NOTEBOOK1" \
  "https://cafeland.vn/du-an/iki-village-du-an-can-ho-tai-tphcm-5359.html" \
  2>/dev/null && echo "✓ cafeland.vn: IKI Village dự án căn hộ" || echo "⚠ Bỏ qua"

notebooklm source add \
  --notebook "$NOTEBOOK1" \
  "https://www.bachy-soletanche.vn/en/strategic-partnership-signing-ceremony-for-iki-village-crafting-enduring-values/" \
  2>/dev/null && echo "✓ bachy-soletanche.vn: IKI Village partnership" || echo "⚠ Bỏ qua"

echo ""
echo "=== NOTEBOOK 2: Thị trường BDS TP Hồ Chí Minh ==="
echo "Thêm các nguồn phân tích thị trường mới nhất..."

notebooklm source add \
  --notebook "$NOTEBOOK2" \
  "https://tapchikinhtetaichinh.vn/thi-truong-can-ho-chung-cu-quy-i2026-lech-cung-can-ho-hang-a-ap-dao-153950.html" \
  2>/dev/null && echo "✓ Thị trường căn hộ Q1/2026: Lệch cung, hạng A áp đảo" || echo "⚠ Bỏ qua"

notebooklm source add \
  --notebook "$NOTEBOOK2" \
  "https://tapchikinhtetaichinh.vn/sap-co-30-du-an-chung-cu-mo-ban-gia-co-noi-cham-200-trieu-dongm2-153729.html" \
  2>/dev/null && echo "✓ 30 dự án chung cư sắp mở bán, giá 200 triệu/m2" || echo "⚠ Bỏ qua"

notebooklm source add \
  --notebook "$NOTEBOOK2" \
  "https://vneconomy.vn/tphcm-gia-can-ho-tai-trung-tam-dat-102-trieum2-nhieu-tin-hieu-phuc-hoi-tich-cuc.htm" \
  2>/dev/null && echo "✓ vneconomy.vn: Giá căn hộ trung tâm 102 triệu/m2" || echo "⚠ Bỏ qua"

notebooklm source add \
  --notebook "$NOTEBOOK2" \
  "https://nhipsongnhadat.vn/mxh/bung-no-nguon-cung-can-ho-dong-bac-tp-hcm-tu-quy-ii-2026-gia-tren-60-trieu-m2.html" \
  2>/dev/null && echo "✓ Bùng nổ nguồn cung Đông Bắc HCMC Q2/2026" || echo "⚠ Bỏ qua"

notebooklm source add \
  --notebook "$NOTEBOOK2" \
  "https://24hmoney.vn/news/thi-truong-bat-dong-san-quy-i-2026-gia-nha-lap-dinh-nhung-thanh-khoan-cham-lai-c3a2771117.html" \
  2>/dev/null && echo "✓ 24hmoney.vn: BDS Q1/2026 - Giá lập đỉnh, thanh khoản chậm" || echo "⚠ Bỏ qua"

notebooklm source add \
  --notebook "$NOTEBOOK2" \
  "https://tienphong.vn/ly-do-gia-can-ho-chung-cu-o-tphcm-tang-vot-nam-2026-post1813376.tpo" \
  2>/dev/null && echo "✓ tienphong.vn: Lý do giá chung cư HCMC tăng vọt 2026" || echo "⚠ Bỏ qua"

notebooklm source add \
  --notebook "$NOTEBOOK2" \
  "https://vietbao.vn/thi-truong-can-ho-tai-tp-ho-chi-minh-tiep-tuc-nong-len-589048.html" \
  2>/dev/null && echo "✓ vietbao.vn: Thị trường căn hộ HCMC tiếp tục nóng" || echo "⚠ Bỏ qua"

notebooklm source add \
  --notebook "$NOTEBOOK2" \
  "https://vietstock.vn/2026/03/can-ho-vung-giap-ranh-tp-hcm-dua-tang-gia-4220-1412574.htm" \
  2>/dev/null && echo "✓ vietstock.vn: Căn hộ vùng giáp ranh HCMC đua tăng giá" || echo "⚠ Bỏ qua"

notebooklm source add \
  --notebook "$NOTEBOOK2" \
  "https://cafef.vn/chuyen-gia-du-doan-gia-chung-cu-2026-188260128145910316.chn" \
  2>/dev/null && echo "✓ cafef.vn: Chuyên gia dự đoán giá chung cư 2026" || echo "⚠ Bỏ qua"

echo ""
echo "=== HOÀN THÀNH ==="
echo "Đã thêm sources vào cả 2 notebook."
echo ""
echo "Xem danh sách sources:"
echo "  notebooklm source list --notebook $NOTEBOOK1"
echo "  notebooklm source list --notebook $NOTEBOOK2"
