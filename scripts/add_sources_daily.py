"""Daily source addition script for IKI Village & HCM real estate notebooks."""

import asyncio
import sys
from notebooklm import NotebookLMClient

NOTEBOOK_IKI = "fedff7a0-887a-485c-bb52-7f7174c9c429"
NOTEBOOK_BDS = "c12f14d9-2ae4-41d5-bdcc-38843b4d0498"

IKI_VILLAGE_URLS = [
    "https://thuonggiaonline.vn/an-khai-hung-khoi-cong-du-an-iki-village-tai-khu-dong-tp-ho-chi-minh-post569603.html",
    "https://vietnamnet.vn/khoi-cong-du-an-iki-village-tai-cua-ngo-phia-dong-tp-hcm-2507810.html",
    "https://vnexpress.net/vanh-dai-3-tp-hcm-tao-loi-the-cho-can-ho-iki-village-5066388.html",
    "https://nhipcaudautu.vn/su-kien-doanh-nghiep/an-khai-hung-khoi-cong-iki-village-he-sinh-thai-an-tru-thinh-vuong-3364886/",
    "https://doanhnghiepkinhtexanh.vn/an-khai-hung-khoi-cong-du-an-iki-village-bo-sung-nguon-cung-can-ho-song-xanh-tai-khu-dong-tphcm-a47167.html",
    "https://thitruongtaichinhtiente.vn/an-khai-hung-khoi-cong-iki-village-tai-mat-tien-vanh-dai-3-82235.html",
    "https://cafeland.vn/du-an/iki-village-du-an-can-ho-tai-tphcm-5359.html",
    "https://baoquocte.vn/chinh-thuc-khoi-cong-du-an-iki-village-383033.html",
    "https://giadinhonline.vn/iki-village-noi-thien-nhien-cham-ngo-binh-yen-o-lai-d211809.html",
    "https://baovanhoa.vn/kinh-te/vanh-dai-3-mo-truc-ket-noi-iki-village-dinh-hinh-an-tru-thinh-vuong-222256.html",
    "https://vccinews.vn/news/63142/an-khai-hung-khoi-cong-iki-village-he-sinh-thai-an-tru-thinh-vuong.html",
]

BDS_HCMC_URLS = [
    "https://doanhnghiephoinhap.vn/bat-dong-san-tphcm-quy-ii2026-thi-truong-nin-tho-cho-luc-cau-gia-van-chua-ha-nhiet-132477.html",
    "https://thoibaotaichinhvietnam.vn/thi-truong-bat-dong-san-2026-mo-cua-chu-ky-moi-nhung-sang-loc-manh-193248.html",
    "https://tapchikinhtetaichinh.vn/thi-truong-can-ho-chung-cu-quy-i2026-lech-cung-can-ho-hang-a-ap-dao-153950.html",
    "https://tienphong.vn/ly-do-gia-can-ho-chung-cu-o-tphcm-tang-vot-nam-2026-post1813376.tpo",
    "https://nhipsongnhadat.vn/mxh/bung-no-nguon-cung-can-ho-dong-bac-tp-hcm-tu-quy-ii-2026-gia-tren-60-trieu-m2.html",
    "https://cafef.vn/bds-tphcm-va-vung-phu-can-quy-ii-2026-cung-it-gia-van-neo-cao-188260413091119135.chn",
    "https://nhandan.vn/quy-ii2026-thi-truong-bat-dong-san-se-don-lan-song-nguon-cung-moi-post955878.html",
    "https://vov.vn/kinh-te/thi-truong-bat-dong-san-kich-ban-nao-cho-quy-tiep-theo-cua-nam-2026-post1281924.vov",
    "https://vietnamfinance.vn/thi-truong-chung-cu-quy-ii-cung-tang-gia-co-xu-huong-di-ngang-d144779.html",
]


async def add_urls(client, notebook_id, urls, label):
    print(f"\n=== {label} ===")
    existing = await client.sources.list(notebook_id)
    existing_urls = {s.url for s in existing if s.url}
    added = 0
    for url in urls:
        if url in existing_urls:
            print(f"  SKIP (already exists): {url[:80]}")
            continue
        try:
            src = await client.sources.add_url(notebook_id, url)
            print(f"  ADDED: {src.id} — {url[:80]}")
            added += 1
            await asyncio.sleep(2)
        except Exception as e:
            print(f"  ERROR: {url[:80]}\n    {e}")
    print(f"  Done: {added} new sources added.")
    return added


async def main():
    async with await NotebookLMClient.from_storage() as client:
        total = 0
        total += await add_urls(client, NOTEBOOK_IKI, IKI_VILLAGE_URLS, "IKI Village & An Khải Hưng")
        total += await add_urls(client, NOTEBOOK_BDS, BDS_HCMC_URLS, "BĐS TP Hồ Chí Minh")
        print(f"\nTotal sources added: {total}")


if __name__ == "__main__":
    asyncio.run(main())
