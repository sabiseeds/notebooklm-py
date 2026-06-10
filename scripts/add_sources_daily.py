#!/usr/bin/env python3
"""
Daily script to add latest news about IKI Village / An Khai Hung
and HCMC real estate market to NotebookLM notebooks.

Usage:
    python scripts/add_sources_daily.py

Authentication:
    Set NOTEBOOKLM_AUTH_JSON env var (contents of storage_state.json)
    OR ensure storage_state.json exists at ~/.notebooklm/profiles/default/storage_state.json
"""

import asyncio
import sys
from datetime import date

from notebooklm import NotebookLMClient

# Notebook IDs
NOTEBOOK_IKI_VILLAGE = "fedff7a0-887a-485c-bb52-7f7174c9c429"
NOTEBOOK_BDS_HCMC = "c12f14d9-2ae4-41d5-bdcc-38843b4d0498"

TODAY = date.today().isoformat()

# URLs for Notebook 1: IKI Village & An Khai Hung
IKI_VILLAGE_URLS = [
    # Khởi công dự án (April 2026)
    "https://dantri.com.vn/bat-dong-san/du-an-iki-village-mat-tien-vanh-dai-3-tphcm-chinh-thuc-khoi-cong-20260417214111369.htm",
    "https://vietnamnet.vn/khoi-cong-du-an-iki-village-tai-cua-ngo-phia-dong-tp-hcm-2507810.html",
    "https://thitruongtaichinhtiente.vn/an-khai-hung-khoi-cong-iki-village-tai-mat-tien-vanh-dai-3-82235.html",
    "https://vnexpress.net/vanh-dai-3-tp-hcm-tao-loi-the-cho-can-ho-iki-village-5066388.html",
    "https://thuonggiaonline.vn/an-khai-hung-khoi-cong-du-an-iki-village-tai-khu-dong-tp-ho-chi-minh-post569603.html",
    "https://cafef.vn/vanh-dai-3-mo-truc-ket-noi-iki-village-dinh-hinh-an-tru-thinh-vuong-188260424170723056.chn",
    "https://baoquocte.vn/chinh-thuc-khoi-cong-du-an-iki-village-383033.html",
    "https://nhipcaudautu.vn/su-kien-doanh-nghiep/an-khai-hung-khoi-cong-iki-village-he-sinh-thai-an-tru-thinh-vuong-3364886/",
    "https://vir.com.vn/an-khai-hung-launches-iki-village-residential-project-in-ho-chi-minh-city-150942.html",
    "https://news.laodong.vn/ldt/thi-truong/an-khai-hung-khoi-cong-iki-village-he-sinh-thai-an-tru-thinh-vuong-1687010.ldo",
    "https://robbreport.com.vn/an-khai-hung-khoi-cong-iki-village-he-sinh-thai-an-tru-thinh-vuong",
    "https://doanhnghiepkinhtexanh.vn/an-khai-hung-khoi-cong-du-an-iki-village-bo-sung-nguon-cung-can-ho-song-xanh-tai-khu-dong-tphcm-a47167.html",
    "https://giadinhonline.vn/iki-village-noi-thien-nhien-cham-ngo-binh-yen-o-lai-d211809.html",
    "https://cafeland.vn/du-an/iki-village-du-an-can-ho-tai-tphcm-5359.html",
]

# URLs for Notebook 2: BDS TP HCM market
BDS_HCMC_URLS = [
    # Thị trường Q2/2026
    "https://cafef.vn/soc-gia-chung-cu-tphcm-cham-moc-cao-nhat-moi-thoi-dai-188260602171146132.chn",
    "https://cafef.vn/bds-tphcm-va-vung-phu-can-quy-ii-2026-cung-it-gia-van-neo-cao-188260413091119135.chn",
    "https://nhandan.vn/tai-can-bang-thi-truong-can-ho-thanh-pho-ho-chi-minh-post968042.html",
    "https://cafef.vn/tphcm-gia-can-ho-van-rat-cao-khu-vuc-trung-tam-len-toi-278-trieu-dong-m-188260424064516877.chn",
    "https://cafef.vn/gia-chung-cu-tphcm-tiep-tuc-tang-bat-chap-lai-suat-cao-vi-mot-ly-do-dac-biet-188260407143006378.chn",
    "https://tienphong.vn/ly-do-gia-can-ho-chung-cu-o-tphcm-tang-vot-nam-2026-post1813376.tpo",
    "https://danviet.vn/bat-dong-san-tphcm-2026-het-thoi-mua-dau-cung-thang-thi-truong-buoc-vao-giai-doan-chon-loc-d1395524.html",
    "https://cafef.vn/bang-gia-dat-tp-ho-chi-minh-2026-thiet-lap-mat-bang-gia-moi-can-ho-hien-huu-tai-phu-my-thanh-vung-trung-ve-gia-188260328193630377.chn",
    "https://cafef.vn/can-ho-resort-khu-nam-tang-toc-ve-dich-du-kien-cat-noc-vao-thang-6-2026-188260522091845122.chn",
    "https://vnexpress.net/gia-can-ho-tp-hcm-vuot-nha-lien-tho-cham-moc-190-trieu-dong-moi-m2-5081634.html",
    "https://vietnamnet.vn/gia-can-ho-tphcm-lap-dinh-gan-200-trieu-dong-m2-nguoi-mua-cho-doi-va-quan-sat-2522910.html",
    "https://www.24h.com.vn/kinh-doanh/gia-chung-cu-tphcm-lai-lap-dinh-moi-c161a1767067.html",
    "https://vietbao.vn/gia-can-ho-vung-loi-tp-ho-chi-minh-tang-soc-cao-nhat-tu-truoc-den-nay-594123.html",
    "https://danviet.vn/can-ho-tphcm-khong-ngung-thiet-lap-mat-bang-gia-moi-san-pham-cao-cap-gan-110-trieu-m2-d1418121.html",
]


async def add_urls_to_notebook(client: NotebookLMClient, notebook_id: str, urls: list[str], label: str) -> None:
    total = len(urls)
    success = 0
    failed = []

    print(f"\n{'='*60}")
    print(f"Notebook: {label}")
    print(f"ID: {notebook_id}")
    print(f"Thêm {total} URL nguồn...")
    print(f"{'='*60}")

    for i, url in enumerate(urls, 1):
        try:
            print(f"[{i}/{total}] Thêm: {url[:80]}...")
            await client.sources.add_url(notebook_id, url)
            success += 1
            print(f"       ✓ Thành công")
        except Exception as e:
            err = str(e)
            print(f"       ✗ Lỗi: {err[:100]}")
            failed.append((url, err))

    print(f"\nKết quả: {success}/{total} thành công")
    if failed:
        print(f"Thất bại ({len(failed)}):")
        for url, err in failed:
            print(f"  - {url[:60]}... : {err[:60]}")


async def main() -> None:
    print(f"NotebookLM Daily Update - {TODAY}")
    print("Kết nối với NotebookLM...")

    async with await NotebookLMClient.from_storage() as client:
        # Notebook 1: IKI Village & An Khai Hung
        await add_urls_to_notebook(
            client,
            NOTEBOOK_IKI_VILLAGE,
            IKI_VILLAGE_URLS,
            "IKI Village & An Khai Hung",
        )

        # Notebook 2: BDS TP HCM
        await add_urls_to_notebook(
            client,
            NOTEBOOK_BDS_HCMC,
            BDS_HCMC_URLS,
            "Bất động sản TP Hồ Chí Minh",
        )

    print("\nHoàn thành!")


if __name__ == "__main__":
    asyncio.run(main())
