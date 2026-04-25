#!/usr/bin/env bash
# Thêm sources về thị trường BĐS TP.HCM vào Notebook 2
# Notebook ID: c12f14d9-2ae4-41d5-bdcc-38843b4d0498

set -e

NOTEBOOK_ID="c12f14d9-2ae4-41d5-bdcc-38843b4d0498"
NLM="notebooklm"

echo "=== Thêm sources thị trường BĐS TP.HCM vào Notebook 2 ==="

URLS=(
  "https://tapchikinhtetaichinh.vn/thi-truong-can-ho-chung-cu-quy-i2026-lech-cung-can-ho-hang-a-ap-dao-153950.html"
  "https://cafef.vn/tphcm-gia-can-ho-van-rat-cao-khu-vuc-trung-tam-len-toi-278-trieu-dong-m-188260424064516877.chn"
  "https://tuoitre.vn/nam-2026-nguon-cung-chung-cu-tang-manh-sao-gia-ban-chua-giam-20260324140740796.htm"
  "https://nld.com.vn/56-nguon-cung-can-ho-o-tphcm-vuot-110-trieu-dong-m-196260407135037718.htm"
  "https://nhandan.vn/dau-2026-nhu-cau-tim-kiem-bat-dong-san-thanh-pho-ho-chi-minh-chiem-50-ca-nuoc-post945905.html"
  "https://www.nguoiduatin.vn/bat-dong-san-tphcm-hut-hoi-dau-2026-nguon-cung-bung-no-nguoi-mua-quay-lung-vi-lai-suat-cao-204260419105825394.htm"
  "https://stockbiz.vn/tin-tuc/thi-truong-bat-dong-san-tp-ho-chi-minh-buoc-vao-giai-doan-sang-loc/39599179"
  "https://nhadautu.vn/gia-can-ho-tphcm-tang-3-sau-moi-quy-d104210.html"
  "https://plo.vn/tien-su-dung-dat-moi-de-nang-gia-can-ho-so-cap-bat-tang-post904935.html"
  "https://www.doanhnhanthuonghieu.vn/2026/04/bat-dong-san-quy-1-2026-chung-cu-dan-dat.html"
  "https://www.doanhnhanthuonghieu.vn/2026/02/dau-nam-2026-nhu-cau-tim-kiem-bat-dong-san.html"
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
