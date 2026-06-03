#!/usr/bin/env python3
"""
Script thêm nguồn tin tức hàng ngày vào 2 notebook NotebookLM.

Notebook 1 - IKI Village & An Khai Hung:
  ID: fedff7a0-887a-485c-bb52-7f7174c9c429

Notebook 2 - Thị trường BĐS TP.HCM:
  ID: c12f14d9-2ae4-41d5-bdcc-38843b4d0498

Yêu cầu: Đã xác thực qua `notebooklm login` hoặc set NOTEBOOKLM_AUTH_JSON
"""

import asyncio
import sys
from datetime import date

# ===================== DỮ LIỆU NGUỒN TIN =====================

# Ngày thu thập: 2026-06-03
COLLECTION_DATE = date.today().isoformat()

NOTEBOOK_IKI = "fedff7a0-887a-485c-bb52-7f7174c9c429"
NOTEBOOK_BDS = "c12f14d9-2ae4-41d5-bdcc-38843b4d0498"

# URL về IKI Village & An Khải Hưng
IKI_URLS = [
    "https://vietnamnet.vn/khoi-cong-du-an-iki-village-tai-cua-ngo-phia-dong-tp-hcm-2507810.html",
    "https://thitruongtaichinhtiente.vn/an-khai-hung-khoi-cong-iki-village-tai-mat-tien-vanh-dai-3-82235.html",
    "https://thuonggiaonline.vn/an-khai-hung-khoi-cong-du-an-iki-village-tai-khu-dong-tp-ho-chi-minh-post569603.html",
    "https://vnexpress.net/vanh-dai-3-tp-hcm-tao-loi-the-cho-can-ho-iki-village-5066388.html",
    "https://vir.com.vn/an-khai-hung-launches-iki-village-residential-project-in-ho-chi-minh-city-150942.html",
    "https://nhipcaudautu.vn/su-kien-doanh-nghiep/an-khai-hung-khoi-cong-iki-village-he-sinh-thai-an-tru-thinh-vuong-3364886/",
    "https://doanhnghiepkinhtexanh.vn/an-khai-hung-khoi-cong-du-an-iki-village-bo-sung-nguon-cung-can-ho-song-xanh-tai-khu-dong-tphcm-a47167.html",
    "https://baovanhoa.vn/kinh-te/vanh-dai-3-mo-truc-ket-noi-iki-village-dinh-hinh-an-tru-thinh-vuong-222256.html",
    "https://baoquocte.vn/chinh-thuc-khoi-cong-du-an-iki-village-383033.html",
    "https://robbreport.com.vn/an-khai-hung-khoi-cong-iki-village-he-sinh-thai-an-tru-thinh-vuong",
    "https://skyreal.com.vn/du-an/iki-village/",
    "https://giadinhonline.vn/iki-village-noi-thien-nhien-cham-ngo-binh-yen-o-lai-d211809.html",
    "https://ankhaihung.vn/du-an/iki-vn/",
    "https://cafeland.vn/du-an/iki-village-du-an-can-ho-tai-tphcm-5359.html",
    "https://ikivillage.net/",
]

# URL về thị trường BĐS TP.HCM
BDS_URLS = [
    "https://tienphong.vn/ly-do-gia-can-ho-chung-cu-o-tphcm-tang-vot-nam-2026-post1813376.tpo",
    "https://baovanhoa.vn/kinh-te/thi-truong-bat-dong-san-2026-chung-cu-ha-noi-tphcm-tiep-tuc-nong-nho-go-vuong-phap-ly-226494.html",
    "https://vietnamfinance.vn/nam-2026-thi-truong-chung-cu-se-nong-hay-lang-d139769.html",
    "https://kenh14.vn/soc-gia-chung-cu-tphcm-cham-moc-cao-nhat-moi-thoi-dai-215260602172346887.chn",
    "https://nhadautu.vn/gia-can-ho-tphcm-tang-3-sau-moi-quy-d104210.html",
    "https://vnexpress.net/ba-nghich-ly-thach-thuc-thi-truong-dia-oc-2026-5042709.html",
    "https://laodongthudo.vn/thi-truong-bat-dong-san-tphcm-tang-nhe-nguon-cung-va-gia-ban-199951.html",
    "https://doanhnghiepcuocsong.vn/thi-truong-nha-o-tphcm-2026-phap-ly-va-ha-tang-quyet-dinh-cuoc-choi-a247759.html",
    "https://vnexpress.net/tag/chung-cu-tp-hcm-760058",
    "https://toancanhbatdongsan.com.vn/nguon-cung-can-ho-tphcm-dich-chuyen-ve-cac-do-thi-ve-tinh-a3995",
    "https://vietbao.vn/msb-va-du-bao-loi-nhuan-doanh-nghiep-bat-dong-san-tphcm-nam-2026-593829.html",
    "https://cafeland.vn/du-an/can-ho-chung-cu-tai-tp-ho-chi-minh/",
    "https://laodong.vn/ldt/thi-truong/du-bao-khu-vuc-dau-tu-bat-dong-san-2026-khi-gia-chung-cu-ha-noi-cham-nguong-ky-luc-1676181.ldo",
    "https://vietnamfinance.vn/lai-suat-tang-co-de-doa-thi-truong-chung-cu-2026-d142289.html",
    "https://www.infocanho.com/cac-du-an-can-ho-chung-cu-moi-tai-tphcm-dang-mo-ban.html",
]

# ===================== LOGIC THÊM NGUỒN =====================

async def add_sources_to_notebook(client, notebook_id: str, urls: list[str], label: str):
    """Thêm danh sách URL vào notebook, bỏ qua lỗi từng URL."""
    print(f"\n{'='*60}")
    print(f"[{label}] Notebook: {notebook_id}")
    print(f"Thêm {len(urls)} nguồn tin...")
    print('='*60)

    success, failed = 0, []
    for i, url in enumerate(urls, 1):
        try:
            print(f"  [{i}/{len(urls)}] {url[:70]}...")
            src = await client.sources.add_url(notebook_id, url)
            print(f"    ✓ Đã thêm: {src.title or 'N/A'} (ID: {src.id[:8]}...)")
            success += 1
            await asyncio.sleep(1)  # Tránh rate limit
        except Exception as e:
            err = str(e)[:80]
            print(f"    ✗ Lỗi: {err}")
            failed.append((url, err))

    print(f"\nKết quả: {success}/{len(urls)} thành công")
    if failed:
        print(f"Thất bại ({len(failed)}):")
        for url, err in failed:
            print(f"  - {url[:60]}... → {err}")
    return success, failed


async def main():
    try:
        from notebooklm import NotebookLMClient
    except ImportError:
        print("Lỗi: Chưa cài notebooklm-py")
        print("Chạy: pip install notebooklm-py")
        sys.exit(1)

    print(f"Ngày thu thập: {COLLECTION_DATE}")
    print("Khởi tạo NotebookLM client...")

    try:
        async with await NotebookLMClient.from_storage() as client:
            # Notebook 1: IKI Village & An Khải Hưng
            s1, f1 = await add_sources_to_notebook(
                client, NOTEBOOK_IKI, IKI_URLS,
                "IKI Village & An Khải Hưng"
            )

            await asyncio.sleep(2)

            # Notebook 2: Thị trường BĐS TP.HCM
            s2, f2 = await add_sources_to_notebook(
                client, NOTEBOOK_BDS, BDS_URLS,
                "Thị trường BĐS TP.HCM"
            )

            print(f"\n{'='*60}")
            print("TỔNG KẾT:")
            print(f"  Notebook 1 (IKI Village): {s1}/{len(IKI_URLS)} thành công")
            print(f"  Notebook 2 (BĐS TP.HCM): {s2}/{len(BDS_URLS)} thành công")
            print('='*60)

    except Exception as e:
        print(f"\nLỗi kết nối: {e}")
        print("\nKiểm tra xác thực:")
        print("  notebooklm auth check")
        print("  notebooklm login  (nếu chưa đăng nhập)")
        sys.exit(1)


if __name__ == "__main__":
    asyncio.run(main())
