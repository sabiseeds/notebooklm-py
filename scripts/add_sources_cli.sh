#!/bin/bash
# =============================================================================
# Script thêm tin tức mới nhất vào 2 notebooks NotebookLM
# Cập nhật: 2026-06-09
#
# CÁCH CHẠY:
#   chmod +x scripts/add_sources_cli.sh
#   ./scripts/add_sources_cli.sh
#
# YÊU CẦU AUTH (chạy 1 lần):
#   notebooklm login
# =============================================================================

set -e

NB_IKI="fedff7a0-887a-485c-bb52-7f7174c9c429"
NB_BDS="c12f14d9-2ae4-41d5-bdcc-38843b4d0498"
TODAY=$(date +%Y-%m-%d)

echo "🚀 NotebookLM Daily Source Updater"
echo "📅 Ngày: $TODAY"
echo ""

# Kiểm tra auth
if ! notebooklm auth check --json 2>/dev/null | grep -q '"sid_cookie": true'; then
    echo "❌ Chưa đăng nhập. Chạy: notebooklm login"
    exit 1
fi
echo "✅ Đã xác thực"

# ═══════════════════════════════════════════════════════════════════════════
echo ""
echo "════════════════════════════════════════════"
echo "📓 Notebook 1: IKI Village & An Khai Hung"
echo "   ID: $NB_IKI"
echo "════════════════════════════════════════════"

# Thêm URL sources về IKI Village
IKI_URLS=(
    "https://vnexpress.net/vanh-dai-3-tp-hcm-tao-loi-the-cho-can-ho-iki-village-5066388.html"
    "https://dantri.com.vn/bat-dong-san/du-an-iki-village-mat-tien-vanh-dai-3-tphcm-chinh-thuc-khoi-cong-20260417214111369.htm"
    "https://vietnamnet.vn/khoi-cong-du-an-iki-village-tai-cua-ngo-phia-dong-tp-hcm-2507810.html"
    "https://nhipcaudautu.vn/su-kien-doanh-nghiep/an-khai-hung-khoi-cong-iki-village-he-sinh-thai-an-tru-thinh-vuong-3364886/"
    "https://thuonggiaonline.vn/an-khai-hung-khoi-cong-du-an-iki-village-tai-khu-dong-tp-ho-chi-minh-post569603.html"
    "https://thitruongtaichinhtiente.vn/an-khai-hung-khoi-cong-iki-village-tai-mat-tien-vanh-dai-3-82235.html"
    "https://vir.com.vn/an-khai-hung-launches-iki-village-residential-project-in-ho-chi-minh-city-150942.html"
    "https://baovanhoa.vn/kinh-te/vanh-dai-3-mo-truc-ket-noi-iki-village-dinh-hinh-an-tru-thinh-vuong-222256.html"
    "https://doanhnghiepkinhtexanh.vn/an-khai-hung-khoi-cong-du-an-iki-village-bo-sung-nguon-cung-can-ho-song-xanh-tai-khu-dong-tphcm-a47167.html"
    "https://tcdulichtphcm.vn/tin-trong-nuoc/khoi-cong-du-an-iki-village-tai-mat-tien-vanh-dai-3-c6a112273.html"
)

echo ""
echo "🔗 Thêm URL sources về IKI Village..."
for url in "${IKI_URLS[@]}"; do
    echo -n "   → $(echo $url | cut -c1-70)..."
    if notebooklm --notebook "$NB_IKI" source add "$url" 2>/dev/null; then
        echo " ✅"
    else
        echo " ❌ (tiếp tục)"
    fi
    sleep 1
done

# Thêm research trực tiếp từ NotebookLM
echo ""
echo "🔍 Thêm web research về IKI Village & An Khải Hưng..."
notebooklm --notebook "$NB_IKI" source add-research \
    "IKI Village An Khải Hưng khởi công vành đai 3 TP.HCM 2026" \
    --mode fast 2>/dev/null && echo "   ✅ Research thêm thành công" || echo "   ⚠️ Research thất bại (tiếp tục)"

# ═══════════════════════════════════════════════════════════════════════════
echo ""
echo "════════════════════════════════════════════"
echo "📓 Notebook 2: Thị trường BDS Chung Cư TP.HCM"
echo "   ID: $NB_BDS"
echo "════════════════════════════════════════════"

BDS_URLS=(
    "https://24hmoney.vn/news/thi-truong-bat-dong-san-quy-i-2026-gia-nha-lap-dinh-nhung-thanh-khoan-cham-lai-c3a2771117.html"
    "https://vn.savills.com.vn/blog/article/235337/vietnam-viet/thi-truong-bds-tp-hcm-q1-2026-suc-chong-chiu-vi-mo-va-cuoc-sang-loc-thanh-khoan-gan-lien-voi-nhu-cau-thuc.aspx"
    "https://baomoi.com/buc-tranh-bat-dong-san-tp-ho-chi-minh-bai-1-cuoc-dai-tai-cau-truc-dia-oc-phia-nam-c55343185.epi"
    "https://baomoi.com/buc-tranh-bat-dong-san-tp-ho-chi-minh-bai-2-dong-von-ngoai-do-ve-dia-oc-phia-nam-c55343435.epi"
    "https://baomoi.com/buc-tranh-bat-dong-san-tp-ho-chi-minh-bai-3-nha-o-xa-hoi-va-khu-cong-nghiep-don-dong-von-moi-c55343434.epi"
    "https://baotintuc.vn/bat-dong-san/buc-tranh-bat-dong-san-tp-ho-chi-minh-bai-cuoi-ha-tang-dan-duong-cho-chu-ky-moi-20260605135811921.htm"
    "https://baodauthau.vn/bat-dong-san-tphcm-quy-i2026-thanh-khoan-suy-yeu-thi-truong-tu-sang-loc-post196963.html"
    "https://tienphong.vn/ly-do-gia-can-ho-chung-cu-o-tphcm-tang-vot-nam-2026-post1813376.tpo"
    "https://nhipsongnhadat.vn/mxh/bung-no-nguon-cung-can-ho-dong-bac-tp-hcm-tu-quy-ii-2026-gia-tren-60-trieu-m2.html"
    "https://vietnambiz.vn/ba-nghich-ly-thach-thuc-thi-truong-dia-oc-2026-20262236484684.htm"
    "https://cafeland.vn/tin-tuc/he-lo-trien-vong-thi-truong-nha-o-tphcm-nam-2026-khi-cac-dai-du-an-nhap-cuoc-147565.html"
    "https://cafeland.vn/tin-tuc/gia-can-ho-tphcm-lap-mat-bang-moi-nguoi-mua-nha-roi-vao-the-mac-ket-149568.html"
    "https://baovanhoa.vn/kinh-te/thi-truong-bat-dong-san-2026-chung-cu-ha-noi-tphcm-tiep-tuc-nong-nho-go-vuong-phap-ly-226494.html"
    "https://cafef.vn/cbre-xuat-hien-du-an-chung-cu-tphcm-mo-ban-giai-doan-sau-tang-gia-len-toi-50-188260114074705313.chn"
    "https://vietnambiz.vn/nguon-cung-can-ho-duoc-du-bao-tang-manh-tro-lai-tien-sat-moc-100000-san-pham-202642015231381.htm"
)

echo ""
echo "🔗 Thêm URL sources về BDS TP.HCM..."
for url in "${BDS_URLS[@]}"; do
    echo -n "   → $(echo $url | cut -c1-70)..."
    if notebooklm --notebook "$NB_BDS" source add "$url" 2>/dev/null; then
        echo " ✅"
    else
        echo " ❌ (tiếp tục)"
    fi
    sleep 1
done

# Thêm research trực tiếp từ NotebookLM
echo ""
echo "🔍 Thêm web research về thị trường BDS TP.HCM..."
notebooklm --notebook "$NB_BDS" source add-research \
    "thị trường bất động sản chung cư TP Hồ Chí Minh quý 2 2026" \
    --mode fast 2>/dev/null && echo "   ✅ Research thêm thành công" || echo "   ⚠️ Research thất bại (tiếp tục)"

echo ""
echo "✅ Hoàn tất! Kiểm tra sources:"
echo "   notebooklm --notebook $NB_IKI source list"
echo "   notebooklm --notebook $NB_BDS source list"
