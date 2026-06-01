"""
Daily source updater for NotebookLM notebooks.

Usage:
    python add_daily_sources.py

Prerequisites:
    1. Authenticate: notebooklm login   (run once on a machine with a browser)
    2. OR set environment variable: export NOTEBOOKLM_AUTH_JSON='{"cookies":[...]}'

Notebooks:
    1. IKI Village / An Khai Hung:  fedff7a0-887a-485c-bb52-7f7174c9c429
    2. BDS TPHCM:                   c12f14d9-2ae4-41d5-bdcc-38843b4d0498
"""

import asyncio
import sys
from notebooklm import NotebookLMClient

NOTEBOOK_IKI = "fedff7a0-887a-485c-bb52-7f7174c9c429"
NOTEBOOK_BDS = "c12f14d9-2ae4-41d5-bdcc-38843b4d0498"

# --- IKI Village & An Khai Hung URLs (June 2026) ---
SOURCES_IKI = [
    "https://vir.com.vn/an-khai-hung-launches-iki-village-residential-project-in-ho-chi-minh-city-150942.html",
    "https://news.laodong.vn/ldt/thi-truong/an-khai-hung-khoi-cong-iki-village-he-sinh-thai-an-tru-thinh-vuong-1687010.ldo",
    "https://thitruongtaichinhtiente.vn/an-khai-hung-khoi-cong-iki-village-tai-mat-tien-vanh-dai-3-82235.html",
    "https://thuonggiaonline.vn/an-khai-hung-khoi-cong-du-an-iki-village-tai-khu-dong-tp-ho-chi-minh-post569603.html",
    "https://vietnamnet.vn/khoi-cong-du-an-iki-village-tai-cua-ngo-phia-dong-tp-hcm-2507810.html",
    "https://baoquocte.vn/chinh-thuc-khoi-cong-du-an-iki-village-383033.html",
    "https://nagecco.com/khoi-cong-du-an-iki-village-dau-an-chien-luoc-cua-nagecco.html",
    "https://nhipcaudautu.vn/su-kien-doanh-nghiep/an-khai-hung-khoi-cong-iki-village-he-sinh-thai-an-tru-thinh-vuong-3364886/",
    "https://cafef.vn/vanh-dai-3-mo-truc-ket-noi-iki-village-dinh-hinh-an-tru-thinh-vuong-188260424170723056.chn",
    "https://vnexpress.net/vanh-dai-3-tp-hcm-tao-loi-the-cho-can-ho-iki-village-5066388.html",
    "https://nudoanhnhan.net/an-khai-hung-khoi-cong-iki-village-he-sinh-thai-an-tru-thinh-vuong.html",
    "https://doanhnghiepkinhtexanh.vn/an-khai-hung-khoi-cong-du-an-iki-village-bo-sung-nguon-cung-can-ho-song-xanh-tai-khu-dong-tphcm-a47167.html",
    "https://www.bachy-soletanche.vn/en/strategic-partnership-signing-ceremony-for-iki-village-crafting-enduring-values/",
]

# --- BDS TPHCM URLs (June 2026) ---
SOURCES_BDS = [
    "https://cafef.vn/bds-tphcm-va-vung-phu-can-quy-ii-2026-cung-it-gia-van-neo-cao-188260413091119135.chn",
    "https://doanhnghiephoinhap.vn/bat-dong-san-tphcm-quy-ii2026-thi-truong-nin-tho-cho-luc-cau-gia-van-chua-ha-nhiet-132477.html",
    "https://nhadautu.vn/gia-can-ho-tphcm-tang-3-sau-moi-quy-d104210.html",
    "https://vnexpress.net/ba-nghich-ly-thach-thuc-thi-truong-dia-oc-2026-5042709.html",
    "https://baodauthau.vn/bat-dong-san-tphcm-quy-i2026-thanh-khoan-suy-yeu-thi-truong-tu-sang-loc-post196963.html",
    "https://tienphong.vn/ly-do-gia-can-ho-chung-cu-o-tphcm-tang-vot-nam-2026-post1813376.tpo",
    "https://cafef.vn/tphcm-gia-can-ho-van-rat-cao-khu-vuc-trung-tam-len-toi-278-trieu-dong-m-188260424064516877.chn",
    "https://cafef.vn/gia-chung-cu-tphcm-tiep-tuc-tang-bat-chap-lai-suat-cao-vi-mot-ly-do-dac-biet-188260407143006378.chn",
    "https://market.vinhomes.vn/blog/top-10-du-an-chung-cu-tp-hcm-vi-tri-vang-duoc-gioi-dau-tu-san-don-2026",
    "https://plo.vn/thi-truong-bat-dong-san-viet-nam-2026-xu-huong-phuc-hoi-va-nhung-tin-hieu-dang-chu-y-post899311.html",
    "https://baodauthau.vn/giai-ma-nut-that-gia-nha-tphcm-2026-khi-thi-truong-dung-hinh-vi-gia-ao-va-lai-that-post195853.html",
    "https://danviet.vn/bat-dong-san-tphcm-2026-het-thoi-mua-dau-cung-thang-thi-truong-buoc-vao-giai-doan-chon-loc-d1395524.html",
    "https://plo.vn/bat-dong-san-nha-o-tphcm-dau-nam-lai-suat-siet-chat-thanh-khoan-post903263.html",
    "https://nhipsongnhadat.vn/dau-nam-2026-gia-can-ho-tai-tp-hcm-da-tang-vot-nguyen-nhan-do-dau.html",
]


async def add_urls_to_notebook(client: NotebookLMClient, notebook_id: str, urls: list[str], label: str) -> None:
    """Add a list of URLs as sources to a notebook, skipping duplicates."""
    print(f"\n{'='*60}")
    print(f"Notebook: {label} ({notebook_id})")
    print(f"{'='*60}")

    existing = await client.sources.list(notebook_id)
    existing_urls = set()
    for src in existing:
        url = getattr(src, "url", None) or getattr(src, "source_url", None)
        if url:
            existing_urls.add(url.rstrip("/"))

    added, skipped, failed = 0, 0, 0
    for url in urls:
        if url.rstrip("/") in existing_urls:
            print(f"  [SKIP] Already exists: {url[:80]}")
            skipped += 1
            continue
        try:
            src = await client.sources.add_url(notebook_id, url)
            print(f"  [OK]   Added: {url[:80]}")
            added += 1
        except Exception as e:
            print(f"  [FAIL] {url[:80]}\n         Error: {e}")
            failed += 1

    print(f"\n  Summary: {added} added, {skipped} skipped, {failed} failed")


async def main() -> None:
    try:
        async with await NotebookLMClient.from_storage() as client:
            await add_urls_to_notebook(client, NOTEBOOK_IKI, SOURCES_IKI, "IKI Village / An Khai Hung")
            await add_urls_to_notebook(client, NOTEBOOK_BDS, SOURCES_BDS, "BDS TP Ho Chi Minh")
            print("\nDone!")
    except FileNotFoundError:
        print("ERROR: Not authenticated. Run:  notebooklm login")
        print("Or set: export NOTEBOOKLM_AUTH_JSON='{\"cookies\":[...]}'")
        sys.exit(1)


if __name__ == "__main__":
    asyncio.run(main())
