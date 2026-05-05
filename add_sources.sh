#!/usr/bin/env bash
# Script thêm các nguồn tin mới nhất vào 2 notebook NotebookLM
# Chạy script này sau khi đã đăng nhập: notebooklm login

set -e

NOTEBOOKLM=".venv/bin/notebooklm"
NOTEBOOK1="fedff7a0-887a-485c-bb52-7f7174c9c429"  # IKI Village & An Khải Hưng
NOTEBOOK2="c12f14d9-2ae4-41d5-bdcc-38843b4d0498"  # BĐS TP HCM

echo "=== Kiểm tra auth ==="
$NOTEBOOKLM auth check || { echo "Lỗi: chưa đăng nhập. Chạy: $NOTEBOOKLM login"; exit 1; }

echo ""
echo "=== NOTEBOOK 1: IKI Village & An Khải Hưng ==="
echo "--- Thêm các nguồn tin ---"

SOURCES_NB1=(
  "https://ankhaihung.vn/du-an/iki-vn/"
  "https://vnexpress.net/vanh-dai-3-tp-hcm-tao-loi-the-cho-can-ho-iki-village-5066388.html"
  "https://vietnamnet.vn/khoi-cong-du-an-iki-village-tai-cua-ngo-phia-dong-tp-hcm-2507810.html"
  "https://cafef.vn/vanh-dai-3-mo-truc-ket-noi-iki-village-dinh-hinh-an-tru-thinh-vuong-188260424170723056.chn"
  "https://nhipcaudautu.vn/su-kien-doanh-nghiep/an-khai-hung-khoi-cong-iki-village-he-sinh-thai-an-tru-thinh-vuong-3364886/"
  "https://thuonggiaonline.vn/an-khai-hung-khoi-cong-du-an-iki-village-tai-khu-dong-tp-ho-chi-minh-post569603.html"
  "https://doanhnghiepkinhtexanh.vn/an-khai-hung-khoi-cong-du-an-iki-village-bo-sung-nguon-cung-can-ho-song-xanh-tai-khu-dong-tphcm-a47167.html"
  "https://cafeland.vn/du-an/iki-village-du-an-can-ho-tai-tphcm-5359.html"
  "https://doanhnhansaigon.vn/iki-village-dem-toi-trai-nghiem-song-biet-thu-giua-tang-khong-335831.html"
  "https://giadinhonline.vn/iki-village-noi-thien-nhien-cham-ngo-binh-yen-o-lai-d211809.html"
)

for url in "${SOURCES_NB1[@]}"; do
  echo "Thêm: $url"
  $NOTEBOOKLM source add "$url" --notebook "$NOTEBOOK1" --json 2>&1 || echo "⚠ Không thể thêm: $url"
  sleep 2
done

echo ""
echo "=== NOTEBOOK 2: Bất động sản TP Hồ Chí Minh ==="
echo "--- Thêm các nguồn tin ---"

SOURCES_NB2=(
  "https://tapchikinhtetaichinh.vn/thi-truong-can-ho-chung-cu-quy-i2026-lech-cung-can-ho-hang-a-ap-dao-153950.html"
  "https://nhandan.vn/quy-i2026-nguon-cung-can-ho-tang-manh-tai-ha-noi-va-thanh-pho-ho-chi-minh-post954008.html"
  "https://nhandan.vn/nam-2026-du-bao-nguon-cung-moi-tiep-tuc-tang-o-ha-noi-va-thanh-pho-ho-chi-minh-post936081.html"
  "https://tienphong.vn/ly-do-gia-can-ho-chung-cu-o-tphcm-tang-vot-nam-2026-post1813376.tpo"
  "https://cafef.vn/tphcm-gia-can-ho-van-rat-cao-khu-vuc-trung-tam-len-toi-278-trieu-dong-m-188260424064516877.chn"
  "https://doanhnghiephoinhap.vn/thi-truong-bat-dong-san-q12026-nguon-cung-tang-gap-25-lan-134039.html"
  "https://tuoitre.vn/nam-2026-nguon-cung-chung-cu-tang-manh-sao-gia-ban-chua-giam-20260324140740796.htm"
  "https://vietstock.vn/2026/04/bo-xay-dung-nguon-cung-nha-o-tang-manh-giup-ha-nhiet-gia-bat-dong-san-4220-1426522.htm"
  "https://nhadautu.vn/gia-can-ho-tphcm-tang-3-sau-moi-quy-d104210.html"
  "https://vietstock.vn/2026/04/gia-chung-cu-ha-noi-tphcm-lap-dinh-moi-nguoi-tre-chat-vat-mua-nha-4220-1434230.htm"
  "https://plo.vn/tien-su-dung-dat-moi-de-nang-gia-can-ho-so-cap-bat-tang-post904935.html"
)

for url in "${SOURCES_NB2[@]}"; do
  echo "Thêm: $url"
  $NOTEBOOKLM source add "$url" --notebook "$NOTEBOOK2" --json 2>&1 || echo "⚠ Không thể thêm: $url"
  sleep 2
done

echo ""
echo "=== Kiểm tra kết quả ==="
echo "--- Nguồn Notebook 1 (IKI Village) ---"
$NOTEBOOKLM source list --notebook "$NOTEBOOK1" 2>&1

echo ""
echo "--- Nguồn Notebook 2 (BĐS TP HCM) ---"
$NOTEBOOKLM source list --notebook "$NOTEBOOK2" 2>&1

echo ""
echo "✓ Hoàn thành!"
