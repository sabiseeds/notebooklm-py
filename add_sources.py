"""
Script to add research URLs as sources to NotebookLM notebooks.
Requires NOTEBOOKLM_AUTH_JSON environment variable to be set.
"""

import asyncio
import sys
sys.path.insert(0, 'src')

from notebooklm.client import NotebookLMClient

NOTEBOOK_IKI = "fedff7a0-887a-485c-bb52-7f7174c9c429"
NOTEBOOK_BDS = "c12f14d9-2ae4-41d5-bdcc-38843b4d0498"

IKI_URLS = [
    "https://dantri.com.vn/bat-dong-san/du-an-iki-village-mat-tien-vanh-dai-3-tphcm-chinh-thuc-khoi-cong-20260417214111369.htm",
    "https://vietnamnet.vn/khoi-cong-du-an-iki-village-tai-cua-ngo-phia-dong-tp-hcm-2507810.html",
    "https://nhipcaudautu.vn/su-kien-doanh-nghiep/an-khai-hung-khoi-cong-iki-village-he-sinh-thai-an-tru-thinh-vuong-3364886/",
    "https://thuonggiaonline.vn/an-khai-hung-khoi-cong-du-an-iki-village-tai-khu-dong-tp-ho-chi-minh-post569603.html",
    "https://thitruongtaichinhtiente.vn/an-khai-hung-khoi-cong-iki-village-tai-mat-tien-vanh-dai-3-82235.html",
    "https://baoquocte.vn/chinh-thuc-khoi-cong-du-an-iki-village-383033.html",
    "https://vir.com.vn/an-khai-hung-launches-iki-village-residential-project-in-ho-chi-minh-city-150942.html",
    "https://baovanhoa.vn/kinh-te/vanh-dai-3-mo-truc-ket-noi-iki-village-dinh-hinh-an-tru-thinh-vuong-222256.html",
    "https://vccinews.vn/news/63142/an-khai-hung-khoi-cong-iki-village-he-sinh-thai-%E2%80%9Can-tru-%E2%80%93-thinh-vuong%E2%80%9D.html",
    "https://doanhnghiepkinhtexanh.vn/an-khai-hung-khoi-cong-du-an-iki-village-bo-sung-nguon-cung-can-ho-song-xanh-tai-khu-dong-tphcm-a47167.html",
    "https://robbreport.com.vn/an-khai-hung-khoi-cong-iki-village-he-sinh-thai-an-tru-thinh-vuong",
    "https://giadinhonline.vn/iki-village-noi-thien-nhien-cham-ngo-binh-yen-o-lai-d211809.html",
    "https://news.laodong.vn/ldt/thi-truong/an-khai-hung-khoi-cong-iki-village-he-sinh-thai-an-tru-thinh-vuong-1687010.ldo",
    "https://www.bachy-soletanche.vn/en/strategic-partnership-signing-ceremony-for-iki-village-crafting-enduring-values/",
]

BDS_URLS = [
    "https://tienphong.vn/ly-do-gia-can-ho-chung-cu-o-tphcm-tang-vot-nam-2026-post1813376.tpo",
    "https://cafef.vn/tphcm-gia-can-ho-van-rat-cao-khu-vuc-trung-tam-len-toi-278-trieu-dong-m-188260424064516877.chn",
    "https://nhadautu.vn/gia-can-ho-tphcm-tang-3-sau-moi-quy-d104210.html",
    "https://plo.vn/tien-su-dung-dat-moi-de-nang-gia-can-ho-so-cap-bat-tang-post904935.html",
    "https://thuongtruong.com.vn/news/can-ho-cao-cap-tphcm-tang-toc-dau-nam-2026-nguon-cung-doi-dao-gia-tiep-tuc-leo-thang-162499.html",
    "https://nhipsongnhadat.vn/dau-nam-2026-gia-can-ho-tai-tp-hcm-da-tang-vot-nguyen-nhan-do-dau.html",
    "https://nhipsongnhadat.vn/mxh/bung-no-nguon-cung-can-ho-dong-bac-tp-hcm-tu-quy-ii-2026-gia-tren-60-trieu-m2.html",
    "https://vietbao.vn/thi-truong-bat-dong-san-2026-chung-cu-ha-noi-tphcm-tiep-tuc-nong-nho-go-vuong-phap-ly-591589.html",
    "https://doanhnghiephoinhap.vn/nhu-cau-tim-kiem-bat-dong-san-tphcm-chiem-50-ca-nuoc-dau-2026-128372.html",
    "https://danviet.vn/can-ho-tphcm-khong-ngung-thiet-lap-mat-bang-gia-moi-san-pham-cao-cap-gan-110-trieu-m2-d1418121.html",
    "https://thanhnien.vn/bang-gia-dat-tphcm-de-xuat-ap-dung-tu-112026-ra-sao-185251223162431004.htm",
    "https://cafeland.vn/tin-tuc/tin-vui-nguoi-dan-tphcm-tam-thoi-ap-dung-bang-gia-dat-truc-tiep-khong-can-he-so-k-148455.html",
]


async def add_urls_to_notebook(client, notebook_id, urls, label):
    print(f"\n=== {label} ===")
    success = 0
    failed = 0
    for url in urls:
        try:
            source = await client.sources.add_url(notebook_id, url)
            print(f"  ✓ Added: {url[:80]}")
            success += 1
            await asyncio.sleep(1.5)
        except Exception as e:
            print(f"  ✗ Failed ({e}): {url[:80]}")
            failed += 1
    print(f"  → {success} added, {failed} failed")


async def main():
    async with await NotebookLMClient.from_storage() as client:
        await add_urls_to_notebook(client, NOTEBOOK_IKI, IKI_URLS, "Notebook 1: IKI Village & An Khải Hưng")
        await add_urls_to_notebook(client, NOTEBOOK_BDS, BDS_URLS, "Notebook 2: BĐS TP.HCM")
    print("\nDone!")


if __name__ == "__main__":
    asyncio.run(main())
