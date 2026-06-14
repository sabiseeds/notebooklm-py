#!/usr/bin/env bash
# Script: add_sources_daily.sh
# Purpose: Add daily updated sources about IKI Village, An Khải Hưng,
#          and Ho Chi Minh City real estate market to NotebookLM notebooks.
#
# Usage:
#   export NOTEBOOKLM_AUTH_JSON='<content of storage_state.json>'
#   bash scripts/add_sources_daily.sh

set -e

NOTEBOOK_IKI="fedff7a0-887a-485c-bb52-7f7174c9c429"
NOTEBOOK_REALESTATE="c12f14d9-2ae4-41d5-bdcc-38843b4d0498"

# Activate venv if available
if [ -f ".venv/bin/activate" ]; then
  source .venv/bin/activate
fi

echo "=== Kiểm tra xác thực ==="
notebooklm auth check || {
  echo "❌ Chưa đăng nhập. Vui lòng thiết lập NOTEBOOKLM_AUTH_JSON hoặc chạy: notebooklm login"
  exit 1
}

echo ""
echo "=== NOTEBOOK 1: IKI Village & An Khải Hưng ==="
echo "Notebook ID: $NOTEBOOK_IKI"

# Danh sách URL về IKI Village và An Khải Hưng (cập nhật tháng 6/2026)
IKI_URLS=(
  "https://vietnamnet.vn/khoi-cong-du-an-iki-village-tai-cua-ngo-phia-dong-tp-hcm-2507810.html"
  "https://vnexpress.net/vanh-dai-3-tp-hcm-tao-loi-the-cho-can-ho-iki-village-5066388.html"
  "https://nhipcaudautu.vn/su-kien-doanh-nghiep/an-khai-hung-khoi-cong-iki-village-he-sinh-thai-an-tru-thinh-vuong-3364886/"
  "https://thitruongtaichinhtiente.vn/an-khai-hung-khoi-cong-iki-village-tai-mat-tien-vanh-dai-3-82235.html"
  "https://thuonggiaonline.vn/an-khai-hung-khoi-cong-du-an-iki-village-tai-khu-dong-tp-ho-chi-minh-post569603.html"
  "https://doanhnghiepkinhtexanh.vn/an-khai-hung-khoi-cong-du-an-iki-village-bo-sung-nguon-cung-can-ho-song-xanh-tai-khu-dong-tphcm-a47167.html"
  "https://vir.com.vn/an-khai-hung-launches-iki-village-residential-project-in-ho-chi-minh-city-150942.html"
  "https://robbreport.com.vn/an-khai-hung-khoi-cong-iki-village-he-sinh-thai-an-tru-thinh-vuong"
  "https://baoquocte.vn/chinh-thuc-khoi-cong-du-an-iki-village-383033.html"
  "https://cafeland.vn/du-an/iki-village-du-an-can-ho-tai-tphcm-5359.html"
  "https://skyreal.com.vn/du-an/iki-village/"
  "https://baogialai.com.vn/khoi-cong-iki-village-can-ho-vuon-rieng-mo-loi-song-khac-biet-post584981.html"
  "https://baomoi.com/tag/An-Kh%E1%BA%A3i-H%C6%B0ng.epi"
)

for url in "${IKI_URLS[@]}"; do
  echo "  → Thêm: $url"
  notebooklm source add "$url" --notebook "$NOTEBOOK_IKI" --json || echo "    ⚠️  Lỗi khi thêm: $url"
  sleep 2
done

echo ""
echo "=== NOTEBOOK 2: Thị trường BĐS TP.HCM ==="
echo "Notebook ID: $NOTEBOOK_REALESTATE"

# Danh sách URL về thị trường bất động sản TP.HCM (cập nhật tháng 6/2026)
REALESTATE_URLS=(
  "https://nhandan.vn/tai-can-bang-thi-truong-can-ho-thanh-pho-ho-chi-minh-post968042.html"
  "https://24hmoney.vn/news/thi-truong-bat-dong-san-quy-i-2026-gia-nha-lap-dinh-nhung-thanh-khoan-cham-lai-c3a2771117.html"
  "https://nhandan.vn/quy-ii2026-thi-truong-bat-dong-san-se-don-lan-song-nguon-cung-moi-post955878.html"
  "https://nhandan.vn/quy-i2026-nguon-cung-can-ho-tang-manh-tai-ha-noi-va-thanh-pho-ho-chi-minh-post954008.html"
  "https://vn.savills.com.vn/blog/article/235337/vietnam-viet/thi-truong-bds-tp-hcm-q1-2026-suc-chong-chiu-vi-mo-va-cuoc-sang-loc-thanh-khoan-gan-lien-voi-nhu-cau-thuc.aspx"
  "https://www.24h.com.vn/kinh-doanh/gia-chung-cu-tphcm-lai-lap-dinh-moi-c161a1767067.html"
  "https://tienphong.vn/ly-do-gia-can-ho-chung-cu-o-tphcm-tang-vot-nam-2026-post1813376.tpo"
  "https://nhandan.vn/nam-2026-du-bao-nguon-cung-moi-tiep-tuc-tang-o-ha-noi-va-thanh-pho-ho-chi-minh-post936081.html"
  "https://ttbc-hcm.gov.vn/da-dang-phan-khuc-thi-truong-nha-o-tai-thanh-pho-ho-chi-minh-1021138.html"
  "https://saovietcorp.vn/gia-chung-cu-bat-dong-san-du-kien-tang-manh-trong-nam-2026.html"
)

for url in "${REALESTATE_URLS[@]}"; do
  echo "  → Thêm: $url"
  notebooklm source add "$url" --notebook "$NOTEBOOK_REALESTATE" --json || echo "    ⚠️  Lỗi khi thêm: $url"
  sleep 2
done

echo ""
echo "=== Hoàn thành ==="
echo "Đã thêm sources vào 2 notebooks:"
echo "  1. IKI Village / An Khải Hưng: https://notebooklm.google.com/notebook/$NOTEBOOK_IKI"
echo "  2. BĐS TP.HCM: https://notebooklm.google.com/notebook/$NOTEBOOK_REALESTATE"
