#!/usr/bin/env python3
"""
Script thêm nguồn tin tức mới nhất vào 2 notebook NotebookLM:
1. IKI Village & An Khai Hung (fedff7a0-887a-485c-bb52-7f7174c9c429)
2. Bất động sản TP.HCM (c12f14d9-2ae4-41d5-bdcc-38843b4d0498)

Ngày tìm kiếm: 2026-05-16
"""

import asyncio
import sys

from notebooklm import NotebookLMClient

NOTEBOOK_IKI = "fedff7a0-887a-485c-bb52-7f7174c9c429"
NOTEBOOK_BDS = "c12f14d9-2ae4-41d5-bdcc-38843b4d0498"

# --- URLs cho Notebook 1: IKI Village & An Khai Hung ---
URLS_IKI = [
    # Tin khởi công chính thức 17/4/2026
    "https://vietnamnet.vn/khoi-cong-du-an-iki-village-tai-cua-ngo-phia-dong-tp-hcm-2507810.html",
    "https://dantri.com.vn/bat-dong-san/du-an-iki-village-mat-tien-vanh-dai-3-tphcm-chinh-thuc-khoi-cong-20260417214111369.htm",
    "https://nhipcaudautu.vn/su-kien-doanh-nghiep/an-khai-hung-khoi-cong-iki-village-he-sinh-thai-an-tru-thinh-vuong-3364886/",
    "https://tuoitre.vn/lan-dau-tien-tp-hcm-co-du-an-bat-dong-san-dua-san-vuon-xanh-vao-100-can-ho-20260417132829381.htm",
    "https://baoquocte.vn/chinh-thuc-khoi-cong-du-an-iki-village-383033.html",
    # Phân tích dự án & vị trí Vành đai 3
    "https://vnexpress.net/vanh-dai-3-tp-hcm-tao-loi-the-cho-can-ho-iki-village-5066388.html",
    "https://baovanhoa.vn/kinh-te/vanh-dai-3-mo-truc-ket-noi-iki-village-dinh-hinh-an-tru-thinh-vuong-222256.html",
    "https://thitruongtaichinhtiente.vn/an-khai-hung-khoi-cong-iki-village-tai-mat-tien-vanh-dai-3-82235.html",
    # Đối tác tư vấn & thiết kế
    "https://nagecco.com/khoi-cong-du-an-iki-village-dau-an-chien-luoc-cua-nagecco.html",
    # Tổng quan dự án
    "https://cafeland.vn/du-an/iki-village-du-an-can-ho-tai-tphcm-5359.html",
]

# --- URLs cho Notebook 2: Bất động sản TP.HCM ---
URLS_BDS = [
    # Quý I/2026 - Nguồn cung & giá
    "https://nhandan.vn/quy-i2026-nguon-cung-can-ho-tang-manh-tai-ha-noi-va-thanh-pho-ho-chi-minh-post954008.html",
    "https://vnexpress.net/gia-can-ho-tp-hcm-trung-binh-112-trieu-dong-moi-m2-5069668.html",
    "https://vietnamnet.vn/tphcm-xuat-hien-can-ho-hon-100-ty-dong-nguon-cung-nha-o-moi-don-ve-vung-ven-2515640.html",
    # Quý II/2026 - Xu hướng & dự báo
    "https://doanhnghiephoinhap.vn/bat-dong-san-tphcm-quy-ii2026-thi-truong-nin-tho-cho-luc-cau-gia-van-chua-ha-nhiet-132477.html",
    "https://nhipsongnhadat.vn/mxh/bung-no-nguon-cung-can-ho-dong-bac-tp-hcm-tu-quy-ii-2026-gia-tren-60-trieu-m2.html",
    "https://tienphong.vn/ly-do-gia-can-ho-chung-cu-o-tphcm-tang-vot-nam-2026-post1813376.tpo",
    # Nhu cầu thị trường
    "https://nhandan.vn/dau-2026-nhu-cau-tim-kiem-bat-dong-san-thanh-pho-ho-chi-minh-chiem-50-ca-nuoc-post945905.html",
    # Yếu tố pháp lý tác động giá
    "https://plo.vn/tien-su-dung-dat-moi-de-nang-gia-can-ho-so-cap-bat-tang-post904935.html",
    # Dự báo tổng thể 2026
    "https://nhandan.vn/du-bao-nam-2026-bat-dong-san-ha-noi-tang-truong-thanh-pho-ho-chi-minh-hoi-phuc-post927201.html",
    "https://cafef.vn/khi-nguon-cung-tang-manh-dong-tien-thong-minh-se-chay-ve-dau-188260515191034406.chn",
]


async def add_urls_to_notebook(client: NotebookLMClient, notebook_id: str, urls: list[str], label: str):
    print(f"\n{'='*60}")
    print(f"Notebook: {label}")
    print(f"ID: {notebook_id}")
    print(f"{'='*60}")

    added = []
    failed = []

    for url in urls:
        short = url[:80] + "..." if len(url) > 80 else url
        try:
            source = await client.sources.add_url(notebook_id, url)
            print(f"  ✓ Đã thêm: {short}")
            added.append(source.id)
        except Exception as e:
            print(f"  ✗ Lỗi: {short}")
            print(f"    {e}")
            failed.append(url)

    print(f"\nKết quả: {len(added)} thành công, {len(failed)} thất bại")

    if added:
        print(f"Đang chờ xử lý {len(added)} sources...")
        try:
            await client.sources.wait_for_sources(notebook_id, added, timeout=300)
            print("✓ Tất cả sources đã sẵn sàng!")
        except Exception as e:
            print(f"Cảnh báo khi chờ sources: {e}")

    return added, failed


async def main():
    print("NotebookLM Source Adder - IKI Village & BDS TP.HCM")
    print(f"Ngày: 2026-05-16")
    print()

    try:
        async with await NotebookLMClient.from_storage() as client:
            # Notebook 1: IKI Village
            added1, failed1 = await add_urls_to_notebook(
                client,
                NOTEBOOK_IKI,
                URLS_IKI,
                "IKI Village & An Khai Hung",
            )

            await asyncio.sleep(2)

            # Notebook 2: BDS TP.HCM
            added2, failed2 = await add_urls_to_notebook(
                client,
                NOTEBOOK_BDS,
                URLS_BDS,
                "Bất động sản TP Hồ Chí Minh",
            )

            print("\n" + "="*60)
            print("TỔNG KẾT")
            print("="*60)
            print(f"Notebook IKI Village: {len(added1)} sources thêm thành công")
            print(f"Notebook BDS TP.HCM:  {len(added2)} sources thêm thành công")

            if failed1 or failed2:
                print("\nCác URL thất bại (có thể thêm thủ công):")
                for url in failed1 + failed2:
                    print(f"  - {url}")

    except Exception as e:
        print(f"\n✗ Lỗi kết nối: {e}")
        print("\nVui lòng chạy: notebooklm login")
        sys.exit(1)


if __name__ == "__main__":
    asyncio.run(main())
