#!/usr/bin/env python3
"""
Script cập nhật thông tin hàng ngày về IKI Village, An Khai Hung
và thị trường BĐS chung cư TP HCM vào NotebookLM.

Chạy: python add_sources.py
Yêu cầu: đã chạy `notebooklm login` hoặc đặt NOTEBOOKLM_AUTH_JSON
"""

import asyncio
import sys

# Notebook IDs
NOTEBOOK_IKI = "fedff7a0-887a-485c-bb52-7f7174c9c429"
NOTEBOOK_BDS = "c12f14d9-2ae4-41d5-bdcc-38843b4d0498"

# URLs về IKI Village và An Khai Hung (cập nhật 2026-05-12)
URLS_IKI_VILLAGE = [
    "https://ankhaihung.vn/du-an/iki-vn/",
    "https://vietnamnet.vn/khoi-cong-du-an-iki-village-tai-cua-ngo-phia-dong-tp-hcm-2507810.html",
    "https://baoquocte.vn/chinh-thuc-khoi-cong-du-an-iki-village-383033.html",
    "https://vnexpress.net/vanh-dai-3-tp-hcm-tao-loi-the-cho-can-ho-iki-village-5066388.html",
    "https://nhipcaudautu.vn/su-kien-doanh-nghiep/an-khai-hung-khoi-cong-iki-village-he-sinh-thai-an-tru-thinh-vuong-3364886/",
    "https://thuonggiaonline.vn/an-khai-hung-khoi-cong-du-an-iki-village-tai-khu-dong-tp-ho-chi-minh-post569603.html",
    "https://baovanhoa.vn/kinh-te/vanh-dai-3-mo-truc-ket-noi-iki-village-dinh-hinh-an-tru-thinh-vuong-222256.html",
    "https://doanhnghiepkinhtexanh.vn/an-khai-hung-khoi-cong-du-an-iki-village-bo-sung-nguon-cung-can-ho-song-xanh-tai-khu-dong-tphcm-a47167.html",
    "https://cafeland.vn/du-an/iki-village-du-an-can-ho-tai-tphcm-5359.html",
    "https://robbreport.com.vn/an-khai-hung-khoi-cong-iki-village-he-sinh-thai-an-tru-thinh-vuong",
    "https://skyreal.com.vn/du-an/iki-village/",
    "https://tranquyet.vn/chu-dau-tu-iki-village-nang-luc-trien-khai-va-uy-tin-thi-truong-bds/",
    "https://tcdulichtphcm.vn/tin-trong-nuoc/khoi-cong-du-an-iki-village-tai-mat-tien-vanh-dai-3-c6a112273.html",
    "https://duanecoresidence.com/tong-quan-du-an-iki-village-nhung-yeu-to-tao-nen-gia-tri-ben-vung/",
    "https://ikivillage.net/",
    "https://saigonsouthresidences.com.vn/iki-village-tong-quan-du-an-can-ho-dang-chu-y/",
    "https://nudoanhnhan.net/an-khai-hung-khoi-cong-iki-village-he-sinh-thai-an-tru-thinh-vuong.html",
    "https://vccinews.vn/news/63142/an-khai-hung-khoi-cong-iki-village-he-sinh-thai-%E2%80%9Can-tru-%E2%80%93-thinh-vuong%E2%80%9D.html",
    "https://www.bachy-soletanche.vn/en/strategic-partnership-signing-ceremony-for-iki-village-crafting-enduring-values/",
]

# URLs về thị trường BĐS chung cư TP HCM (cập nhật 2026-05-12)
URLS_BDS_HCM = [
    "https://tapchikinhtetaichinh.vn/thi-truong-can-ho-chung-cu-quy-i2026-lech-cung-can-ho-hang-a-ap-dao-153950.html",
    "https://nhandan.vn/dau-2026-nhu-cau-tim-kiem-bat-dong-san-thanh-pho-ho-chi-minh-chiem-50-ca-nuoc-post945905.html",
    "https://nhandan.vn/nam-2026-du-bao-nguon-cung-moi-tiep-tuc-tang-o-ha-noi-va-thanh-pho-ho-chi-minh-post936081.html",
    "https://nhandan.vn/quy-i2026-nguon-cung-can-ho-tang-manh-tai-ha-noi-va-thanh-pho-ho-chi-minh-post954008.html",
    "https://tienphong.vn/ly-do-gia-can-ho-chung-cu-o-tphcm-tang-vot-nam-2026-post1813376.tpo",
    "https://cafef.vn/tphcm-gia-can-ho-van-rat-cao-khu-vuc-trung-tam-len-toi-278-trieu-dong-m-188260424064516877.chn",
    "https://nhadautu.vn/gia-can-ho-tphcm-tang-3-sau-moi-quy-d104210.html",
    "https://doanhnghiephoinhap.vn/thi-truong-bat-dong-san-q12026-nguon-cung-tang-gap-25-lan-134039.html",
    "https://www.vietnamplus.vn/gia-ban-chung-cu-moi-tai-ha-noi-va-tphcm-trung-binh-hon-110-trieu-dongm2-post1106868.vnp",
    "https://cafef.vn/chuyen-gia-du-doan-gia-chung-cu-2026-188260128145910316.chn",
    "https://plo.vn/tien-su-dung-dat-moi-de-nang-gia-can-ho-so-cap-bat-tang-post904935.html",
    "https://tienphong.vn/ly-do-gia-can-ho-chung-cu-o-tphcm-tang-vot-nam-2026-post1813376.tpo",
    "https://saovietcorp.vn/gia-chung-cu-bat-dong-san-du-kien-tang-manh-trong-nam-2026.html",
    "https://baomoi.com/thi-truong-bat-dong-san-2026-chung-cu-ha-noi-tp-hcm-tiep-tuc-nong-nho-go-vuong-phap-ly-c55124770.epi",
    "https://www.doanhnhanthuonghieu.vn/2026/02/dau-nam-2026-nhu-cau-tim-kiem-bat-dong-san.html",
]


async def add_urls_to_notebook(client, notebook_id: str, urls: list[str], label: str) -> None:
    print(f"\n{'='*60}")
    print(f"Thêm sources vào notebook: {label}")
    print(f"Notebook ID: {notebook_id}")
    print(f"Số lượng URLs: {len(urls)}")
    print("=" * 60)

    success = 0
    failed = 0
    for i, url in enumerate(urls, 1):
        try:
            print(f"[{i}/{len(urls)}] Đang thêm: {url[:80]}...")
            result = await client.sources.add_url(notebook_id, url)
            print(f"  ✓ OK - source_id: {result.id}")
            success += 1
            # Tránh rate limiting
            await asyncio.sleep(1)
        except Exception as e:
            print(f"  ✗ Lỗi: {e}")
            failed += 1

    print(f"\nKết quả: {success} thành công, {failed} thất bại")


async def main():
    try:
        from notebooklm import NotebookLMClient
    except ImportError:
        print("Lỗi: Chưa cài notebooklm-py. Chạy: pip install -e '.[all]'")
        sys.exit(1)

    print("Đang kết nối NotebookLM...")
    try:
        async with await NotebookLMClient.from_storage() as client:
            print("Xác thực thành công!")

            # Notebook 1: IKI Village & An Khai Hung
            await add_urls_to_notebook(
                client,
                NOTEBOOK_IKI,
                URLS_IKI_VILLAGE,
                "IKI Village & An Khai Hung",
            )

            # Notebook 2: BĐS TP HCM
            await add_urls_to_notebook(
                client,
                NOTEBOOK_BDS,
                URLS_BDS_HCM,
                "Thị trường BĐS chung cư TP HCM",
            )

    except Exception as e:
        if "not logged in" in str(e).lower() or "auth" in str(e).lower() or "storage" in str(e).lower():
            print("\n⚠️  Chưa xác thực! Vui lòng chạy:")
            print("  notebooklm login")
            print("\nSau đó chạy lại script này.")
        else:
            print(f"\nLỗi: {e}")
        sys.exit(1)


if __name__ == "__main__":
    asyncio.run(main())
