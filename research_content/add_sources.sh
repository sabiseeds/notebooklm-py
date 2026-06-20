#!/bin/bash
# Script thêm nguồn vào NotebookLM notebooks
# Chạy sau khi đã xác thực: notebooklm login
# Ngày tạo: 2026-06-20

set -e

NOTEBOOK_IKI="fedff7a0-887a-485c-bb52-7f7174c9c429"
NOTEBOOK_REALESTATE="c12f14d9-2ae4-41d5-bdcc-38843b4d0498"
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

echo "=== NotebookLM Source Updater - $(date '+%Y-%m-%d') ==="
echo ""

# Kiểm tra xác thực
if ! notebooklm auth check --json 2>/dev/null | grep -q '"sid_cookie": true'; then
    echo "ERROR: Chưa xác thực. Chạy: notebooklm login"
    exit 1
fi

echo "✓ Xác thực thành công"
echo ""

# ============================================================
# NOTEBOOK 1: IKI Village & An Khải Hưng
# ============================================================
echo "=== Notebook 1: IKI Village & An Khải Hưng ==="
echo "ID: $NOTEBOOK_IKI"
echo ""

# Thêm file tổng hợp text
echo "→ Thêm file tổng hợp text..."
notebooklm source add "$SCRIPT_DIR/iki_village_an_khai_hung_2026-06-20.txt" \
    --notebook "$NOTEBOOK_IKI" --json || echo "WARN: Không thêm được file text"

sleep 2

# Thêm các URL tiếng Việt & tiếng Anh
IKI_URLS=(
    "https://vir.com.vn/an-khai-hung-launches-iki-village-residential-project-in-ho-chi-minh-city-150942.html"
    "https://vnexpress.net/vanh-dai-3-tp-hcm-tao-loi-the-cho-can-ho-iki-village-5066388.html"
    "https://dantri.com.vn/bat-dong-san/du-an-iki-village-mat-tien-vanh-dai-3-tphcm-chinh-thuc-khoi-cong-20260417214111369.htm"
    "https://vietnamnet.vn/khoi-cong-du-an-iki-village-tai-cua-ngo-phia-dong-tp-hcm-2507810.html"
    "https://nhipcaudautu.vn/su-kien-doanh-nghiep/an-khai-hung-khoi-cong-iki-village-he-sinh-thai-an-tru-thinh-vuong-3364886/"
    "https://baovanhoa.vn/kinh-te/vanh-dai-3-mo-truc-ket-noi-iki-village-dinh-hinh-an-tru-thinh-vuong-222256.html"
    "https://news.laodong.vn/ldt/thi-truong/an-khai-hung-khoi-cong-iki-village-he-sinh-thai-an-tru-thinh-vuong-1687010.ldo"
    "https://ankhaihung.vn/du-an/iki-vn/"
)

echo "→ Thêm ${#IKI_URLS[@]} URLs cho IKI Village..."
for url in "${IKI_URLS[@]}"; do
    echo "  + $url"
    notebooklm source add "$url" --notebook "$NOTEBOOK_IKI" --json 2>/dev/null \
        && echo "    ✓ OK" \
        || echo "    ✗ Lỗi (có thể URL bị block)"
    sleep 1
done

echo ""
echo "=== Notebook 1: Hoàn thành ==="
echo ""

# ============================================================
# NOTEBOOK 2: Thị trường BĐS TP.HCM
# ============================================================
echo "=== Notebook 2: Bất động sản chung cư TP.HCM ==="
echo "ID: $NOTEBOOK_REALESTATE"
echo ""

# Thêm file tổng hợp text
echo "→ Thêm file tổng hợp text..."
notebooklm source add "$SCRIPT_DIR/hcmc_realestate_2026-06-20.txt" \
    --notebook "$NOTEBOOK_REALESTATE" --json || echo "WARN: Không thêm được file text"

sleep 2

REALESTATE_URLS=(
    "https://www.cushmanwakefield.com/en/vietnam/news/2026/06/hcmc-apartment-market-rebalances-as-core-prices-rise-and-demand-moves-outward"
    "https://www.cushmanwakefield.com/en/vietnam/insights/ho-chi-minh-city-marketbeat/residential-marketbeat"
    "https://iqiglobal.com/blog/vietnam-property-market-hanoi-hcmc-2026/"
    "https://realestateasia.com/residential/news/ho-chi-minh-city-new-luxury-apartment-supply-down-267-1338-units-in-q1"
    "https://www.globalpropertyguide.com/asia/vietnam/price-history"
    "https://xe.today/2026/04/19/cbre-vietnam-director-the-euphoric-era-is-over-ho-chi-minh-citys-real-estate-market-enters-a-phase-of-scrutiny-as-buyers-reject-excessive-financial-leverage/"
    "https://vnexpress.net/chung-cu-tp-hcm-tiep-tuc-tang-gia-5058472.html"
    "https://tienphong.vn/ly-do-gia-can-ho-chung-cu-o-tphcm-tang-vot-nam-2026-post1813376.tpo"
    "https://vietnamfinance.vn/thi-truong-chung-cu-quy-ii-cung-tang-gia-co-xu-huong-di-ngang-d144779.html"
)

echo "→ Thêm ${#REALESTATE_URLS[@]} URLs cho BĐS TP.HCM..."
for url in "${REALESTATE_URLS[@]}"; do
    echo "  + $url"
    notebooklm source add "$url" --notebook "$NOTEBOOK_REALESTATE" --json 2>/dev/null \
        && echo "    ✓ OK" \
        || echo "    ✗ Lỗi (có thể URL bị block)"
    sleep 1
done

echo ""
echo "=== Notebook 2: Hoàn thành ==="
echo ""
echo "=== Tất cả hoàn thành! Kiểm tra notebooks trên NotebookLM ==="
