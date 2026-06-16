#!/usr/bin/env python3
"""
Script to add URLs as sources to two NotebookLM notebooks.
Run: source .venv/bin/activate && python add_sources.py
"""

import asyncio
import sys
from notebooklm import NotebookLMClient

# Notebook IDs from URL
NOTEBOOK_IKI = "fedff7a0-887a-485c-bb52-7f7174c9c429"
NOTEBOOK_BDS = "c12f14d9-2ae4-41d5-bdcc-38843b4d0498"

# URLs for IKI Village & An Khải Hưng notebook
IKI_URLS = [
    "https://vnexpress.net/vanh-dai-3-tp-hcm-tao-loi-the-cho-can-ho-iki-village-5066388.html",
    "https://vietnamnet.vn/khoi-cong-du-an-iki-village-tai-cua-ngo-phia-dong-tp-hcm-2507810.html",
    "https://dantri.com.vn/bat-dong-san/du-an-iki-village-mat-tien-vanh-dai-3-tphcm-chinh-thuc-khoi-cong-20260417214111369.htm",
    "https://tuoitre.vn/lan-dau-tien-tp-hcm-co-du-an-bat-dong-san-dua-san-vuon-xanh-vao-100-can-ho-20260417132829381.htm",
    "https://nhipcaudautu.vn/su-kien-doanh-nghiep/an-khai-hung-khoi-cong-iki-village-he-sinh-thai-an-tru-thinh-vuong-3364886/",
    "https://thuonggiaonline.vn/an-khai-hung-khoi-cong-du-an-iki-village-tai-khu-dong-tp-ho-chi-minh-post569603.html",
    "https://cafeland.vn/du-an/iki-village-du-an-can-ho-tai-tphcm-5359.html",
    "https://thitruongtaichinhtiente.vn/an-khai-hung-khoi-cong-iki-village-tai-mat-tien-vanh-dai-3-82235.html",
    "https://vir.com.vn/an-khai-hung-launches-iki-village-residential-project-in-ho-chi-minh-city-150942.html",
    "https://baovanhoa.vn/kinh-te/vanh-dai-3-mo-truc-ket-noi-iki-village-dinh-hinh-an-tru-thinh-vuong-222256.html",
]

# URLs for TP HCM real estate market notebook
BDS_URLS = [
    "https://doanhnghiephoinhap.vn/bat-dong-san-tphcm-quy-ii2026-thi-truong-nin-tho-cho-luc-cau-gia-van-chua-ha-nhiet-132477.html",
    "https://tapchikinhtetaichinh.vn/thi-truong-can-ho-chung-cu-quy-i2026-lech-cung-can-ho-hang-a-ap-dao-153950.html",
    "https://stockbiz.vn/tin-tuc/thi-truong-chung-cu-quy-ii-cung-tang-gia-co-xu-huong-di-ngang/39969519",
    "https://tienphong.vn/ly-do-gia-can-ho-chung-cu-o-tphcm-tang-vot-nam-2026-post1813376.tpo",
    "https://vietstock.vn/2026/03/can-ho-vung-giap-ranh-tp-hcm-dua-tang-gia-4220-1412574.htm",
    "https://nhipsongnhadat.vn/mxh/bung-no-nguon-cung-can-ho-dong-bac-tp-hcm-tu-quy-ii-2026-gia-tren-60-trieu-m2.html",
    "https://thoibaotaichinhvietnam.vn/thi-truong-bat-dong-san-2026-mo-cua-chu-ky-moi-nhung-sang-loc-manh-193248.html",
    "https://tuoitrethudo.vn/du-bao-thi-truong-bat-dong-san-tp-ho-chi-minh-va-vung-can-298747.html",
    "https://senvangdata.com.vn/tag/gia-chung-cu-tp-hcm-2026",
]


async def add_urls_to_notebook(client, notebook_id, urls, notebook_name):
    print(f"\n{'='*60}")
    print(f"Adding sources to: {notebook_name}")
    print(f"Notebook ID: {notebook_id}")
    print(f"{'='*60}")

    added = []
    failed = []

    for url in urls:
        try:
            print(f"  Adding: {url[:80]}...")
            source = await client.sources.add_url(notebook_id, url)
            print(f"  ✓ Added (id: {source.id[:12]}...)")
            added.append(url)
            await asyncio.sleep(2)  # Rate limiting
        except Exception as e:
            print(f"  ✗ Failed: {e}")
            failed.append((url, str(e)))

    print(f"\nSummary for {notebook_name}:")
    print(f"  Added:  {len(added)}/{len(urls)}")
    print(f"  Failed: {len(failed)}/{len(urls)}")
    if failed:
        for url, err in failed:
            print(f"    - {url[:60]}: {err}")

    return added, failed


async def main():
    print("Connecting to NotebookLM...")
    try:
        async with await NotebookLMClient.from_storage() as client:
            print("✓ Authenticated successfully")

            # Add IKI Village sources
            iki_added, iki_failed = await add_urls_to_notebook(
                client, NOTEBOOK_IKI, IKI_URLS, "IKI Village & An Khải Hưng"
            )

            # Add BDS sources
            bds_added, bds_failed = await add_urls_to_notebook(
                client, NOTEBOOK_BDS, BDS_URLS, "Bất động sản TP HCM"
            )

            print(f"\n{'='*60}")
            print("TOTAL RESULTS:")
            print(f"  IKI Village notebook: {len(iki_added)} sources added")
            print(f"  BDS TP HCM notebook:  {len(bds_added)} sources added")
            print(f"{'='*60}")

    except Exception as e:
        print(f"✗ Authentication failed: {e}")
        print("\nTo fix: run 'notebooklm login' to authenticate with your Google account.")
        print("Or set NOTEBOOKLM_AUTH_JSON environment variable with your auth JSON.")
        sys.exit(1)


if __name__ == "__main__":
    asyncio.run(main())
