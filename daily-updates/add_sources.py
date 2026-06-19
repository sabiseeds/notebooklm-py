#!/usr/bin/env python3
"""
Daily update script: Add collected news to NotebookLM notebooks.

Usage:
    # Set NOTEBOOKLM_AUTH_JSON env var first (from storage_state.json contents)
    export NOTEBOOKLM_AUTH_JSON='<json contents of storage_state.json>'
    python add_sources.py

Or with existing auth (after `notebooklm login`):
    python add_sources.py
"""

import asyncio
import os
import sys
from datetime import date
from pathlib import Path

# Notebook IDs
NOTEBOOK_IKI_VILLAGE = "fedff7a0-887a-485c-bb52-7f7174c9c429"
NOTEBOOK_HCMC_REALESTATE = "c12f14d9-2ae4-41d5-bdcc-38843b4d0498"

# URLs for Notebook 1: IKI Village & An Khai Hung
IKI_VILLAGE_URLS = [
    "https://vir.com.vn/an-khai-hung-launches-iki-village-residential-project-in-ho-chi-minh-city-150942.html",
    "https://news.laodong.vn/ldt/thi-truong/an-khai-hung-khoi-cong-iki-village-he-sinh-thai-an-tru-thinh-vuong-1687010.ldo",
    "https://vccinews.vn/news/63142/an-khai-hung-khoi-cong-iki-village-he-sinh-thai-%E2%80%9Can-tru-%E2%80%93-thinh-vuong%E2%80%9D.html",
    "https://thitruongtaichinhtiente.vn/an-khai-hung-khoi-cong-iki-village-tai-mat-tien-vanh-dai-3-82235.html",
    "https://vnexpress.net/vanh-dai-3-tp-hcm-tao-loi-the-cho-can-ho-iki-village-5066388.html",
    "https://baovanhoa.vn/kinh-te/vanh-dai-3-mo-truc-ket-noi-iki-village-dinh-hinh-an-tru-thinh-vuong-222256.html",
    "https://nhipcaudautu.vn/su-kien-doanh-nghiep/an-khai-hung-khoi-cong-iki-village-he-sinh-thai-an-tru-thinh-vuong-3364886/",
    "https://vietnamnet.vn/khoi-cong-du-an-iki-village-tai-cua-ngo-phia-dong-tp-hcm-2507810.html",
]

# URLs for Notebook 2: HCMC Real Estate Market
HCMC_REALESTATE_URLS = [
    "https://www.cushmanwakefield.com/en/vietnam/news/2026/06/hcmc-apartment-market-rebalances-as-core-prices-rise-and-demand-moves-outward",
    "https://iqiglobal.com/blog/vietnam-property-market-hanoi-hcmc-2026/",
    "https://vir.com.vn/vietnam-real-estate-market-2026-weathering-headwinds-embracing-a-new-cycle-152047.html",
    "https://baovanhoa.vn/kinh-te/thi-truong-bat-dong-san-2026-chung-cu-ha-noi-tphcm-tiep-tuc-nong-nho-go-vuong-phap-ly-226494.html",
    "https://doanhnghiephoinhap.vn/bat-dong-san-tphcm-quy-ii2026-thi-truong-nin-tho-cho-luc-cau-gia-van-chua-ha-nhiet-132477.html",
    "https://danviet.vn/bat-dong-san-tphcm-2026-het-thoi-mua-dau-cung-thang-thi-truong-buoc-vao-giai-doan-chon-loc-d1395524.html",
    "https://vneconomy.vn/bat-dong-san-tang-toc-phuc-hoi-nha-o-vua-tui-tien-van-khat-nguon-cung.htm",
    "https://sahi.vn/tu-nay-den-nam-2026-tp-ho-chi-minh-du-kien-co-khoang-27-000-can-ho-moi-tap-trung-chu-yeu-o-khu-dong/",
]

SCRIPT_DIR = Path(__file__).parent
TODAY = date.today().isoformat()


async def add_sources_to_notebook(
    client, notebook_id: str, urls: list[str], text_file: Path | None = None
) -> dict:
    """Add URL sources and optional text file to a notebook."""
    results = {"added": [], "failed": [], "skipped": []}

    # List existing sources to avoid duplicates
    existing = await client.sources.list(notebook_id)
    existing_urls = set()
    for src in existing:
        # Try to get the URL from source metadata
        try:
            from notebooklm.types import _extract_source_url

            url = _extract_source_url(src._raw) if hasattr(src, "_raw") else None
            if url:
                existing_urls.add(url)
        except Exception:
            pass

    print(f"\nNotebook {notebook_id[:8]}... has {len(existing)} existing sources")

    # Add text summary file if provided
    if text_file and text_file.exists():
        title = f"Tóm tắt cập nhật - {TODAY}"
        print(f"  Adding text summary: {text_file.name}")
        try:
            src = await client.sources.add_text(
                notebook_id,
                text=text_file.read_text(encoding="utf-8"),
                title=title,
            )
            results["added"].append(f"TEXT:{title}")
            print(f"    ✓ Added text source: {src.id}")
        except Exception as e:
            results["failed"].append(f"TEXT:{title} - {e}")
            print(f"    ✗ Failed text source: {e}")

    # Add URL sources
    for url in urls:
        if url in existing_urls:
            print(f"  SKIP (already exists): {url[:80]}")
            results["skipped"].append(url)
            continue

        print(f"  Adding URL: {url[:80]}")
        try:
            src = await client.sources.add_url(notebook_id, url)
            results["added"].append(url)
            print(f"    ✓ Added: {src.id}")
            await asyncio.sleep(1)  # brief pause between additions
        except Exception as e:
            results["failed"].append(f"{url} - {e}")
            print(f"    ✗ Failed: {e}")

    return results


async def main():
    # Import here so errors are clear
    try:
        from notebooklm import NotebookLMClient
    except ImportError:
        print("ERROR: notebooklm-py not installed. Run: pip install -e '.[all]'")
        sys.exit(1)

    print(f"NotebookLM Daily Update - {TODAY}")
    print("=" * 60)

    try:
        async with await NotebookLMClient.from_storage() as client:
            # --- Notebook 1: IKI Village & An Khai Hung ---
            print("\n[1/2] Notebook: IKI Village & An Khai Hung")
            print(f"      ID: {NOTEBOOK_IKI_VILLAGE}")
            iki_text = SCRIPT_DIR / f"iki-village-update-{TODAY}.txt"
            r1 = await add_sources_to_notebook(
                client,
                NOTEBOOK_IKI_VILLAGE,
                IKI_VILLAGE_URLS,
                iki_text if iki_text.exists() else None,
            )

            # --- Notebook 2: HCMC Real Estate ---
            print("\n[2/2] Notebook: BĐS TP.HCM")
            print(f"      ID: {NOTEBOOK_HCMC_REALESTATE}")
            re_text = SCRIPT_DIR / f"hcmc-real-estate-update-{TODAY}.txt"
            r2 = await add_sources_to_notebook(
                client,
                NOTEBOOK_HCMC_REALESTATE,
                HCMC_REALESTATE_URLS,
                re_text if re_text.exists() else None,
            )

            # Summary
            print("\n" + "=" * 60)
            print("SUMMARY")
            print(
                f"Notebook 1 (IKI Village): +{len(r1['added'])} added, {len(r1['skipped'])} skipped, {len(r1['failed'])} failed"
            )
            print(
                f"Notebook 2 (HCMC BĐS):   +{len(r2['added'])} added, {len(r2['skipped'])} skipped, {len(r2['failed'])} failed"
            )

            if r1["failed"] or r2["failed"]:
                print("\nFailed items:")
                for f in r1["failed"] + r2["failed"]:
                    print(f"  - {f}")

    except Exception as e:
        print(f"\nERROR: {e}")
        print("\nAuth check:")
        os.system("notebooklm auth check 2>&1")
        sys.exit(1)


if __name__ == "__main__":
    asyncio.run(main())
