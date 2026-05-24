"""
Daily news updater for NotebookLM notebooks.

Adds latest news URLs about IKI Village, An Khai Hung, and HCMC real estate
to two NotebookLM notebooks.

Usage:
    python add_sources_daily.py

Requirements:
    Set NOTEBOOKLM_AUTH_JSON env var with contents of your storage_state.json,
    OR run `notebooklm login` first to create local auth.
"""

import asyncio
import logging

from notebooklm.client import NotebookLMClient

logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(message)s")
logger = logging.getLogger(__name__)

# Notebook IDs (extracted from URLs provided by user)
NOTEBOOK_IKI_VILLAGE = "fedff7a0-887a-485c-bb52-7f7174c9c429"
NOTEBOOK_HCMC_REALESTATE = "c12f14d9-2ae4-41d5-bdcc-38843b4d0498"

# Latest news URLs for IKI Village / An Khai Hung (May 2026)
IKI_VILLAGE_URLS = [
    "https://thitruongtaichinhtiente.vn/an-khai-hung-khoi-cong-iki-village-tai-mat-tien-vanh-dai-3-82235.html",
    "https://vir.com.vn/an-khai-hung-launches-iki-village-residential-project-in-ho-chi-minh-city-150942.html",
    "https://vietnamnet.vn/khoi-cong-du-an-iki-village-tai-cua-ngo-phia-dong-tp-hcm-2507810.html",
    "https://thuonggiaonline.vn/an-khai-hung-khoi-cong-du-an-iki-village-tai-khu-dong-tp-ho-chi-minh-post569603.html",
    "https://nhipcaudautu.vn/su-kien-doanh-nghiep/an-khai-hung-khoi-cong-iki-village-he-sinh-thai-an-tru-thinh-vuong-3364886/",
    "https://cafeland.vn/du-an/iki-village-du-an-can-ho-tai-tphcm-5359.html",
    "https://vnexpress.net/vanh-dai-3-tp-hcm-tao-loi-the-cho-can-ho-iki-village-5066388.html",
    "https://skyreal.com.vn/du-an/iki-village/",
    "https://news.laodong.vn/ldt/thi-truong/an-khai-hung-khoi-cong-iki-village-he-sinh-thai-an-tru-thinh-vuong-1687010.ldo",
    "https://tcdulichtphcm.vn/tin-trong-nuoc/khoi-cong-du-an-iki-village-tai-mat-tien-vanh-dai-3-c6a112273.html",
    "https://saigonsouthresidences.com.vn/iki-village-tong-quan-du-an-can-ho-dang-chu-y/",
    "https://nudoanhnhan.net/an-khai-hung-khoi-cong-iki-village-he-sinh-thai-an-tru-thinh-vuong.html",
    "https://duongquoccuongbds.com/du-an/iki-village-du-an-can-ho-tai-tphcm-5359-html/",
]

# Latest news URLs for HCMC real estate market (May 2026)
HCMC_REALESTATE_URLS = [
    "https://doanhnghiephoinhap.vn/bat-dong-san-tphcm-quy-ii2026-thi-truong-nin-tho-cho-luc-cau-gia-van-chua-ha-nhiet-132477.html",
    "https://cafef.vn/bds-tphcm-va-vung-phu-can-quy-ii-2026-cung-it-gia-van-neo-cao-188260413091119135.chn",
    "https://vietnamfinance.vn/thi-truong-chung-cu-quy-ii-cung-tang-gia-co-xu-huong-di-ngang-d144779.html",
    "https://nhipsongnhadat.vn/mxh/bung-no-nguon-cung-can-ho-dong-bac-tp-hcm-tu-quy-ii-2026-gia-tren-60-trieu-m2.html",
    "https://nhadautu.vn/gia-can-ho-tphcm-tang-3-sau-moi-quy-d104210.html",
    "https://vnexpress.net/ba-nghich-ly-thach-thuc-thi-truong-dia-oc-2026-5042709.html",
    "https://nld.com.vn/56-nguon-cung-can-ho-o-tphcm-vuot-110-trieu-dong-m-196260407135037718.htm",
    "https://vietstock.vn/2026/03/can-ho-vung-giap-ranh-tp-hcm-dua-tang-gia-4220-1412574.htm",
    "https://tuoitre.vn/vi-sao-gia-chung-cu-tp-hcm-duy-tri-muc-cao-du-nha-dau-tu-ban-ra-nhieu-2026040114505189.htm",
    "https://vnexpress.net/chung-cu-tp-hcm-tiep-tuc-tang-gia-5058472.html",
]


async def get_existing_urls(client: NotebookLMClient, notebook_id: str) -> set[str]:
    """Return set of URLs already in this notebook (to avoid duplicates)."""
    try:
        sources = await client.sources.list(notebook_id)
        return {s.url for s in sources if s.url}
    except Exception as e:
        logger.warning("Could not list sources for %s: %s", notebook_id, e)
        return set()


async def add_urls_to_notebook(
    client: NotebookLMClient,
    notebook_id: str,
    urls: list[str],
    notebook_label: str,
) -> dict[str, list[str]]:
    """Add a list of URLs to a notebook, skipping already-existing ones."""
    existing_urls = await get_existing_urls(client, notebook_id)
    logger.info("[%s] %d existing sources", notebook_label, len(existing_urls))

    added = []
    skipped = []
    failed = []

    for url in urls:
        if url in existing_urls:
            logger.info("[%s] SKIP (already exists): %s", notebook_label, url[:80])
            skipped.append(url)
            continue

        try:
            source = await client.sources.add_url(notebook_id, url)
            logger.info("[%s] ADDED: %s -> %s", notebook_label, source.id[:8], url[:80])
            added.append(url)
            await asyncio.sleep(2)  # be polite to the API
        except Exception as e:
            logger.error("[%s] FAILED: %s | error: %s", notebook_label, url[:80], e)
            failed.append(url)

    return {"added": added, "skipped": skipped, "failed": failed}


async def main():
    logger.info("Starting daily NotebookLM source update (2026-05-24)")

    auth = await NotebookLMClient.from_storage()
    async with auth as client:
        # Notebook 1: IKI Village / An Khai Hung
        logger.info("=== Notebook 1: IKI Village / An Khai Hung ===")
        result1 = await add_urls_to_notebook(
            client,
            NOTEBOOK_IKI_VILLAGE,
            IKI_VILLAGE_URLS,
            "IKI_VILLAGE",
        )

        # Notebook 2: HCMC Real Estate
        logger.info("=== Notebook 2: Thị trường BĐS TP.HCM ===")
        result2 = await add_urls_to_notebook(
            client,
            NOTEBOOK_HCMC_REALESTATE,
            HCMC_REALESTATE_URLS,
            "HCMC_BDS",
        )

    # Summary
    print("\n===== KẾT QUẢ =====")
    print(f"[Notebook 1 - IKI Village]")
    print(f"  Đã thêm:   {len(result1['added'])} URLs")
    print(f"  Bỏ qua:    {len(result1['skipped'])} URLs (đã tồn tại)")
    print(f"  Thất bại:  {len(result1['failed'])} URLs")
    if result1["failed"]:
        for url in result1["failed"]:
            print(f"    ✗ {url}")

    print(f"\n[Notebook 2 - BĐS TP.HCM]")
    print(f"  Đã thêm:   {len(result2['added'])} URLs")
    print(f"  Bỏ qua:    {len(result2['skipped'])} URLs (đã tồn tại)")
    print(f"  Thất bại:  {len(result2['failed'])} URLs")
    if result2["failed"]:
        for url in result2["failed"]:
            print(f"    ✗ {url}")


if __name__ == "__main__":
    asyncio.run(main())
