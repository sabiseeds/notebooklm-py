#!/bin/bash
# Script: add_daily_sources.sh
# Thêm các nguồn tin mới nhất vào 2 notebooks NotebookLM
# Chạy sau khi đã xác thực: notebooklm login
# Hoặc đặt biến môi trường: export NOTEBOOKLM_AUTH_JSON="$(cat ~/.notebooklm/storage_state.json)"

set -e

NOTEBOOK_IKI="fedff7a0-887a-485c-bb52-7f7174c9c429"
NOTEBOOK_BDS="c12f14d9-2ae4-41d5-bdcc-38843b4d0498"
DATE=$(date +%Y-%m-%d)

echo "===== CẬP NHẬT NGUỒN TIN NGÀY $DATE ====="
echo ""

# ---- NOTEBOOK 1: IKI Village & An Khải Hưng ----
echo ">>> Thêm nguồn vào Notebook 1: IKI Village & An Khải Hưng"
echo "    ID: $NOTEBOOK_IKI"
echo ""

IKI_URLS=(
  "https://dantri.com.vn/bat-dong-san/du-an-iki-village-mat-tien-vanh-dai-3-tphcm-chinh-thuc-khoi-cong-20260417214111369.htm"
  "https://vnexpress.net/vanh-dai-3-tp-hcm-tao-loi-the-cho-can-ho-iki-village-5066388.html"
  "https://vietnamnet.vn/khoi-cong-du-an-iki-village-tai-cua-ngo-phia-dong-tp-hcm-2507810.html"
  "https://nhipcaudautu.vn/su-kien-doanh-nghiep/an-khai-hung-khoi-cong-iki-village-he-sinh-thai-an-tru-thinh-vuong-3364886/"
  "https://thitruongtaichinhtiente.vn/an-khai-hung-khoi-cong-iki-village-tai-mat-tien-vanh-dai-3-82235.html"
  "https://thuonggiaonline.vn/an-khai-hung-khoi-cong-du-an-iki-village-tai-khu-dong-tp-ho-chi-minh-post569603.html"
  "https://baovanhoa.vn/kinh-te/vanh-dai-3-mo-truc-ket-noi-iki-village-dinh-hinh-an-tru-thinh-vuong-222256.html"
  "https://doanhnghiepkinhtexanh.vn/an-khai-hung-khoi-cong-du-an-iki-village-bo-sung-nguon-cung-can-ho-song-xanh-tai-khu-dong-tphcm-a47167.html"
  "https://vir.com.vn/an-khai-hung-launches-iki-village-residential-project-in-ho-chi-minh-city-150942.html"
  "https://cafeland.vn/du-an/iki-village-du-an-can-ho-tai-tphcm-5359.html"
  "https://ankhaihung.vn/du-an/iki-vn/"
  "https://tcdulichtphcm.vn/tin-trong-nuoc/khoi-cong-du-an-iki-village-tai-mat-tien-vanh-dai-3-c6a112273.html"
)

for url in "${IKI_URLS[@]}"; do
  echo "  Thêm: $url"
  notebooklm source add "$url" --notebook "$NOTEBOOK_IKI" && sleep 2 || echo "  [!] Bỏ qua (có thể đã tồn tại)"
done

echo ""
echo "  Danh sách nguồn hiện tại:"
notebooklm source list --notebook "$NOTEBOOK_IKI"

echo ""

# ---- NOTEBOOK 2: Thị trường BĐS TP HCM ----
echo ">>> Thêm nguồn vào Notebook 2: Thị trường BĐS TP HCM"
echo "    ID: $NOTEBOOK_BDS"
echo ""

BDS_URLS=(
  "https://doanhnghiephoinhap.vn/bat-dong-san-tphcm-quy-ii2026-thi-truong-nin-tho-cho-luc-cau-gia-van-chua-ha-nhiet-132477.html"
  "https://nhipsongnhadat.vn/mxh/bung-no-nguon-cung-can-ho-dong-bac-tp-hcm-tu-quy-ii-2026-gia-tren-60-trieu-m2.html"
  "https://tienphong.vn/ly-do-gia-can-ho-chung-cu-o-tphcm-tang-vot-nam-2026-post1813376.tpo"
  "https://nhandan.vn/quy-i2026-nguon-cung-can-ho-tang-manh-tai-ha-noi-va-thanh-pho-ho-chi-minh-post954008.html"
  "https://nhandan.vn/dau-2026-nhu-cau-tim-kiem-bat-dong-san-thanh-pho-ho-chi-minh-chiem-50-ca-nuoc-post945905.html"
  "https://cafef.vn/thi-truong-bat-dong-san-quy-i-2026-phuc-hoi-nguon-cung-buoc-vao-chu-ky-sang-loc-188260421080524436.chn"
  "https://batdongsan.baoxaydung.vn/bat-dong-san-quy-ii-2026-nhieu-trang-thai-phan-hoa-sau-dong-tien-ken-du-an-192260504170334646.htm"
  "https://vov.vn/kinh-te/thi-truong-bat-dong-san-kich-ban-nao-cho-quy-tiep-theo-cua-nam-2026-post1281924.vov"
  "https://baovanhoa.vn/kinh-te/thi-truong-bat-dong-san-2026-chung-cu-ha-noi-tphcm-tiep-tuc-nong-nho-go-vuong-phap-ly-226494.html"
  "https://laodong.vn/bat-dong-san/du-bao-bat-ngo-ve-thi-truong-chung-cu-ha-noi-va-tphcm-nam-2026-1637234.ldo"
  "https://nhadautu.vn/gia-can-ho-tphcm-tang-3-sau-moi-quy-d104210.html"
  "https://nhandan.vn/nam-2026-du-bao-nguon-cung-moi-tiep-tuc-tang-o-ha-noi-va-thanh-pho-ho-chi-minh-post936081.html"
)

for url in "${BDS_URLS[@]}"; do
  echo "  Thêm: $url"
  notebooklm source add "$url" --notebook "$NOTEBOOK_BDS" && sleep 2 || echo "  [!] Bỏ qua (có thể đã tồn tại)"
done

echo ""
echo "  Danh sách nguồn hiện tại:"
notebooklm source list --notebook "$NOTEBOOK_BDS"

echo ""
echo "===== HOÀN THÀNH ====="
