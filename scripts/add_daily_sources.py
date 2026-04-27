"""Daily source updater for NotebookLM notebooks.

Adds the latest news/info for:
  - Notebook 1: IKI Village & An Khải Hưng project updates
  - Notebook 2: HCMC apartment real estate market updates

Usage:
    # Must authenticate first:
    #   notebooklm login
    # Then run:
    python scripts/add_daily_sources.py

    # Or with inline auth (CI/CD):
    NOTEBOOKLM_AUTH_JSON='...' python scripts/add_daily_sources.py

    # Dry-run (just list what would be added):
    python scripts/add_daily_sources.py --dry-run

    # Skip a notebook:
    python scripts/add_daily_sources.py --skip-nb1
    python scripts/add_daily_sources.py --skip-nb2
"""

import argparse
import asyncio
import logging
import sys
from datetime import date

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s  %(levelname)-7s  %(message)s",
    datefmt="%H:%M:%S",
)
log = logging.getLogger(__name__)

# ── Notebook IDs ──────────────────────────────────────────────────────────────
NOTEBOOK_IKI = "fedff7a0-887a-485c-bb52-7f7174c9c429"   # IKI Village / An Khai Hung
NOTEBOOK_BDS = "c12f14d9-2ae4-41d5-bdcc-38843b4d0498"   # HCMC Real Estate Market

# ── Sources: IKI Village & An Khải Hưng ──────────────────────────────────────
# Collected: 2026-04-27
IKI_SOURCES = [
    {
        "url": "https://vir.com.vn/an-khai-hung-launches-iki-village-residential-project-in-ho-chi-minh-city-150942.html",
        "note": "VIR – An Khai Hung launches IKI Village (EN)",
    },
    {
        "url": "https://ankhaihung.vn/du-an/iki-vn/",
        "note": "Official project page – ankhaihung.vn",
    },
    {
        "url": "https://nhipcaudautu.vn/su-kien-doanh-nghiep/an-khai-hung-khoi-cong-iki-village-he-sinh-thai-an-tru-thinh-vuong-3364886/",
        "note": "Nhịp Cầu Đầu Tư – An Khải Hưng khởi công IKI Village",
    },
    {
        "url": "https://vnexpress.net/vanh-dai-3-tp-hcm-tao-loi-the-cho-can-ho-iki-village-5066388.html",
        "note": "VnExpress – Vành đai 3 tạo lợi thế cho IKI Village",
    },
    {
        "url": "https://vietnamnet.vn/khoi-cong-du-an-iki-village-tai-cua-ngo-phia-dong-tp-hcm-2507810.html",
        "note": "Vietnamnet – Khởi công IKI Village cửa ngõ phía Đông",
    },
    {
        "url": "https://cafef.vn/vanh-dai-3-mo-truc-ket-noi-iki-village-dinh-hinh-an-tru-thinh-vuong-188260424170723056.chn",
        "note": "CafeF – Vành đai 3 mở trục kết nối IKI Village",
    },
    {
        "url": "https://doanhnghiepkinhtexanh.vn/an-khai-hung-khoi-cong-du-an-iki-village-bo-sung-nguon-cung-can-ho-song-xanh-tai-khu-dong-tphcm-a47167.html",
        "note": "Doanh Nghiệp Kinh Tế Xanh – IKI Village căn hộ sống xanh khu Đông",
    },
    {
        "url": "https://thuonggiaonline.vn/an-khai-hung-khoi-cong-du-an-iki-village-tai-khu-dong-tp-ho-chi-minh-post569603.html",
        "note": "Thương Gia Online – An Khải Hưng khởi công IKI Village khu Đông",
    },
    {
        "url": "https://www.bachy-soletanche.vn/en/strategic-partnership-signing-ceremony-for-iki-village-crafting-enduring-values/",
        "note": "Bachy Soletanche – Strategic partnership for IKI Village",
    },
    {
        "url": "https://tcdulichtphcm.vn/tin-trong-nuoc/khoi-cong-du-an-iki-village-tai-mat-tien-vanh-dai-3-c6a112273.html",
        "note": "Tạp Chí Du Lịch TPHCM – IKI Village mặt tiền Vành đai 3",
    },
]

# ── Sources: HCMC Apartment Real Estate Market ────────────────────────────────
# Collected: 2026-04-27
BDS_SOURCES = [
    {
        "url": "https://tapchikinhtetaichinh.vn/thi-truong-can-ho-chung-cu-quy-i2026-lech-cung-can-ho-hang-a-ap-dao-153950.html",
        "note": "TKTC – Thị trường căn hộ Q1/2026: lệch cung, hạng A áp đảo",
    },
    {
        "url": "https://nhandan.vn/quy-i2026-nguon-cung-can-ho-tang-manh-tai-ha-noi-va-thanh-pho-ho-chi-minh-post954008.html",
        "note": "Nhân Dân – Q1/2026 nguồn cung căn hộ tăng mạnh HN & TPHCM",
    },
    {
        "url": "https://thoibaonganhang.vn/bat-dong-san-quy-i2026-chung-cu-dan-song-dat-nen-tram-lang-180898.html",
        "note": "Thời Báo Ngân Hàng – BĐS Q1/2026: chung cư dẫn sóng, đất nền trầm lắng",
    },
    {
        "url": "https://24hmoney.vn/news/thi-truong-bat-dong-san-quy-i-2026-gia-nha-lap-dinh-nhung-thanh-khoan-cham-lai-c3a2771117.html",
        "note": "24HMoney – BĐS Q1/2026: giá nhà lập đỉnh, thanh khoản chậm lại",
    },
    {
        "url": "https://tuoitre.vn/nam-2026-nguon-cung-chung-cu-tang-manh-sao-gia-ban-chua-giam-20260324140740796.htm",
        "note": "Tuổi Trẻ – Nguồn cung chung cư tăng mạnh nhưng giá chưa giảm 2026",
    },
    {
        "url": "https://plo.vn/tien-su-dung-dat-moi-de-nang-gia-can-ho-so-cap-bat-tang-post904935.html",
        "note": "Pháp Luật TP.HCM – Tiền sử dụng đất mới đè nặng, giá căn hộ sơ cấp bật tăng",
    },
    {
        "url": "https://cafef.vn/tphcm-gia-can-ho-van-rat-cao-khu-vuc-trung-tam-len-toi-278-trieu-dong-m-188260424064516877.chn",
        "note": "CafeF – TPHCM: giá căn hộ trung tâm lên tới 278 triệu đồng/m²",
    },
    {
        "url": "https://vietstock.vn/2026/03/can-ho-vung-giap-ranh-tp-hcm-dua-tang-gia-4220-1412574.htm",
        "note": "Vietstock – Căn hộ vùng giáp ranh TPHCM đua tăng giá",
    },
    {
        "url": "https://doanhnghiephoinhap.vn/bat-dong-san-tphcm-quy-ii2026-thi-truong-nin-tho-cho-luc-cau-gia-van-chua-ha-nhiet-132477.html",
        "note": "Doanh Nghiệp Hội Nhập – BĐS TPHCM Q2/2026: thị trường nín thở chờ lực cầu",
    },
    {
        "url": "https://tapchikinhtetaichinh.vn/sap-co-30-du-an-chung-cu-mo-ban-gia-co-noi-cham-200-trieu-dongm2-153729.html",
        "note": "TKTC – Sắp có 30 dự án chung cư mở bán, giá có nơi 200 triệu đồng/m²",
    },
    {
        "url": "https://vietnamfinance.vn/lai-suat-tang-co-de-doa-thi-truong-chung-cu-2026-d142289.html",
        "note": "Vietnam Finance – Lãi suất tăng có đe doạ thị trường chung cư 2026?",
    },
    {
        "url": "https://nhadautu.vn/gia-can-ho-tphcm-tang-3-sau-moi-quy-d104210.html",
        "note": "Nhà Đầu Tư – Giá căn hộ TPHCM tăng 3% sau mỗi quý",
    },
]


async def add_urls_to_notebook(
    client,
    notebook_id: str,
    sources: list[dict],
    label: str,
    dry_run: bool = False,
) -> tuple[int, int]:
    """Add a list of URL sources to a notebook. Returns (ok, failed) counts."""
    ok = failed = 0
    for item in sources:
        url = item["url"]
        note = item["note"]
        if dry_run:
            log.info("[DRY-RUN] Would add to %s (%s): %s", label, note, url)
            ok += 1
            continue
        try:
            log.info("Adding to %s: %s", label, note)
            await client.sources.add_url(notebook_id, url)
            ok += 1
        except Exception as exc:
            log.warning("FAILED %s — %s", url, exc)
            failed += 1
        # Small delay to avoid rate limiting
        await asyncio.sleep(1.5)
    return ok, failed


async def main(skip_nb1: bool, skip_nb2: bool, dry_run: bool) -> None:
    try:
        from notebooklm import NotebookLMClient
    except ImportError:
        log.error("notebooklm-py not installed. Run: pip install notebooklm-py")
        sys.exit(1)

    today = date.today().isoformat()
    log.info("=== Daily NotebookLM source update — %s ===", today)

    if dry_run:
        # Dry-run: just list what would be added without auth
        if not skip_nb1:
            log.info("--- [DRY-RUN] Notebook 1: IKI Village & An Khải Hưng (%s) ---", NOTEBOOK_IKI)
            for item in IKI_SOURCES:
                log.info("  Would add: [%s] %s", item["note"], item["url"])
        if not skip_nb2:
            log.info("--- [DRY-RUN] Notebook 2: HCMC Real Estate (%s) ---", NOTEBOOK_BDS)
            for item in BDS_SOURCES:
                log.info("  Would add: [%s] %s", item["note"], item["url"])
        log.info("=== Dry-run complete — %d NB1 sources, %d NB2 sources ===",
                 len(IKI_SOURCES), len(BDS_SOURCES))
        return

    async with await NotebookLMClient.from_storage() as client:
        if not skip_nb1:
            log.info("--- Notebook 1: IKI Village & An Khải Hưng (%s) ---", NOTEBOOK_IKI)
            ok, failed = await add_urls_to_notebook(
                client, NOTEBOOK_IKI, IKI_SOURCES, "IKI Village", dry_run
            )
            log.info("Notebook 1 done — added: %d, failed: %d", ok, failed)

        if not skip_nb2:
            log.info("--- Notebook 2: HCMC Real Estate (%s) ---", NOTEBOOK_BDS)
            ok, failed = await add_urls_to_notebook(
                client, NOTEBOOK_BDS, BDS_SOURCES, "HCMC BDS", dry_run
            )
            log.info("Notebook 2 done — added: %d, failed: %d", ok, failed)

    log.info("=== Done ===")


def parse_args() -> argparse.Namespace:
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--dry-run", action="store_true", help="List sources without adding them")
    p.add_argument("--skip-nb1", action="store_true", help="Skip Notebook 1 (IKI Village)")
    p.add_argument("--skip-nb2", action="store_true", help="Skip Notebook 2 (HCMC BDS)")
    return p.parse_args()


if __name__ == "__main__":
    args = parse_args()
    asyncio.run(main(skip_nb1=args.skip_nb1, skip_nb2=args.skip_nb2, dry_run=args.dry_run))
