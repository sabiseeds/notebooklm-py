#!/usr/bin/env python3
"""
Script để thêm các URL mới nhất về IKI Village, An Khai Hung và 
thị trường bất động sản TP HCM vào các notebook NotebookLM.

Cần xác thực trước: notebooklm login
Hoặc set env var: NOTEBOOKLM_AUTH_JSON='<nội dung storage_state.json>'
"""

import asyncio
import os
import sys
from datetime import date

# Notebook IDs
NOTEBOOK_IKI = "fedff7a0-887a-485c-bb52-7f7174c9c429"
NOTEBOOK_BDS = "c12f14d9-2ae4-41d5-bdcc-38843b4d0498"

# URLs về IKI Village và An Khai Hung (cập nhật tháng 5/2026)
IKI_URLS = [
    "https://vir.com.vn/an-khai-hung-launches-iki-village-residential-project-in-ho-chi-minh-city-150942.html",
    "https://vietnamnet.vn/khoi-cong-du-an-iki-village-tai-cua-ngo-phia-dong-tp-hcm-2507810.html",
    "https://dantri.com.vn/bat-dong-san/du-an-iki-village-mat-tien-vanh-dai-3-tphcm-chinh-thuc-khoi-cong-20260417214111369.htm",
    "https://vnexpress.net/vanh-dai-3-tp-hcm-tao-loi-the-cho-can-ho-iki-village-5066388.html",
    "https://nhipcaudautu.vn/su-kien-doanh-nghiep/an-khai-hung-khoi-cong-iki-village-he-sinh-thai-an-tru-thinh-vuong-3364886/",
    "https://cafeland.vn/du-an/iki-village-du-an-can-ho-tai-tphcm-5359.html",
    "https://baoquocte.vn/chinh-thuc-khoi-cong-du-an-iki-village-383033.html",
    "https://thitruongtaichinhtiente.vn/an-khai-hung-khoi-cong-iki-village-tai-mat-tien-vanh-dai-3-82235.html",
    "https://thuonggiaonline.vn/an-khai-hung-khoi-cong-du-an-iki-village-tai-khu-dong-tp-ho-chi-minh-post569603.html",
    "https://vccinews.vn/news/63142/an-khai-hung-khoi-cong-iki-village-he-sinh-thai-an-tru-thinh-vuong.html",
    "https://www.bachy-soletanche.vn/en/strategic-partnership-signing-ceremony-for-iki-village-crafting-enduring-values/",
    "https://doanhnghiepkinhtexanh.vn/an-khai-hung-khoi-cong-du-an-iki-village-bo-sung-nguon-cung-can-ho-song-xanh-tai-khu-dong-tphcm-a47167.html",
]

# URLs về thị trường BDS TP HCM (cập nhật tháng 5/2026)
BDS_URLS = [
    "https://antv.gov.vn/kinh-te-5/can-ho-tp-hcm-khong-ngung-thiet-lap-mat-bang-gia-moi-ky-vong-phuc-hoi-tu-cac-chinh-sach-vi-mo-5112981D7.html",
    "https://baodauthau.vn/giai-ma-nut-that-gia-nha-tphcm-2026-khi-thi-truong-dung-hinh-vi-gia-ao-va-lai-that-post195853.html",
    "https://nhadautu.vn/gia-can-ho-tphcm-tang-3-sau-moi-quy-d104210.html",
    "https://plo.vn/bat-dong-san-nha-o-tphcm-dau-nam-lai-suat-siet-chat-thanh-khoan-post903263.html",
    "https://plo.vn/thi-truong-bat-dong-san-viet-nam-2026-xu-huong-phuc-hoi-va-nhung-tin-hieu-dang-chu-y-post899311.html",
    "https://vnexpress.net/ba-nghich-ly-thach-thuc-thi-truong-dia-oc-2026-5042709.html",
    "https://cafef.vn/bds-tphcm-va-vung-phu-can-quy-ii-2026-cung-it-gia-van-neo-cao-188260413091119135.chn",
    "https://doanhnghiephoinhap.vn/bat-dong-san-tphcm-quy-ii2026-thi-truong-nin-tho-cho-luc-cau-gia-van-chua-ha-nhiet-132477.html",
    "https://nhipsongnhadat.vn/dau-nam-2026-gia-can-ho-tai-tp-hcm-da-tang-vot-nguyen-nhan-do-dau.html",
    "https://baodauthau.vn/bat-dong-san-tphcm-quy-i2026-thanh-khoan-suy-yeu-thi-truong-tu-sang-loc-post196963.html",
    "https://nhipsongnhadat.vn/mxh/bung-no-nguon-cung-can-ho-dong-bac-tp-hcm-tu-quy-ii-2026-gia-tren-60-trieu-m2.html",
    "https://danviet.vn/can-ho-tphcm-khong-ngung-thiet-lap-mat-bang-gia-moi-san-pham-cao-cap-gan-110-trieu-m2-d1418121.html",
    "https://vnexpress.net/gia-can-ho-tp-hcm-trung-binh-112-trieu-dong-moi-m2-5069668.html",
    "https://tienphong.vn/ly-do-gia-can-ho-chung-cu-o-tphcm-tang-vot-nam-2026-post1813376.tpo",
]


async def add_urls_to_notebook(client, notebook_id, urls, notebook_name):
    """Thêm danh sách URL vào một notebook."""
    print(f"\n{'='*60}")
    print(f"Thêm sources vào: {notebook_name}")
    print(f"Notebook ID: {notebook_id}")
    print(f"Số URLs cần thêm: {len(urls)}")
    print('='*60)
    
    success = 0
    failed = 0
    
    for i, url in enumerate(urls, 1):
        try:
            print(f"[{i}/{len(urls)}] Đang thêm: {url[:70]}...")
            source = await client.sources.add_url(notebook_id, url)
            print(f"  ✓ Thành công - Source ID: {source.id[:20]}...")
            success += 1
            # Delay nhỏ để tránh rate limiting
            await asyncio.sleep(2)
        except Exception as e:
            print(f"  ✗ Lỗi: {e}")
            failed += 1
            await asyncio.sleep(1)
    
    print(f"\nKết quả: {success} thành công, {failed} thất bại")
    return success, failed


async def main():
    print(f"NotebookLM Source Updater")
    print(f"Ngày: {date.today()}")
    print(f"Chủ đề: IKI Village, An Khai Hung, BDS TP HCM\n")

    try:
        from notebooklm import NotebookLMClient
    except ImportError:
        print("Lỗi: Chưa cài notebooklm-py")
        print("Chạy: pip install -e '.[all]'")
        sys.exit(1)
    
    try:
        async with await NotebookLMClient.from_storage() as client:
            print("✓ Đã xác thực thành công!\n")
            
            # Thêm vào Notebook 1: IKI Village & An Khai Hung
            s1, f1 = await add_urls_to_notebook(
                client, 
                NOTEBOOK_IKI, 
                IKI_URLS,
                "IKI Village & An Khai Hung"
            )
            
            # Delay giữa các notebook
            await asyncio.sleep(3)
            
            # Thêm vào Notebook 2: BDS TP HCM
            s2, f2 = await add_urls_to_notebook(
                client,
                NOTEBOOK_BDS,
                BDS_URLS,
                "Thị trường BDS TP HCM"
            )
            
            print(f"\n{'='*60}")
            print(f"TỔNG KẾT")
            print(f"Notebook IKI Village: {s1}/{len(IKI_URLS)} sources")
            print(f"Notebook BDS TP HCM: {s2}/{len(BDS_URLS)} sources")
            print('='*60)
            
    except FileNotFoundError:
        print("✗ Lỗi xác thực: Chưa đăng nhập NotebookLM")
        print("\nCách xác thực:")
        print("  1. Trên máy local: notebooklm login")
        print("  2. Lấy auth: cat ~/.notebooklm/profiles/default/storage_state.json")
        print("  3. Set env var: export NOTEBOOKLM_AUTH_JSON='<nội dung json trên>'")
        print("  4. Chạy lại script này")
        sys.exit(1)
    except ValueError as e:
        print(f"✗ Lỗi xác thực: {e}")
        sys.exit(1)


if __name__ == "__main__":
    asyncio.run(main())
