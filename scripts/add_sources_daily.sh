#!/usr/bin/env bash
# Script thêm nguồn tin tức hàng ngày vào 2 notebook NotebookLM
# Chạy sau khi đã xác thực: notebooklm login

set -e

NOTEBOOK1="fedff7a0-887a-485c-bb52-7f7174c9c429"  # iki village & An Khai Hung
NOTEBOOK2="c12f14d9-2ae4-41d5-bdcc-38843b4d0498"  # BDS TP HCM

echo "============================================"
echo "Notebook 1: IKI Village & An Khai Hung"
echo "============================================"

notebooklm source add --notebook "$NOTEBOOK1" \
  "https://thuonggiaonline.vn/an-khai-hung-khoi-cong-du-an-iki-village-tai-khu-dong-tp-ho-chi-minh-post569603.html" && sleep 2

notebooklm source add --notebook "$NOTEBOOK1" \
  "https://vnexpress.net/vanh-dai-3-tp-hcm-tao-loi-the-cho-can-ho-iki-village-5066388.html" && sleep 2

notebooklm source add --notebook "$NOTEBOOK1" \
  "https://nhipcaudautu.vn/su-kien-doanh-nghiep/an-khai-hung-khoi-cong-iki-village-he-sinh-thai-an-tru-thinh-vuong-3364886/" && sleep 2

notebooklm source add --notebook "$NOTEBOOK1" \
  "https://doanhnghiepkinhtexanh.vn/an-khai-hung-khoi-cong-du-an-iki-village-bo-sung-nguon-cung-can-ho-song-xanh-tai-khu-dong-tphcm-a47167.html" && sleep 2

notebooklm source add --notebook "$NOTEBOOK1" \
  "https://cafef.vn/vanh-dai-3-mo-truc-ket-noi-iki-village-dinh-hinh-an-tru-thinh-vuong-188260424170723056.chn" && sleep 2

notebooklm source add --notebook "$NOTEBOOK1" \
  "https://ankhaihung.vn/du-an/iki-vn/" && sleep 2

notebooklm source add --notebook "$NOTEBOOK1" \
  "https://vietnamnet.vn/khoi-cong-du-an-iki-village-tai-cua-ngo-phia-dong-tp-hcm-2507810.html" && sleep 2

notebooklm source add --notebook "$NOTEBOOK1" \
  "https://vccinews.vn/news/63142/an-khai-hung-khoi-cong-iki-village-he-sinh-thai-%E2%80%9Can-tru-%E2%80%93-thinh-vuong%E2%80%9D.html" && sleep 2

notebooklm source add --notebook "$NOTEBOOK1" \
  "https://tcdulichtphcm.vn/tin-trong-nuoc/khoi-cong-du-an-iki-village-tai-mat-tien-vanh-dai-3-c6a112273.html" && sleep 2

notebooklm source add --notebook "$NOTEBOOK1" \
  "https://giadinhonline.vn/iki-village-noi-thien-nhien-cham-ngo-binh-yen-o-lai-d211809.html" && sleep 2

echo ""
echo "============================================"
echo "Notebook 2: Bất động sản chung cư TP HCM"
echo "============================================"

notebooklm source add --notebook "$NOTEBOOK2" \
  "https://tapchikinhtetaichinh.vn/thi-truong-can-ho-chung-cu-quy-i2026-lech-cung-can-ho-hang-a-ap-dao-153950.html" && sleep 2

notebooklm source add --notebook "$NOTEBOOK2" \
  "https://tapchikinhtetaichinh.vn/sap-co-30-du-an-chung-cu-mo-ban-gia-co-noi-cham-200-trieu-dongm2-153729.html" && sleep 2

notebooklm source add --notebook "$NOTEBOOK2" \
  "https://nhandan.vn/nam-2026-du-bao-nguon-cung-moi-tiep-tuc-tang-o-ha-noi-va-thanh-pho-ho-chi-minh-post936081.html" && sleep 2

notebooklm source add --notebook "$NOTEBOOK2" \
  "https://24hmoney.vn/news/thi-truong-bat-dong-san-quy-i-2026-gia-nha-lap-dinh-nhung-thanh-khoan-cham-lai-c3a2771117.html" && sleep 2

notebooklm source add --notebook "$NOTEBOOK2" \
  "https://tienphong.vn/ly-do-gia-can-ho-chung-cu-o-tphcm-tang-vot-nam-2026-post1813376.tpo" && sleep 2

notebooklm source add --notebook "$NOTEBOOK2" \
  "https://cafef.vn/tphcm-gia-can-ho-van-rat-cao-khu-vuc-trung-tam-len-toi-278-trieu-dong-m-188260424064516877.chn" && sleep 2

notebooklm source add --notebook "$NOTEBOOK2" \
  "https://cafebiz.vn/nam-2026-chung-cu-co-con-nong-176260122094010469.chn" && sleep 2

notebooklm source add --notebook "$NOTEBOOK2" \
  "https://cafebiz.vn/bhs-rd-nam-2026-nguon-cung-chung-cu-o-at-do-bo-gia-cham-dinh-roi-dung-imnha-dau-tu-nen-lam-gi-176260205101105001.chn" && sleep 2

notebooklm source add --notebook "$NOTEBOOK2" \
  "https://vietstock.vn/2026/03/can-ho-vung-giap-ranh-tp-hcm-dua-tang-gia-4220-1412574.htm" && sleep 2

notebooklm source add --notebook "$NOTEBOOK2" \
  "https://ttbc-hcm.gov.vn/da-dang-phan-khuc-thi-truong-nha-o-tai-thanh-pho-ho-chi-minh-1021138.html" && sleep 2

echo ""
echo "Hoàn thành! Đã thêm tất cả các nguồn tin."
