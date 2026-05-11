#!/usr/bin/env bash
# Add daily research sources to NotebookLM notebooks
# Run: bash scripts/add_daily_sources.sh
# Requires: notebooklm login (run once, then reuse session)

set -euo pipefail

VENV_ACTIVATE="$(dirname "$0")/../.venv/bin/activate"
if [ -f "$VENV_ACTIVATE" ]; then
  # shellcheck disable=SC1090
  source "$VENV_ACTIVATE"
fi

NB1="fedff7a0-887a-485c-bb52-7f7174c9c429"   # IKI Village & An Khai Hung
NB2="c12f14d9-2ae4-41d5-bdcc-38843b4d0498"   # BĐS TP.HCM

echo "=== Kiểm tra xác thực ==="
notebooklm auth check || { echo "Chưa đăng nhập. Chạy: notebooklm login"; exit 1; }

# ─── Notebook 1: IKI Village & An Khai Hung ────────────────────────────────
echo ""
echo "=== Notebook 1: IKI Village & An Khai Hung ==="
echo "Notebook ID: $NB1"

URLS_NB1=(
  "https://vir.com.vn/an-khai-hung-launches-iki-village-residential-project-in-ho-chi-minh-city-150942.html"
  "https://www.bachy-soletanche.vn/en/strategic-partnership-signing-ceremony-for-iki-village-crafting-enduring-values/"
  "https://ankhaihung.vn/du-an/iki-vn/"
  "https://vietnamnet.vn/khoi-cong-du-an-iki-village-tai-cua-ngo-phia-dong-tp-hcm-2507810.html"
  "https://nhipcaudautu.vn/su-kien-doanh-nghiep/an-khai-hung-khoi-cong-iki-village-he-sinh-thai-an-tru-thinh-vuong-3364886/"
  "https://thuonggiaonline.vn/an-khai-hung-khoi-cong-du-an-iki-village-tai-khu-dong-tp-ho-chi-minh-post569603.html"
  "https://vccinews.vn/news/63142/an-khai-hung-khoi-cong-iki-village-he-sinh-thai-an-tru-thinh-vuong.html"
  "https://doanhnghiepkinhtexanh.vn/an-khai-hung-khoi-cong-du-an-iki-village-bo-sung-nguon-cung-can-ho-song-xanh-tai-khu-dong-tphcm-a47167.html"
  "https://vnexpress.net/vanh-dai-3-tp-hcm-tao-loi-the-cho-can-ho-iki-village-5066388.html"
  "https://cafeland.vn/du-an/iki-village-du-an-can-ho-tai-tphcm-5359.html"
  "https://tcdulichtphcm.vn/tin-trong-nuoc/khoi-cong-du-an-iki-village-tai-mat-tien-vanh-dai-3-c6a112273.html"
  "https://robbreport.com.vn/an-khai-hung-khoi-cong-iki-village-he-sinh-thai-an-tru-thinh-vuong"
)

for url in "${URLS_NB1[@]}"; do
  echo "  Thêm: $url"
  notebooklm source add "$url" --notebook "$NB1" || echo "  [WARNING] Thêm thất bại: $url"
done

# Add a text summary for context
notebooklm source add \
  "Tổng hợp thông tin IKI Village - An Khải Hưng (cập nhật $(date +%Y-%m-%d)):
- Dự án IKI Village do An Khải Hưng làm chủ đầu tư, tọa lạc tại phường Long Phước, khu Đông TP.HCM, mặt tiền Vành đai 3.
- Quy mô: 5,1 ha, 2 tòa tháp, 424 căn hộ, 100% có sân vườn riêng.
- Vị trí: 2 mặt giáp sông Tắc và rạch Trau Trảu, hướng sông >90% căn.
- Tiện ích: Công viên ven sông 1 ha, cầu dạo trên cao, vườn năng lượng (thiết kế bởi Belt Collins).
- Kết nối: Vành đai 3 (dự kiến thông xe Q2/2026), cao tốc TP.HCM - Long Thành - Dầu Giây.
- Ra mắt thị trường: Quý III/2026; Bàn giao hoàn thiện: Quý I/2028.
- Ký kết đối tác chiến lược với Bachy Soletanche Vietnam (ngày 14/1/2026) cho hạng mục móng cọc.
- Định vị: Bất động sản wellness, sống xanh, phù hợp xu hướng chăm sóc sức khỏe đô thị." \
  --notebook "$NB1" \
  --title "Tổng hợp IKI Village - An Khải Hưng $(date +%Y-%m-%d)" \
  || echo "[WARNING] Thêm tóm tắt thất bại"

echo ""
echo "✓ Hoàn thành Notebook 1"

# ─── Notebook 2: Thị trường BĐS TP.HCM ────────────────────────────────────
echo ""
echo "=== Notebook 2: Thị trường BĐS chung cư TP.HCM ==="
echo "Notebook ID: $NB2"

URLS_NB2=(
  "https://nhandan.vn/quy-i2026-nguon-cung-can-ho-tang-manh-tai-ha-noi-va-thanh-pho-ho-chi-minh-post954008.html"
  "https://tapchikinhtetaichinh.vn/thi-truong-can-ho-chung-cu-quy-i2026-lech-cung-can-ho-hang-a-ap-dao-153950.html"
  "https://nhandan.vn/nam-2026-du-bao-nguon-cung-moi-tiep-tuc-tang-o-ha-noi-va-thanh-pho-ho-chi-minh-post936081.html"
  "https://nhandan.vn/dau-2026-nhu-cau-tim-kiem-bat-dong-san-thanh-pho-ho-chi-minh-chiem-50-ca-nuoc-post945905.html"
  "https://24hmoney.vn/news/thi-truong-bat-dong-san-quy-i-2026-gia-nha-lap-dinh-nhung-thanh-khoan-cham-lai-c3a2771117.html"
  "https://tienphong.vn/ly-do-gia-can-ho-chung-cu-o-tphcm-tang-vot-nam-2026-post1813376.tpo"
  "https://baomoi.com/thi-truong-bat-dong-san-2026-chung-cu-ha-noi-tp-hcm-tiep-tuc-nong-nho-go-vuong-phap-ly-c55124770.epi"
  "https://saovietcorp.vn/gia-chung-cu-bat-dong-san-du-kien-tang-manh-trong-nam-2026.html"
  "https://laodong.vn/ldt/thi-truong/du-bao-khu-vuc-dau-tu-bat-dong-san-2026-khi-gia-chung-cu-ha-noi-cham-nguong-ky-luc-1676181.ldo"
)

for url in "${URLS_NB2[@]}"; do
  echo "  Thêm: $url"
  notebooklm source add "$url" --notebook "$NB2" || echo "  [WARNING] Thêm thất bại: $url"
done

# Add a text summary for context
notebooklm source add \
  "Tổng hợp thị trường BĐS chung cư TP.HCM (cập nhật $(date +%Y-%m-%d)):
- Quý I/2026: Chỉ 3 dự án mở bán mới, hơn 1.500 căn được đưa ra thị trường (>35% tổng nguồn cung sơ cấp).
- Giá trung bình sơ cấp: ~102 triệu đồng/m² tại trung tâm TP.HCM; nhiều dự án nội đô chạm 120-150 triệu đồng/m².
- Hơn 43% nguồn cung mới có giá trên 120 triệu đồng/m² (căn hộ hạng A áp đảo).
- Giá căn hộ tăng mạnh: Từ 1,5-2 tỷ (2024-2025) lên 3-3,5 tỷ/căn 42m² vào 2026.
- Nhu cầu tìm kiếm BĐS TP.HCM chiếm ~50% cả nước (đầu 2026).
- Thị trường chung cư có mức độ quan tâm cao nhất; tháng 3/2026 phục hồi vượt tháng 4/2025.
- Dự báo năm 2026: 27.000-32.000 căn hộ mới/năm.
- Động lực: Tháo gỡ pháp lý (Luật Đất đai, Luật Nhà ở, Luật Kinh doanh BĐS), Vành đai 3 thông xe.
- Rủi ro: Giá cao, thanh khoản chậm lại, thiếu căn hộ trung cấp và bình dân." \
  --notebook "$NB2" \
  --title "Tổng hợp BĐS chung cư TP.HCM Q1/2026 - $(date +%Y-%m-%d)" \
  || echo "[WARNING] Thêm tóm tắt thất bại"

echo ""
echo "✓ Hoàn thành Notebook 2"
echo ""
echo "=== Xong! Kiểm tra sources: ==="
echo "  notebooklm source list --notebook $NB1"
echo "  notebooklm source list --notebook $NB2"
