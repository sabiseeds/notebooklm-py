#!/usr/bin/env bash
# Thêm sources về IKI Village và An Khải Hưng vào Notebook 1
# Notebook ID: fedff7a0-887a-485c-bb52-7f7174c9c429

set -e

NOTEBOOK_ID="fedff7a0-887a-485c-bb52-7f7174c9c429"
NLM="notebooklm"

echo "=== Thêm sources IKI Village & An Khải Hưng vào Notebook 1 ==="

URLS=(
  "https://vir.com.vn/an-khai-hung-launches-iki-village-residential-project-in-ho-chi-minh-city-150942.html"
  "https://dantri.com.vn/bat-dong-san/du-an-iki-village-mat-tien-vanh-dai-3-tphcm-chinh-thuc-khoi-cong-20260417214111369.htm"
  "https://vnexpress.net/vanh-dai-3-tp-hcm-tao-loi-the-cho-can-ho-iki-village-5066388.html"
  "https://cafef.vn/vanh-dai-3-mo-truc-ket-noi-iki-village-dinh-hinh-an-tru-thinh-vuong-188260424170723056.chn"
  "https://vietnamnet.vn/khoi-cong-du-an-iki-village-tai-cua-ngo-phia-dong-tp-hcm-2507810.html"
  "https://nhipcaudautu.vn/su-kien-doanh-nghiep/an-khai-hung-khoi-cong-iki-village-he-sinh-thai-an-tru-thinh-vuong-3364886/"
  "https://thuonggiaonline.vn/an-khai-hung-khoi-cong-du-an-iki-village-tai-khu-dong-tp-ho-chi-minh-post569603.html"
  "https://ankhaihung.vn/du-an/iki-vn/"
  "https://tcdulichtphcm.vn/tin-trong-nuoc/khoi-cong-du-an-iki-village-tai-mat-tien-vanh-dai-3-c6a112273.html"
  "https://doanhnghiepkinhtexanh.vn/an-khai-hung-khoi-cong-du-an-iki-village-bo-sung-nguon-cung-can-ho-song-xanh-tai-khu-dong-tphcm-a47167.html"
  "https://doanhnhansaigon.vn/iki-village-dem-toi-trai-nghiem-song-biet-thu-giua-tang-khong-335831.html"
  "https://nudoanhnhan.net/an-khai-hung-khoi-cong-iki-village-he-sinh-thai-an-tru-thinh-vuong.html"
  "https://www.bachy-soletanche.vn/en/strategic-partnership-signing-ceremony-for-iki-village-crafting-enduring-values/"
  "https://news.laodong.vn/ldt/thi-truong/an-khai-hung-khoi-cong-iki-village-he-sinh-thai-an-tru-thinh-vuong-1687010.ldo"
)

SUCCESS=0
FAILED=0

for URL in "${URLS[@]}"; do
  echo ""
  echo "Thêm: $URL"
  if $NLM source add "$URL" -n "$NOTEBOOK_ID"; then
    echo "  ✓ OK"
    SUCCESS=$((SUCCESS + 1))
  else
    echo "  ✗ THẤT BẠI"
    FAILED=$((FAILED + 1))
  fi
  sleep 2
done

echo ""
echo "=== Hoàn thành: $SUCCESS thành công, $FAILED thất bại ==="
