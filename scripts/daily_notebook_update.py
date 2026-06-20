#!/usr/bin/env python3
"""Daily notebook update script.

Tìm kiếm thông tin mới nhất về IKI Village, An Khải Hưng và thị trường
bất động sản TP HCM, rồi thêm vào các NotebookLM notebook tương ứng.

Notebooks:
  1. IKI Village & An Khải Hưng:
     https://notebooklm.google.com/notebook/fedff7a0-887a-485c-bb52-7f7174c9c429
  2. Thị trường BĐS TP HCM:
     https://notebooklm.google.com/notebook/c12f14d9-2ae4-41d5-bdcc-38843b4d0498

Authentication:
  Cần set biến môi trường NOTEBOOKLM_AUTH_JSON hoặc chạy 'notebooklm login' trước.

Usage:
  python scripts/daily_notebook_update.py

  # Hoặc chỉ một notebook:
  python scripts/daily_notebook_update.py --notebook iki
  python scripts/daily_notebook_update.py --notebook hcm
"""

import argparse
import asyncio
import logging
import sys
from datetime import date

from notebooklm import NotebookLMClient

logging.basicConfig(level=logging.INFO, format="%(levelname)s: %(message)s")
logger = logging.getLogger(__name__)

# ─── Notebook IDs ────────────────────────────────────────────────────────────

NOTEBOOK_IKI = "fedff7a0-887a-485c-bb52-7f7174c9c429"
NOTEBOOK_HCM = "c12f14d9-2ae4-41d5-bdcc-38843b4d0498"

# ─── Nguồn IKI Village & An Khải Hưng ───────────────────────────────────────

IKI_URLS = [
    # Tin khởi công & tổng quan dự án
    "https://vietnamnet.vn/khoi-cong-du-an-iki-village-tai-cua-ngo-phia-dong-tp-hcm-2507810.html",
    "https://thuonggiaonline.vn/an-khai-hung-khoi-cong-du-an-iki-village-tai-khu-dong-tp-ho-chi-minh-post569603.html",
    "https://thitruongtaichinhtiente.vn/an-khai-hung-khoi-cong-iki-village-tai-mat-tien-vanh-dai-3-82235.html",
    "https://vccinews.vn/news/63142/an-khai-hung-khoi-cong-iki-village-he-sinh-thai-an-tru-thinh-vuong.html",
    "https://nhipcaudautu.vn/su-kien-doanh-nghiep/an-khai-hung-khoi-cong-iki-village-he-sinh-thai-an-tru-thinh-vuong-3364886/",
    "https://doanhnghiepkinhtexanh.vn/an-khai-hung-khoi-cong-du-an-iki-village-bo-sung-nguon-cung-can-ho-song-xanh-tai-khu-dong-tphcm-a47167.html",
    # Vành đai 3 và lợi thế vị trí
    "https://vnexpress.net/vanh-dai-3-tp-hcm-tao-loi-the-cho-can-ho-iki-village-5066388.html",
    "https://baovanhoa.vn/kinh-te/vanh-dai-3-mo-truc-ket-noi-iki-village-dinh-hinh-an-tru-thinh-vuong-222256.html",
    # Pháp lý & giá bán
    "https://cafeland.vn/du-an/iki-village-du-an-can-ho-tai-tphcm-5359.html",
    "https://skyreal.com.vn/du-an/iki-village/",
    # Tổng quan phân tích
    "https://ikivillage.net/",
    "https://saigonsouthresidences.com.vn/iki-village-tong-quan-du-an-can-ho-dang-chu-y/",
    # Thị trường khu Đông
    "https://tuoitre.vn/thi-truong-can-ho-dong-bac-tphcm-phap-ly-va-tien-do-la-loi-the-100260618164054601.htm",
]

IKI_SUMMARY = f"""=== CẬP NHẬT HẰNG NGÀY: IKI Village & An Khải Hưng ===
Ngày cập nhật: {date.today().isoformat()}

## Tóm tắt dự án IKI Village

**Chủ đầu tư:** Công ty Cổ phần Đầu tư An Khải Hưng
- Địa chỉ: L17-11, Tầng 17, Vincom Center, 72 Lê Thánh Tôn, Phường Sài Gòn, TP.HCM
- Người đại diện pháp luật: Huỳnh Trọng Nghĩa
- Hoạt động từ: 2017

**Vị trí:** Đường Lò Lu nối dài (Long Phương), Phường Long Phước, TP. Hồ Chí Minh
- Mặt tiền Vành đai 3 (8 làn cao tốc, tổng chiều dài >100km)
- 2 mặt giáp sông Tắc và rạch Trâu Trâu
- Cửa ngõ phía Đông TP.HCM

**Quy mô:**
- Diện tích đất: 5,1 ha
- 2 tòa tháp, 424 căn hộ (bộ sưu tập giới hạn)
- 100% căn hộ có sân vườn xanh riêng tư
- >90% căn hộ có view sông

**Định vị thị trường:** Wellness Real Estate – tích hợp yếu tố chăm sóc sức khỏe vào không gian sống
- Hệ sinh thái "An Trú – Thịnh Vượng"
- Công viên mặt sông ~1 ha

**Tiến độ & mở bán:**
- Khởi công: 17/4/2026
- Dự kiến mở bán: Quý III/2026
- Bàn giao hoàn thiện (vườn, bếp, WC, nội thất tích hợp): Quý I/2028

**Giá bán:** Đang cập nhật theo từng giai đoạn mở bán (chưa công bố chính thức)

**Pháp lý:** Sổ đỏ cam kết sau khi bàn giao, đang hoàn thiện thủ tục

**Lợi thế hạ tầng:**
- Vành đai 3 thông xe tháng 6/2026 – kết nối Đồng Nai → TP.HCM → Tây Ninh (Long An cũ)
- Gần sân bay Long Thành và các khu kinh tế trọng điểm phía Nam
"""

# ─── Nguồn thị trường BĐS TP HCM ─────────────────────────────────────────────

HCM_URLS = [
    # Phân tích thị trường tổng quan 2026
    "https://thoibaotaichinhvietnam.vn/thi-truong-bat-dong-san-2026-mo-cua-chu-ky-moi-nhung-sang-loc-manh-193248.html",
    "https://thoibaotaichinhvietnam.vn/thi-truong-bat-dong-san-tp-ho-chi-minh-buoc-vao-giai-doan-sang-loc-196056.html",
    "https://nhandan.vn/tai-can-bang-thi-truong-can-ho-thanh-pho-ho-chi-minh-post968042.html",
    # Quý I & II/2026
    "https://baodauthau.vn/bat-dong-san-tphcm-quy-i2026-thanh-khoan-suy-yeu-thi-truong-tu-sang-loc-post196963.html",
    "https://vietnamfinance.vn/thi-truong-chung-cu-quy-ii-cung-tang-gia-co-xu-huong-di-ngang-d144779.html",
    # Nhu cầu & tìm kiếm
    "https://thoibaotaichinhvietnam.vn/tp-ho-chi-minh-dan-dau-nhu-cau-tim-kiem-bat-dong-san-toan-quoc-trong-5-thang-dau-nam-199265.html",
    "https://vneconomy.vn/thi-truong-bat-dong-san-xuat-hien-nhung-xu-huong-khac-nhau-ve-gia-va-nhu-cau.htm",
    # Giá & nguồn cung
    "https://tuoitre.vn/nam-2026-nguon-cung-chung-cu-tang-manh-sao-gia-ban-chua-giam-20260324140740796.htm",
    "https://nhadautu.vn/gia-can-ho-tphcm-tang-3-sau-moi-quy-d104210.html",
    "https://tienphong.vn/ly-do-gia-can-ho-chung-cu-o-tphcm-tang-vot-nam-2026-post1813376.tpo",
    "https://plo.vn/tien-su-dung-dat-moi-de-nang-gia-can-ho-so-cap-bat-tang-post904935.html",
    # Thanh khoản & lãi suất
    "https://plo.vn/bat-dong-san-nha-o-tphcm-dau-nam-lai-suat-siet-chat-thanh-khoan-post903263.html",
    # Dự báo
    "https://nhandan.vn/nam-2026-du-bao-nguon-cung-moi-tiep-tuc-tang-o-ha-noi-va-thanh-pho-ho-chi-minh-post936081.html",
    # Chuyên gia
    "https://cafef.vn/chuyen-gia-du-doan-gia-chung-cu-2026-188260128145910316.chn",
    # Cập nhật tháng 6/2026
    "https://cafeland.vn/chu-de-nong/bat-dong-san-tphcm-67/",
    "https://senvangdata.com.vn/tag/gia-chung-cu-tp-hcm-2026",
]

HCM_SUMMARY = f"""=== CẬP NHẬT HẰNG NGÀY: Thị Trường BĐS Chung Cư TP HCM ===
Ngày cập nhật: {date.today().isoformat()}

## Tình hình thị trường (tháng 6/2026)

### Giá bán
- **Giá trung bình chung cư TP.HCM Q2/2026:** ~69 triệu đồng/m² (đi ngang so với quý trước)
- **Giá sơ cấp:** Gần 7.300 USD/m² trong Q1/2026 – mức cao nhất mọi thời đại
- **Xu hướng:** Tăng 3% sau mỗi quý, +7,1% so với tháng trước, +16,5% so với cùng kỳ
- Sản phẩm >110 triệu/m² chiếm ~56% nguồn cung mới
- Sản phẩm <50 triệu/m² chỉ còn ~12%

### Nguồn cung
- Q1/2026: ~1.900 căn hộ mới (giảm theo quý, tăng theo năm)
- Phân khúc cao cấp chiếm ~⅔ tổng nguồn cung mới
- Khu Đông TP.HCM chiếm ~50% thị phần nguồn cung
- Giai đoạn 2026–2028 dự báo ~58.000 căn mới toàn TP

### Thanh khoản
- Thanh khoản Q1/2026 giảm 40% so với cùng kỳ
- Lãi suất tăng đang siết thanh khoản, người mua thận trọng hơn
- Căn hộ vừa túi tiền có tỷ lệ hấp thụ cao hơn ~10 điểm phần trăm so với trung bình

### Nhu cầu
- TP.HCM chiếm ~50% tỷ trọng quan tâm BĐS toàn quốc, tăng 8,5 điểm phần trăm
- Nhu cầu ở thực vẫn là trụ đỡ chính của thị trường

### Xu hướng chính
- Thị trường bước vào giai đoạn "sàng lọc" – phân hóa rõ rệt giữa các phân khúc
- Sản phẩm có pháp lý minh bạch, vận hành tốt, phục vụ nhu cầu ở thực duy trì sức hút
- Phân khúc đầu cơ / phụ thuộc đòn bẩy tài chính đang bị sàng lọc
- Khu trung tâm: 120–140 triệu/m² (cao cấp & hạng sang)
- Mặt bằng bán lẻ: ổn định, tỷ lệ lấp đầy cao

### Giá mua căn hộ phổ biến
- Tổng giá dao động: 2,75 tỷ – 11,3 tỷ/căn, trung bình ~3,75 tỷ/căn
- 1PN (~44-52m²): từ 3,x tỷ
- 2PN (~68-72m²): từ 4,x – 6,x tỷ
- 3PN (~89-91m²): từ 6,x – 8,x tỷ
"""


# ─── Logic chính ──────────────────────────────────────────────────────────────


async def add_sources_to_notebook(
    client: NotebookLMClient,
    notebook_id: str,
    notebook_name: str,
    urls: list[str],
    summary: str,
) -> dict:
    """Thêm URLs và text summary vào một notebook."""
    results = {"added_urls": [], "failed_urls": [], "summary_added": False}

    logger.info("📓 %s (%s)", notebook_name, notebook_id)

    # 1. Thêm text summary trước
    today = date.today().isoformat()
    title = f"[{today}] Tóm tắt cập nhật tự động"
    try:
        src = await client.sources.add_text(notebook_id, title, summary)
        logger.info("  ✅ Đã thêm tóm tắt: %s (id=%s)", title, src.id)
        results["summary_added"] = True
    except Exception as e:
        logger.warning("  ⚠️  Không thêm được tóm tắt: %s", e)

    # 2. Thêm từng URL
    for url in urls:
        try:
            src = await client.sources.add_url(notebook_id, url)
            logger.info("  ✅ URL thêm thành công: %s", url[:80])
            results["added_urls"].append(url)
            await asyncio.sleep(1.5)  # Tránh rate limiting
        except Exception as e:
            logger.warning("  ❌ Lỗi URL %s: %s", url[:60], e)
            results["failed_urls"].append({"url": url, "error": str(e)})

    return results


async def run(notebook: str = "all"):
    """Chạy cập nhật cho notebook được chỉ định."""
    logger.info("🚀 Bắt đầu cập nhật NotebookLM – %s", date.today().isoformat())

    async with await NotebookLMClient.from_storage() as client:
        all_results = {}

        if notebook in ("all", "iki"):
            logger.info("\n=== Notebook 1: IKI Village & An Khải Hưng ===")
            all_results["iki"] = await add_sources_to_notebook(
                client,
                NOTEBOOK_IKI,
                "IKI Village & An Khải Hưng",
                IKI_URLS,
                IKI_SUMMARY,
            )

        if notebook in ("all", "hcm"):
            logger.info("\n=== Notebook 2: Thị trường BĐS TP HCM ===")
            all_results["hcm"] = await add_sources_to_notebook(
                client,
                NOTEBOOK_HCM,
                "Thị trường BĐS TP HCM",
                HCM_URLS,
                HCM_SUMMARY,
            )

        # Tổng kết
        logger.info("\n─── Kết quả ──────────────────────────────")
        for nb_key, res in all_results.items():
            nb_name = "IKI Village" if nb_key == "iki" else "BĐS TP HCM"
            logger.info(
                "📓 %s: %d URL thành công, %d thất bại, tóm tắt=%s",
                nb_name,
                len(res["added_urls"]),
                len(res["failed_urls"]),
                "✅" if res["summary_added"] else "❌",
            )
            if res["failed_urls"]:
                for f in res["failed_urls"]:
                    logger.warning("   ❌ %s: %s", f["url"][:60], f["error"])

        return all_results


def main():
    parser = argparse.ArgumentParser(description="Cập nhật NotebookLM notebooks hằng ngày")
    parser.add_argument(
        "--notebook",
        choices=["all", "iki", "hcm"],
        default="all",
        help="Chọn notebook cần cập nhật (mặc định: all)",
    )
    args = parser.parse_args()

    try:
        asyncio.run(run(args.notebook))
    except ValueError as e:
        if "notebooklm login" in str(e) or "NOTEBOOKLM_AUTH_JSON" in str(e):
            logger.error(
                "\n❌ Chưa xác thực!\n\n"
                "Cách xác thực:\n"
                "  1. Chạy lệnh: notebooklm login\n"
                "     (mở trình duyệt, đăng nhập Google, lưu cookies)\n\n"
                "  2. Hoặc set biến môi trường:\n"
                "     export NOTEBOOKLM_AUTH_JSON='{\"cookies\":[...]}'\n"
                "     (dùng cho CI/CD và scheduled runs)\n\n"
                "  3. Hoặc dùng file:\n"
                "     ~/.notebooklm/storage_state.json\n"
            )
            sys.exit(1)
        raise


if __name__ == "__main__":
    main()
