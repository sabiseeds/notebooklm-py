"""
Daily source updater for NotebookLM notebooks.

Adds latest news URLs about:
1. IKI Village & An Khải Hưng → notebook fedff7a0-887a-485c-bb52-7f7174c9c429
2. HCM real estate market    → notebook c12f14d9-2ae4-41d5-bdcc-38843b4d0498

Usage:
    python add_daily_sources.py

Requires: `notebooklm login` to have been run first.
"""

import asyncio
import logging
from datetime import date

from notebooklm import NotebookLMClient
from notebooklm.types import Source

logging.basicConfig(level=logging.INFO, format="%(levelname)s: %(message)s")
log = logging.getLogger(__name__)

TODAY = date.today().isoformat()

# ── Notebook IDs ──────────────────────────────────────────────────────────────
NB_IKI = "fedff7a0-887a-485c-bb52-7f7174c9c429"
NB_HCM_RE = "c12f14d9-2ae4-41d5-bdcc-38843b4d0498"

# ── URLs: IKI Village & An Khải Hưng (searched 2026-05-19) ───────────────────
IKI_URLS = [
    # Khởi công chính thức
    "https://thitruongtaichinhtiente.vn/an-khai-hung-khoi-cong-iki-village-tai-mat-tien-vanh-dai-3-82235.html",
    "https://thuonggiaonline.vn/an-khai-hung-khoi-cong-du-an-iki-village-tai-khu-dong-tp-ho-chi-minh-post569603.html",
    "https://vietnamnet.vn/khoi-cong-du-an-iki-village-tai-cua-ngo-phia-dong-tp-hcm-2507810.html",
    "https://nhipcaudautu.vn/su-kien-doanh-nghiep/an-khai-hung-khoi-cong-iki-village-he-sinh-thai-an-tru-thinh-vuong-3364886/",
    "https://baoquocte.vn/chinh-thuc-khoi-cong-du-an-iki-village-383033.html",
    "https://doanhnghiepkinhtexanh.vn/an-khai-hung-khoi-cong-du-an-iki-village-bo-sung-nguon-cung-can-ho-song-xanh-tai-khu-dong-tphcm-a47167.html",
    "https://robbreport.com.vn/an-khai-hung-khoi-cong-iki-village-he-sinh-thai-an-tru-thinh-vuong",
    "https://vccinews.vn/news/63142/an-khai-hung-khoi-cong-iki-village-he-sinh-thai-%E2%80%9Can-tru-%E2%80%93-thinh-vuong%E2%80%9D.html",
    "https://baovanhoa.vn/kinh-te/vanh-dai-3-mo-truc-ket-noi-iki-village-dinh-hinh-an-tru-thinh-vuong-222256.html",
    "https://baogialai.com.vn/khoi-cong-iki-village-can-ho-vuon-rieng-mo-loi-song-khac-biet-post584981.html",
    "https://vnexpress.net/vanh-dai-3-tp-hcm-tao-loi-the-cho-can-ho-iki-village-5066388.html",
    "https://cafeland.vn/du-an/iki-village-du-an-can-ho-tai-tphcm-5359.html",
]

IKI_TEXT_SUMMARY = f"""# Tổng hợp thông tin IKI Village & An Khải Hưng – {TODAY}

## Dự án IKI Village
- **Chủ đầu tư**: Công ty Cổ phần Đầu tư An Khải Hưng (thành lập 2017)
- **Địa điểm**: Mặt tiền Vành đai 3, phường Long Phước, TP.HCM (khu Đông)
- **Quy mô**: 5,1 ha – 2 tòa tháp – 424 căn hộ có sân vườn riêng 100%
- **Vị trí**: Hai mặt tiếp giáp sông Tắc và rạch Trau Trảu

## Lịch trình
- **17/4/2025**: Khởi công chính thức
- **Quý III/2026**: Ra mắt thị trường (mở bán)
- **Quý I/2028**: Bàn giao căn hộ hoàn thiện (có sân vườn, bếp, WC, nội thất liền tường)

## Đặc điểm nổi bật
- 100% căn hộ có sân vườn xanh riêng tư (xu hướng "wellness living")
- Kết nối trực tiếp Vành đai 3 → Sân bay Long Thành, trung tâm TP.HCM
- Hệ sinh thái "An Trú – Thịnh Vượng": trung tâm wellness, oxygen chamber, light therapy, detox
- Được các đơn vị như NAGECCO tham gia thi công

## Phân tích thị trường
- Lấp đầy khoảng trống cung căn hộ xanh khu Đông TP.HCM
- Hưởng lợi lớn từ hạ tầng Vành đai 3 (dự kiến thông xe sớm)
- Phân khúc cao cấp, tập trung người mua ở thực

*Cập nhật: {TODAY}*
"""

# ── URLs: Thị trường BĐS TP HCM (searched 2026-05-19) ────────────────────────
HCM_RE_URLS = [
    # Tổng quan quý I/2026
    "https://thuongtruong.com.vn/news/thi-truong-nha-o-tphcm-quy-i2026-can-ho-hut-cung-nha-thap-tang-hut-dong-tien-163224.html",
    "https://thuongtruong.com.vn/news/can-ho-cao-cap-tphcm-tang-toc-dau-nam-2026-nguon-cung-doi-dao-gia-tiep-tuc-leo-thang-162499.html",
    "https://nhandan.vn/quy-i2026-nguon-cung-can-ho-tang-manh-tai-ha-noi-va-thanh-pho-ho-chi-minh-post954008.html",
    "https://nhandan.vn/dau-2026-nhu-cau-tim-kiem-bat-dong-san-thanh-pho-ho-chi-minh-chiem-50-ca-nuoc-post945905.html",
    "https://nhandan.vn/du-bao-nam-2026-bat-dong-san-ha-noi-tang-truong-thanh-pho-ho-chi-minh-hoi-phuc-post927201.html",
    # Giá & nguồn cung
    "https://tienphong.vn/ly-do-gia-can-ho-chung-cu-o-tphcm-tang-vot-nam-2026-post1813376.tpo",
    "https://cafef.vn/tphcm-gia-can-ho-van-rat-cao-khu-vuc-trung-tam-len-toi-278-trieu-dong-m-188260424064516877.chn",
    "https://nhadautu.vn/gia-can-ho-tphcm-tang-3-sau-moi-quy-d104210.html",
    "https://toancanhbatdongsan.com.vn/nguon-cung-can-ho-tphcm-dich-chuyen-ve-cac-do-thi-ve-tinh-a3995",
    "https://vietnamfinance.vn/nam-2026-thi-truong-chung-cu-se-nong-hay-lang-d139769.html",
    "https://vietnamnet.vn/tphcm-xuat-hien-can-ho-hon-100-ty-dong-nguon-cung-nha-o-moi-don-ve-vung-ven-2515640.html",
    "https://vnexpress.net/ba-nghich-ly-thach-thuc-thi-truong-dia-oc-2026-5042709.html",
]

HCM_TEXT_SUMMARY = f"""# Tổng hợp thị trường bất động sản chung cư TP.HCM – {TODAY}

## Quý I/2026 – Tổng quan

### Nguồn cung
- Nguồn cung sơ cấp quý I/2026: ~4.300 căn, **giảm 65%** so với quý trước và **giảm 23%** so với cùng kỳ 2025
- Xu hướng: căn hộ hụt cung, nhà thấp tầng hút dòng tiền
- Nguồn cung dịch chuyển ra vùng ven và đô thị vệ tinh

### Giá bán
- Trung bình sơ cấp: ~100 triệu đồng/m²
- Khu trung tâm nội thành: 120–150 triệu đồng/m² (đỉnh ghi nhận 278 triệu/m²)
- Hơn **43% nguồn cung** mới trên 120 triệu đồng/m²
- Giá tăng trung bình **3% mỗi quý**, **+11% so với cùng kỳ 2025**

### Giao dịch
- ~3.300 giao dịch thành công, giảm 68% theo quý
- Tổng giao dịch toàn thị trường quý I: ~5.000 căn (+129% yoy, -66% qoq)
- Phân khúc hạng A: chiếm ~50% nguồn cung; hạng sang: ~23%

### Đặc điểm thị trường 2026
- TP.HCM chiếm **50% tổng lượng quan tâm BĐS cả nước**
- Xuất hiện căn hộ trên 100 tỷ đồng; phân khúc bình dân gần như biến mất
- Thị trường chuyển sang giai đoạn "hấp thụ" – không nhiều nguồn cung mới
- Cao cấp tăng tốc đầu năm: nguồn cung dồi dào, giá leo thang

*Cập nhật: {TODAY}*
"""


async def add_sources_to_notebook(
    client: NotebookLMClient,
    notebook_id: str,
    urls: list[str],
    text_title: str,
    text_content: str,
    label: str,
) -> None:
    log.info("=== %s (notebook: %s) ===", label, notebook_id)

    # Add text summary first
    log.info("Adding text summary…")
    try:
        src: Source = await client.sources.add_text(
            notebook_id, title=text_title, content=text_content, wait=True
        )
        log.info("  ✓ Text summary added: %s", src.id)
    except Exception as exc:
        log.warning("  ✗ Text summary failed: %s", exc)

    # Add URLs (without waiting, then wait in batch)
    added: list[Source] = []
    failed: list[str] = []

    for url in urls:
        try:
            src = await client.sources.add_url(notebook_id, url, wait=False)
            added.append(src)
            log.info("  ✓ Queued: %s", url[:80])
        except Exception as exc:
            failed.append(url)
            log.warning("  ✗ Failed to queue %s: %s", url[:80], exc)

    # Wait for all queued sources to finish processing
    if added:
        log.info("Waiting for %d URLs to process…", len(added))
        try:
            await client.sources.wait_for_sources(
                notebook_id, [s.id for s in added], timeout=300
            )
            log.info("  ✓ All URLs processed.")
        except Exception as exc:
            log.warning("  ⚠ Wait timed out or error: %s", exc)

    if failed:
        log.warning("  %d URLs skipped due to errors:", len(failed))
        for u in failed:
            log.warning("    - %s", u)


async def main() -> None:
    async with await NotebookLMClient.from_storage() as client:
        await add_sources_to_notebook(
            client,
            NB_IKI,
            IKI_URLS,
            text_title=f"IKI Village & An Khải Hưng – Tổng hợp {TODAY}",
            text_content=IKI_TEXT_SUMMARY,
            label="IKI Village / An Khải Hưng",
        )

        await add_sources_to_notebook(
            client,
            NB_HCM_RE,
            HCM_RE_URLS,
            text_title=f"BĐS TP.HCM – Tổng hợp {TODAY}",
            text_content=HCM_TEXT_SUMMARY,
            label="Thị trường BĐS TP.HCM",
        )

    log.info("Done.")


if __name__ == "__main__":
    asyncio.run(main())
