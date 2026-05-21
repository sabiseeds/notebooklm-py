#!/usr/bin/env bash
# Script: add_sources.sh
# Thêm nguồn tin mới nhất về IKI Village, An Khải Hưng và BĐS TP.HCM vào NotebookLM
# Ngày: 2026-05-21

set -e

NOTEBOOK_IKI="fedff7a0-887a-485c-bb52-7f7174c9c429"
NOTEBOOK_BDS="c12f14d9-2ae4-41d5-bdcc-38843b4d0498"

echo "======================================================="
echo " Thêm nguồn tin vào NotebookLM - $(date '+%Y-%m-%d')"
echo "======================================================="

# Kiểm tra xác thực
echo ""
echo ">>> Kiểm tra xác thực..."
notebooklm auth check || {
    echo ""
    echo "LỖI: Chưa đăng nhập. Chạy lệnh sau để xác thực:"
    echo "  notebooklm login"
    echo ""
    echo "Hoặc nếu bạn có storage_state.json từ máy local:"
    echo "  export NOTEBOOKLM_AUTH_JSON=\$(cat ~/.notebooklm/profiles/default/storage_state.json)"
    exit 1
}

echo ""
echo "======================================================="
echo " NOTEBOOK 1: IKI Village & An Khải Hưng"
echo " ID: $NOTEBOOK_IKI"
echo "======================================================="

# --- Nhóm 1: Tin tức khởi công IKI Village (tháng 4/2026) ---
echo ""
echo ">>> Thêm bài báo khởi công IKI Village..."

notebooklm source add \
    "https://dantri.com.vn/bat-dong-san/du-an-iki-village-mat-tien-vanh-dai-3-tphcm-chinh-thuc-khoi-cong-20260417214111369.htm" \
    --notebook "$NOTEBOOK_IKI"

notebooklm source add \
    "https://vietnamnet.vn/khoi-cong-du-an-iki-village-tai-cua-ngo-phia-dong-tp-hcm-2507810.html" \
    --notebook "$NOTEBOOK_IKI"

notebooklm source add \
    "https://vnexpress.net/vanh-dai-3-tp-hcm-tao-loi-the-cho-can-ho-iki-village-5066388.html" \
    --notebook "$NOTEBOOK_IKI"

notebooklm source add \
    "https://nhipcaudautu.vn/su-kien-doanh-nghiep/an-khai-hung-khoi-cong-iki-village-he-sinh-thai-an-tru-thinh-vuong-3364886/" \
    --notebook "$NOTEBOOK_IKI"

notebooklm source add \
    "https://thitruongtaichinhtiente.vn/an-khai-hung-khoi-cong-iki-village-tai-mat-tien-vanh-dai-3-82235.html" \
    --notebook "$NOTEBOOK_IKI"

notebooklm source add \
    "https://thuonggiaonline.vn/an-khai-hung-khoi-cong-du-an-iki-village-tai-khu-dong-tp-ho-chi-minh-post569603.html" \
    --notebook "$NOTEBOOK_IKI"

notebooklm source add \
    "https://baoquocte.vn/chinh-thuc-khoi-cong-du-an-iki-village-383033.html" \
    --notebook "$NOTEBOOK_IKI"

notebooklm source add \
    "https://doanhnghiepkinhtexanh.vn/an-khai-hung-khoi-cong-du-an-iki-village-bo-sung-nguon-cung-can-ho-song-xanh-tai-khu-dong-tphcm-a47167.html" \
    --notebook "$NOTEBOOK_IKI"

notebooklm source add \
    "https://baovanhoa.vn/kinh-te/vanh-dai-3-mo-truc-ket-noi-iki-village-dinh-hinh-an-tru-thinh-vuong-222256.html" \
    --notebook "$NOTEBOOK_IKI"

notebooklm source add \
    "https://vir.com.vn/an-khai-hung-launches-iki-village-residential-project-in-ho-chi-minh-city-150942.html" \
    --notebook "$NOTEBOOK_IKI"

# Website chính thức An Khải Hưng
notebooklm source add \
    "https://ankhaihung.vn/du-an/iki-vn/" \
    --notebook "$NOTEBOOK_IKI"

notebooklm source add \
    "https://cafeland.vn/du-an/iki-village-du-an-can-ho-tai-tphcm-5359.html" \
    --notebook "$NOTEBOOK_IKI"

echo ""
echo ">>> Kiểm tra sources notebook 1..."
notebooklm source list --notebook "$NOTEBOOK_IKI"

echo ""
echo "======================================================="
echo " NOTEBOOK 2: Thị trường BĐS TP.HCM"
echo " ID: $NOTEBOOK_BDS"
echo "======================================================="

echo ""
echo ">>> Thêm bài báo thị trường BĐS..."

notebooklm source add \
    "https://doanhnghiephoinhap.vn/bat-dong-san-tphcm-quy-ii2026-thi-truong-nin-tho-cho-luc-cau-gia-van-chua-ha-nhiet-132477.html" \
    --notebook "$NOTEBOOK_BDS"

notebooklm source add \
    "https://24hmoney.vn/news/thi-truong-bat-dong-san-quy-i-2026-gia-nha-lap-dinh-nhung-thanh-khoan-cham-lai-c3a2771117.html" \
    --notebook "$NOTEBOOK_BDS"

notebooklm source add \
    "https://nhipsongnhadat.vn/mxh/bung-no-nguon-cung-can-ho-dong-bac-tp-hcm-tu-quy-ii-2026-gia-tren-60-trieu-m2.html" \
    --notebook "$NOTEBOOK_BDS"

notebooklm source add \
    "https://tienphong.vn/ly-do-gia-can-ho-chung-cu-o-tphcm-tang-vot-nam-2026-post1813376.tpo" \
    --notebook "$NOTEBOOK_BDS"

notebooklm source add \
    "https://vietnamfinance.vn/thi-truong-chung-cu-quy-ii-cung-tang-gia-co-xu-huong-di-ngang-d144779.html" \
    --notebook "$NOTEBOOK_BDS"

notebooklm source add \
    "https://nhadautu.vn/gia-can-ho-tphcm-tang-3-sau-moi-quy-d104210.html" \
    --notebook "$NOTEBOOK_BDS"

notebooklm source add \
    "https://cafef.vn/tphcm-gia-can-ho-van-rat-cao-khu-vuc-trung-tam-len-toi-278-trieu-dong-m-188260424064516877.chn" \
    --notebook "$NOTEBOOK_BDS"

notebooklm source add \
    "https://danviet.vn/bat-dong-san-tphcm-2026-het-thoi-mua-dau-cung-thang-thi-truong-buoc-vao-giai-doan-chon-loc-d1395524.html" \
    --notebook "$NOTEBOOK_BDS"

notebooklm source add \
    "https://tuoitrethudo.vn/du-bao-thi-truong-bat-dong-san-tp-ho-chi-minh-va-vung-can-298747.html" \
    --notebook "$NOTEBOOK_BDS"

notebooklm source add \
    "https://thanhtra.com.vn/nha-dat-57A4B2310/nguon-cung-nha-o-gia-trung-binh-tai-tp-ho-chi-minh-se-duoc-giai-nen-fd5a07feb.html" \
    --notebook "$NOTEBOOK_BDS"

notebooklm source add \
    "https://saovietcorp.vn/gia-chung-cu-bat-dong-san-du-kien-tang-manh-trong-nam-2026.html" \
    --notebook "$NOTEBOOK_BDS"

echo ""
echo ">>> Kiểm tra sources notebook 2..."
notebooklm source list --notebook "$NOTEBOOK_BDS"

echo ""
echo "======================================================="
echo " HOÀN THÀNH! Tất cả nguồn tin đã được thêm."
echo "======================================================="
