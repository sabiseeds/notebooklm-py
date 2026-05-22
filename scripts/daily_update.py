#!/usr/bin/env python3
"""
Daily update script: add latest news about IKI Village, An Khai Hung,
and HCMC condo market as sources to the relevant NotebookLM notebooks.

Usage:
    # After running `notebooklm login` or setting NOTEBOOKLM_AUTH_JSON:
    python scripts/daily_update.py

    # Or for a specific notebook only:
    python scripts/daily_update.py --notebook iki
    python scripts/daily_update.py --notebook hcmc
"""

import argparse
import asyncio
import logging
import sys
from datetime import date

from notebooklm.auth import AuthTokens
from notebooklm.client import NotebookLMClient

logging.basicConfig(level=logging.INFO, format="%(levelname)s: %(message)s")
logger = logging.getLogger(__name__)

# ─── Notebook IDs ─────────────────────────────────────────────────────────────
NOTEBOOK_IKI = "fedff7a0-887a-485c-bb52-7f7174c9c429"   # IKI Village & An Khai Hung
NOTEBOOK_HCMC = "c12f14d9-2ae4-41d5-bdcc-38843b4d0498"  # HCMC real-estate market

# ─── Sources: IKI Village & An Khải Hưng (updated 2026-05-22) ─────────────────
IKI_URLS = [
    # VNExpress – vành đai 3 tạo lợi thế cho IKI Village
    "https://vnexpress.net/vanh-dai-3-tp-hcm-tao-loi-the-cho-can-ho-iki-village-5066388.html",
    # Dân Trí – khởi công IKI Village mặt tiền vành đai 3
    "https://dantri.com.vn/bat-dong-san/du-an-iki-village-mat-tien-vanh-dai-3-tphcm-chinh-thuc-khoi-cong-20260417214111369.htm",
    # Vietnam Net – cửa ngõ phía Đông TP.HCM
    "https://vietnamnet.vn/khoi-cong-du-an-iki-village-tai-cua-ngo-phia-dong-tp-hcm-2507810.html",
    # Vietnam Investment Review (EN) – project launch
    "https://vir.com.vn/an-khai-hung-launches-iki-village-residential-project-in-ho-chi-minh-city-150942.html",
    # CafeF – vành đai 3 mở trục kết nối
    "https://cafef.vn/vanh-dai-3-mo-truc-ket-noi-iki-village-dinh-hinh-an-tru-thinh-vuong-188260424170723056.chn",
    # Nhịp Cầu Đầu Tư – hệ sinh thái An Trú – Thịnh Vượng
    "https://nhipcaudautu.vn/su-kien-doanh-nghiep/an-khai-hung-khoi-cong-iki-village-he-sinh-thai-an-tru-thinh-vuong-3364886/",
    # Thị Trường Tài Chính Tiền Tệ – mặt tiền vành đai 3
    "https://thitruongtaichinhtiente.vn/an-khai-hung-khoi-cong-iki-village-tai-mat-tien-vanh-dai-3-82235.html",
    # Thương Gia Online – khu Đông TP.HCM
    "https://thuonggiaonline.vn/an-khai-hung-khoi-cong-du-an-iki-village-tai-khu-dong-tp-ho-chi-minh-post569603.html",
    # Robb Report VN – khởi công
    "https://robbreport.com.vn/an-khai-hung-khoi-cong-iki-village-he-sinh-thai-an-tru-thinh-vuong",
    # Bachy Soletanche – strategic partnership
    "https://www.bachy-soletanche.vn/en/strategic-partnership-signing-ceremony-for-iki-village-crafting-enduring-values/",
    # Lao Động – An trú – Thịnh vượng ecosystem
    "https://news.laodong.vn/ldt/thi-truong/an-khai-hung-khoi-cong-iki-village-he-sinh-thai-an-tru-thinh-vuong-1687010.ldo",
    # Doanh Nghiệp KTXM – nguồn cung căn hộ sống xanh
    "https://doanhnghiepkinhtexanh.vn/an-khai-hung-khoi-cong-du-an-iki-village-bo-sung-nguon-cung-can-ho-song-xanh-tai-khu-dong-tphcm-a47167.html",
]

# ─── Sources: HCMC Condo Market (updated 2026-05-22) ──────────────────────────
HCMC_URLS = [
    # Tiền Phong – lý do giá căn hộ tăng vọt 2026
    "https://tienphong.vn/ly-do-gia-can-ho-chung-cu-o-tphcm-tang-vot-nam-2026-post1813376.tpo",
    # Doanh Nghiệp Hội Nhập – Q2/2026 thị trường "nín thở"
    "https://doanhnghiephoinhap.vn/bat-dong-san-tphcm-quy-ii2026-thi-truong-nin-tho-cho-luc-cau-gia-van-chua-ha-nhiet-132477.html",
    # Nhịp Sống Nhà Đất – bùng nổ nguồn cung Đông Bắc Q2/2026
    "https://nhipsongnhadat.vn/mxh/bung-no-nguon-cung-can-ho-dong-bac-tp-hcm-tu-quy-ii-2026-gia-tren-60-trieu-m2.html",
    # Nhịp Sống Kinh Doanh – Q2/2026 xu hướng
    "https://nhipsongkinhdoanh.vn/thi-truong-bat-dong-san-quy-ii-2026-se-dien-bien-theo-chieu-huong-nao-27195.htm",
    # Báo Xây Dựng – Q2/2026 phân hóa sâu, dòng tiền "kén" dự án
    "https://batdongsan.baoxaydung.vn/bat-dong-san-quy-ii-2026-nhieu-trang-thai-phan-hoa-sau-dong-tien-ken-du-an-192260504170334646.htm",
    # CafeF – chuyên gia dự đoán giá chung cư 2026
    "https://cafef.vn/chuyen-gia-du-doan-gia-chung-cu-2026-188260128145910316.chn",
    # Thời Báo Tài Chính – chu kỳ mới nhưng sàng lọc mạnh
    "https://thoibaotaichinhvietnam.vn/thi-truong-bat-dong-san-2026-mo-cua-chu-ky-moi-nhung-sang-loc-manh-193248.html",
    # Nhân Dân – chu kỳ tăng trưởng mới chọn lọc và bền vững
    "https://nhandan.vn/nam-2026-bat-dong-san-bat-dau-chu-ky-tang-truong-moi-chon-loc-va-ben-vung-hon-post937587.html",
    # Vietnam Finance – chung cư Q2 cung tăng giá đi ngang
    "https://vietnamfinance.vn/thi-truong-chung-cu-quy-ii-cung-tang-gia-co-xu-huong-di-ngang-d144779.html",
    # VnExpress – BĐS 2026 sàng lọc đầu cơ
    "https://vnexpress.net/bat-dong-san-2026-nam-sang-loc-dau-co-huong-ve-nhu-cau-o-thuc-5041618.html",
]


async def add_urls_to_notebook(
    client: NotebookLMClient,
    notebook_id: str,
    urls: list[str],
    label: str,
) -> None:
    """Add a list of URLs as sources to a notebook, skipping duplicates."""
    existing = await client.sources.list(notebook_id)
    existing_urls = {s.url for s in existing if s.url}
    existing_titles = {s.title for s in existing if s.title}

    added = skipped = failed = 0
    for url in urls:
        if url in existing_urls:
            logger.info("[%s] SKIP (already exists): %s", label, url[:80])
            skipped += 1
            continue
        try:
            src = await client.sources.add_url(notebook_id, url)
            logger.info("[%s] ADDED: %s → %s", label, url[:80], src.title or src.id)
            added += 1
            await asyncio.sleep(2)  # gentle rate limiting
        except Exception as exc:
            logger.warning("[%s] FAILED: %s — %s", label, url[:60], exc)
            failed += 1

    logger.info(
        "[%s] Done — added=%d  skipped=%d  failed=%d",
        label, added, skipped, failed,
    )


async def main(notebook: str | None = None) -> None:
    logger.info("Daily update — %s", date.today())
    auth = await AuthTokens.from_storage()
    async with NotebookLMClient(auth) as client:
        if notebook in (None, "iki"):
            logger.info("=== Notebook 1: IKI Village & An Khai Hung ===")
            await add_urls_to_notebook(client, NOTEBOOK_IKI, IKI_URLS, "IKI")
        if notebook in (None, "hcmc"):
            logger.info("=== Notebook 2: HCMC Real-Estate Market ===")
            await add_urls_to_notebook(client, NOTEBOOK_HCMC, HCMC_URLS, "HCMC")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Add daily news sources to NotebookLM")
    parser.add_argument(
        "--notebook",
        choices=["iki", "hcmc"],
        default=None,
        help="Which notebook to update (default: both)",
    )
    args = parser.parse_args()
    asyncio.run(main(args.notebook))
