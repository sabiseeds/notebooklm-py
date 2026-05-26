#!/usr/bin/env bash
# Thêm sources về IKI Village, An Khải Hưng và BĐS TP.HCM vào 2 NotebookLM notebooks
# Cập nhật: 26/05/2026
#
# Yêu cầu: Đã đăng nhập bằng `notebooklm login`
# Sử dụng: bash scripts/add_sources_cli.sh

set -euo pipefail

NOTEBOOK_IKI="fedff7a0-887a-485c-bb52-7f7174c9c429"
NOTEBOOK_BDS="c12f14d9-2ae4-41d5-bdcc-38843b4d0498"
DELAY=3  # giây chờ giữa các request để tránh rate limiting

echo "============================================================"
echo "  NotebookLM Source Updater - $(date '+%d/%m/%Y')"
echo "============================================================"

# Kiểm tra đã đăng nhập chưa
if ! notebooklm list &>/dev/null; then
    echo "✗ Chưa đăng nhập. Chạy: notebooklm login"
    exit 1
fi
echo "✓ Đã xác thực thành công"

add_url() {
    local nb="$1"
    local url="$2"
    echo -n "  + $(echo "$url" | cut -c1-70)... "
    if notebooklm source add "$url" -n "$nb" 2>/dev/null; then
        echo "✓"
    else
        echo "✗ (lỗi)"
    fi
    sleep "$DELAY"
}

add_text() {
    local nb="$1"
    local title="$2"
    local content_file="$3"
    echo -n "  + Text: $title... "
    if notebooklm source add "$(cat "$content_file")" -n "$nb" --title "$title" --type text 2>/dev/null; then
        echo "✓"
    else
        echo "✗ (lỗi)"
    fi
    sleep "$DELAY"
}

# ─────────────────────────────────────────────────────────────────────────────
echo ""
echo "NOTEBOOK 1: IKI Village & An Khải Hưng"
echo "ID: $NOTEBOOK_IKI"
echo "─────────────────────────────────────────────────────────────────────────"

echo "[URLs IKI Village]"
add_url "$NOTEBOOK_IKI" "https://vietnamnet.vn/khoi-cong-du-an-iki-village-tai-cua-ngo-phia-dong-tp-hcm-2507810.html"
add_url "$NOTEBOOK_IKI" "https://nhipcaudautu.vn/su-kien-doanh-nghiep/an-khai-hung-khoi-cong-iki-village-he-sinh-thai-an-tru-thinh-vuong-3364886/"
add_url "$NOTEBOOK_IKI" "https://vnexpress.net/vanh-dai-3-tp-hcm-tao-loi-the-cho-can-ho-iki-village-5066388.html"
add_url "$NOTEBOOK_IKI" "https://thitruongtaichinhtiente.vn/an-khai-hung-khoi-cong-iki-village-tai-mat-tien-vanh-dai-3-82235.html"
add_url "$NOTEBOOK_IKI" "https://thuonggiaonline.vn/an-khai-hung-khoi-cong-du-an-iki-village-tai-khu-dong-tp-ho-chi-minh-post569603.html"
add_url "$NOTEBOOK_IKI" "https://vir.com.vn/an-khai-hung-launches-iki-village-residential-project-in-ho-chi-minh-city-150942.html"
add_url "$NOTEBOOK_IKI" "https://cafeland.vn/du-an/iki-village-du-an-can-ho-tai-tphcm-5359.html"
add_url "$NOTEBOOK_IKI" "https://doanhnghiepkinhtexanh.vn/an-khai-hung-khoi-cong-du-an-iki-village-bo-sung-nguon-cung-can-ho-song-xanh-tai-khu-dong-tphcm-a47167.html"
add_url "$NOTEBOOK_IKI" "https://baovanhoa.vn/kinh-te/vanh-dai-3-mo-truc-ket-noi-iki-village-dinh-hinh-an-tru-thinh-vuong-222256.html"
add_url "$NOTEBOOK_IKI" "https://giadinhonline.vn/iki-village-noi-thien-nhien-cham-ngo-binh-yen-o-lai-d211809.html"

# ─────────────────────────────────────────────────────────────────────────────
echo ""
echo "NOTEBOOK 2: Thị trường BĐS Chung Cư TP.HCM"
echo "ID: $NOTEBOOK_BDS"
echo "─────────────────────────────────────────────────────────────────────────"

echo "[URLs BĐS TP.HCM]"
add_url "$NOTEBOOK_BDS" "https://24hmoney.vn/news/thi-truong-bat-dong-san-quy-i-2026-gia-nha-lap-dinh-nhung-thanh-khoan-cham-lai-c3a2771117.html"
add_url "$NOTEBOOK_BDS" "https://nhipsongnhadat.vn/mxh/bung-no-nguon-cung-can-ho-dong-bac-tp-hcm-tu-quy-ii-2026-gia-tren-60-trieu-m2.html"
add_url "$NOTEBOOK_BDS" "https://nhandan.vn/dau-2026-nhu-cau-tim-kiem-bat-dong-san-thanh-pho-ho-chi-minh-chiem-50-ca-nuoc-post945905.html"
add_url "$NOTEBOOK_BDS" "https://thoibaotaichinhvietnam.vn/thi-truong-bat-dong-san-2026-mo-cua-chu-ky-moi-nhung-sang-loc-manh-193248.html"
add_url "$NOTEBOOK_BDS" "https://laodong.vn/bat-dong-san/chung-cu-tphcm-vao-chu-ky-tang-gia-moi-du-kien-tang-1015nam-1641321.ldo"
add_url "$NOTEBOOK_BDS" "https://tienphong.vn/ly-do-gia-can-ho-chung-cu-o-tphcm-tang-vot-nam-2026-post1813376.tpo"
add_url "$NOTEBOOK_BDS" "https://diendandothi.kinhtedothi.vn/du-bao-bat-ngo-ve-gia-chung-cu-ha-noi-va-tp-ho-chi-minh-trong-nam-2026-9387.html"
add_url "$NOTEBOOK_BDS" "https://vnexpress.net/chung-cu-tp-hcm-tiep-tuc-tang-gia-5058472.html"
add_url "$NOTEBOOK_BDS" "https://saovietcorp.vn/gia-chung-cu-bat-dong-san-du-kien-tang-manh-trong-nam-2026.html"

echo ""
echo "============================================================"
echo "  ✓ Hoàn thành! Kiểm tra notebooks tại NotebookLM."
echo "============================================================"
