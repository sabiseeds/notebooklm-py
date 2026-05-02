#!/usr/bin/env bash
# Script: add_daily_sources.sh
# Thêm nguồn tin tức hàng ngày về IKI Village, An Khai Hung và BĐS TP.HCM vào NotebookLM

set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
VENV="$SCRIPT_DIR/../.venv/bin/activate"

# Activate virtual environment
if [[ -f "$VENV" ]]; then
    source "$VENV"
else
    echo "ERROR: Virtual environment not found at $VENV"
    echo "Run: uv venv .venv && uv pip install -e '.[all]'"
    exit 1
fi

# Notebook IDs
NB1="fedff7a0-887a-485c-bb52-7f7174c9c429"  # IKI Village / An Khai Hung
NB2="c12f14d9-2ae4-41d5-bdcc-38843b4d0498"  # BĐS TP.HCM

check_auth() {
    if ! notebooklm auth check --json 2>/dev/null | grep -q '"sid_cookie": true'; then
        echo "ERROR: Chưa xác thực. Hãy chạy: notebooklm login"
        echo "Hoặc đặt biến: export NOTEBOOKLM_AUTH_JSON='\$(cat ~/.notebooklm/profiles/default/storage_state.json)'"
        exit 1
    fi
    echo "Auth OK"
}

add_source_safe() {
    local nb_id="$1"
    local url="$2"
    echo "  Adding: $url"
    if notebooklm source add "$url" --notebook "$nb_id" --json 2>/dev/null; then
        echo "  OK"
    else
        echo "  WARN: Failed to add $url (may already exist or be unavailable)"
    fi
}

echo "=== Kiểm tra xác thực ==="
check_auth

# -----------------------------------------------
# NOTEBOOK 1: IKI Village / An Khai Hung
# -----------------------------------------------
echo ""
echo "=== Notebook 1: IKI Village & An Khai Hung ($(date +%Y-%m-%d)) ==="

IKI_SOURCES=(
    "https://thuonggiaonline.vn/an-khai-hung-khoi-cong-du-an-iki-village-tai-khu-dong-tp-ho-chi-minh-post569603.html"
    "https://vnexpress.net/vanh-dai-3-tp-hcm-tao-loi-the-cho-can-ho-iki-village-5066388.html"
    "https://nhipcaudautu.vn/su-kien-doanh-nghiep/an-khai-hung-khoi-cong-iki-village-he-sinh-thai-an-tru-thinh-vuong-3364886/"
    "https://cafef.vn/vanh-dai-3-mo-truc-ket-noi-iki-village-dinh-hinh-an-tru-thinh-vuong-188260424170723056.chn"
    "https://vietnamnet.vn/khoi-cong-du-an-iki-village-tai-cua-ngo-phia-dong-tp-hcm-2507810.html"
    "https://doanhnhansaigon.vn/iki-village-dem-toi-trai-nghiem-song-biet-thu-giua-tang-khong-335831.html"
    "https://ankhaihung.vn/du-an/iki-vn/"
    "https://nudoanhnhan.net/an-khai-hung-khoi-cong-iki-village-he-sinh-thai-an-tru-thinh-vuong.html"
    "https://doanhnghiepkinhtexanh.vn/an-khai-hung-khoi-cong-du-an-iki-village-bo-sung-nguon-cung-can-ho-song-xanh-tai-khu-dong-tphcm-a47167.html"
    "https://giadinhonline.vn/iki-village-noi-thien-nhien-cham-ngo-binh-yen-o-lai-d211809.html"
)

for url in "${IKI_SOURCES[@]}"; do
    add_source_safe "$NB1" "$url"
    sleep 2  # tránh rate limit
done

# -----------------------------------------------
# NOTEBOOK 2: Thị trường BĐS TP.HCM
# -----------------------------------------------
echo ""
echo "=== Notebook 2: Thị trường BĐS TP.HCM ($(date +%Y-%m-%d)) ==="

RE_SOURCES=(
    "https://tapchikinhtetaichinh.vn/thi-truong-can-ho-chung-cu-quy-i2026-lech-cung-can-ho-hang-a-ap-dao-153950.html"
    "https://nhandan.vn/quy-i2026-nguon-cung-can-ho-tang-manh-tai-ha-noi-va-thanh-pho-ho-chi-minh-post954008.html"
    "https://tapchikinhtetaichinh.vn/sap-co-30-du-an-chung-cu-mo-ban-gia-co-noi-cham-200-trieu-dongm2-153729.html"
    "https://tienphong.vn/ly-do-gia-can-ho-chung-cu-o-tphcm-tang-vot-nam-2026-post1813376.tpo"
    "https://vietstock.vn/2026/03/can-ho-vung-giap-ranh-tp-hcm-dua-tang-gia-4220-1412574.htm"
    "https://cafef.vn/chuyen-gia-du-doan-gia-chung-cu-2026-188260128145910316.chn"
    "https://nhandan.vn/nam-2026-du-bao-nguon-cung-moi-tiep-tuc-tang-o-ha-noi-va-thanh-pho-ho-chi-minh-post936081.html"
    "https://saovietcorp.vn/gia-chung-cu-bat-dong-san-du-kien-tang-manh-trong-nam-2026.html"
    "https://www.infocanho.com/cac-du-an-can-ho-chung-cu-moi-tai-tphcm-dang-mo-ban.html"
    "https://www.doanhnhanthuonghieu.vn/2026/02/dau-nam-2026-nhu-cau-tim-kiem-bat-dong-san.html"
)

for url in "${RE_SOURCES[@]}"; do
    add_source_safe "$NB2" "$url"
    sleep 2
done

echo ""
echo "=== Hoàn thành ==="
echo "Kiểm tra sources: notebooklm source list --notebook $NB1"
echo "Kiểm tra sources: notebooklm source list --notebook $NB2"
