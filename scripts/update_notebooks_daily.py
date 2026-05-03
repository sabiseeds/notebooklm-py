#!/usr/bin/env python3
"""Script to add daily news sources to NotebookLM notebooks.

Usage:
    # First, authenticate once:
    notebooklm login

    # Then run this script:
    python scripts/update_notebooks_daily.py

Notebooks:
    1. IKI Village & An Khai Hung: fedff7a0-887a-485c-bb52-7f7174c9c429
    2. HCMC Real Estate Market:    c12f14d9-2ae4-41d5-bdcc-38843b4d0498
"""

import asyncio
import sys
from datetime import date

from notebooklm import NotebookLMClient

NOTEBOOK_IKI = "fedff7a0-887a-485c-bb52-7f7174c9c429"
NOTEBOOK_HCMC = "c12f14d9-2ae4-41d5-bdcc-38843b4d0498"

# ── Sources for IKI Village & An Khai Hung (tháng 5/2026) ─────────────────────

IKI_URLS = [
    "https://vir.com.vn/an-khai-hung-launches-iki-village-residential-project-in-ho-chi-minh-city-150942.html",
    "https://ankhaihung.vn/du-an/iki-vn/",
    "https://vnexpress.net/vanh-dai-3-tp-hcm-tao-loi-the-cho-can-ho-iki-village-5066388.html",
    "https://vietnamnet.vn/khoi-cong-du-an-iki-village-tai-cua-ngo-phia-dong-tp-hcm-2507810.html",
    "https://nhipcaudautu.vn/su-kien-doanh-nghiep/an-khai-hung-khoi-cong-iki-village-he-sinh-thai-an-tru-thinh-vuong-3364886/",
    "https://thuonggiaonline.vn/an-khai-hung-khoi-cong-du-an-iki-village-tai-khu-dong-tp-ho-chi-minh-post569603.html",
    "https://vccinews.vn/news/63142/an-khai-hung-khoi-cong-iki-village-he-sinh-thai-%E2%80%9Can-tru-%E2%80%93-thinh-vuong%E2%80%9D.html",
    "https://nudoanhnhan.net/an-khai-hung-khoi-cong-iki-village-he-sinh-thai-an-tru-thinh-vuong.html",
    "https://cafeland.vn/du-an/iki-village-du-an-can-ho-tai-tphcm-5359.html",
    "https://tcdulichtphcm.vn/tin-trong-nuoc/khoi-cong-du-an-iki-village-tai-mat-tien-vanh-dai-3-c6a112273.html",
    "https://doanhnghiepkinhtexanh.vn/an-khai-hung-khoi-cong-du-an-iki-village-bo-sung-nguon-cung-can-ho-song-xanh-tai-khu-dong-tphcm-a47167.html",
    "https://giadinhonline.vn/iki-village-noi-thien-nhien-cham-ngo-binh-yen-o-lai-d211809.html",
    "https://www.bachy-soletanche.vn/en/strategic-partnership-signing-ceremony-for-iki-village-crafting-enduring-values/",
]

# Summary text source (tổng hợp thông tin từ ngày 03/05/2026)
IKI_SUMMARY_TEXT = f"""=== TÓM TẮT TIN TỨC IKI VILLAGE & AN KHẢI HƯNG — {date.today().strftime('%d/%m/%Y')} ===

## Dự Án IKI Village – Thông Tin Cơ Bản
- Chủ đầu tư: Công ty Đầu tư An Khải Hưng
- Vị trí: Phường Long Phước, TP. Hồ Chí Minh (mặt tiền Vành đai 3, đường Lò Lu kéo dài)
- Quy mô: 5,1 hecta | 2 tòa tháp | 424 căn hộ
- Tiếp giáp hai mặt sông Tắc và kênh Trau Trảu

## Tiến Độ
- Lễ khởi công: 17/04/2026
- Dự kiến mở bán: Quý III/2026
- Dự kiến bàn giao: Quý I/2028

## Vị Trí Chiến Lược
- Vành đai 3 TP.HCM (8 làn xe) dự kiến thông xe tháng 6/2026
- Kết nối nhanh đến trung tâm TP.HCM, sân bay quốc tế Long Thành
- Kết nối các trung tâm kinh tế phía Nam qua nút giao Gò Công

## Điểm Nổi Bật
- Concept "Wellness Living" – lối sống hướng đến sức khỏe và trường thọ
- Mỗi căn hộ có khu vườn riêng, tích hợp thiên nhiên
- Dịch vụ y tế toàn diện: phòng bệnh, phục hồi, tái tạo sức khỏe với thiết bị công nghệ cao
- Hợp tác chiến lược với Bachy Soletanche Vietnam về nền móng

## Về An Khải Hưng
- Đây là bước triển khai mới trong phân khúc BDS gắn với sức khỏe và sống xanh
- Công ty theo đuổi hệ sinh thái "An Trú – Thịnh Vượng"

Nguồn: VIR, VnExpress, VietnamNet, Nhịp Cầu Đầu Tư, VCC News, CafeLand, Thuơng Gia (tháng 4-5/2026)
"""

# ── Sources for HCMC Real Estate Market (tháng 5/2026) ────────────────────────

HCMC_URLS = [
    "https://tapchikinhtetaichinh.vn/thi-truong-can-ho-chung-cu-quy-i2026-lech-cung-can-ho-hang-a-ap-dao-153950.html",
    "https://nhandan.vn/quy-i2026-nguon-cung-can-ho-tang-manh-tai-ha-noi-va-thanh-pho-ho-chi-minh-post954008.html",
    "https://nhandan.vn/nam-2026-du-bao-nguon-cung-moi-tiep-tuc-tang-o-ha-noi-va-thanh-pho-ho-chi-minh-post936081.html",
    "https://iqiglobal.com/blog/hcmc-hanoi-apartment-prices-market-update-2026/",
    "https://bambooroutes.com/blogs/news/ho-chi-minh-city-real-estate-market",
    "https://www.cushmanwakefield.com/en/vietnam/insights/ho-chi-minh-city-marketbeat/residential-marketbeat",
    "https://www.globalpropertyguide.com/asia/vietnam/price-history",
    "https://www.doanhnhanthuonghieu.vn/2026/02/dau-nam-2026-nhu-cau-tim-kiem-bat-dong-san.html",
]

HCMC_SUMMARY_TEXT = f"""=== THỊ TRƯỜNG BẤT ĐỘNG SẢN TP. HỒ CHÍ MINH — CẬP NHẬT {date.today().strftime('%d/%m/%Y')} ===

## Quý I/2026 – Tổng Quan

### Nguồn Cung
- Nguồn cung mới tại TP.HCM chiếm ~18% tổng nguồn cung toàn quốc
- Tổng nguồn cung mới dự kiến 27.000–32.000 căn hộ/năm
- Quý I/2026: nguồn cung tăng mạnh, nhưng lệch về phân khúc hạng A và hạng sang
- Hơn 50% căn hộ mở bán mới có giá từ 100 triệu đồng/m² trở lên

### Giao Dịch
- Quý I/2026: tỷ lệ hấp thụ ~78% (hơn 3.300 sản phẩm)
- Giảm gần 68% so với quý trước do thiếu hàng phân khúc tầm trung
- Căn hộ hạng sang và hạng A chiếm tỷ trọng giao dịch lớn nhất

### Giá Bán
- Giá trung bình khu vực trung tâm TP.HCM: ~102 triệu đồng/m²
- Giá trên thị trường sơ cấp: xu hướng giảm từ nửa cuối 2025, hiện đang đi ngang
- Q4/2025: giá căn hộ trung bình tăng 24,3% so với cùng kỳ, đạt ~4.057 USD/m²
- Q3/2025 (sơ cấp): giá trung bình 5.251 USD/m², tăng 65% y/y (do phân khúc cao cấp áp đảo)
- Căn hộ 85m² tại The Metropole (An Khánh): 130–180 triệu đồng/m²

## Xu Hướng 2026
- Thị trường phục hồi rõ nét từ năm 2025, tiếp tục đà phục hồi trong 2026
- Cải cách pháp lý (Luật Đất đai 2024, Luật Nhà ở 2023) tạo động lực mới
- Nhu cầu tìm kiếm BDS TP.HCM (mới) chiếm ~50% cả nước đầu năm 2026
- Vành đai 3 thông xe (dự kiến tháng 6/2026) tạo thêm áp lực tăng giá khu Đông và Nam

## Phân Khúc Đáng Chú Ý
- Căn hộ xanh/wellness: xu hướng mới nổi, nhiều dự án theo đuổi concept sức khỏe
- Khu Đông (TP. Thủ Đức): hưởng lợi trực tiếp từ hạ tầng Vành đai 3
- Giá căn hộ tầm trung (1–3 tỷ đồng) khan hiếm, cung không đủ cầu

Nguồn: Tạp chí Kinh tế Tài chính, Nhân Dân, IQI Global, Cushman & Wakefield,
        Global Property Guide, Doanh nhân Thương hiệu (Q1-Q2/2026)
"""


async def add_sources_to_notebook(
    client: NotebookLMClient,
    notebook_id: str,
    notebook_name: str,
    urls: list[str],
    summary_text: str,
) -> None:
    print(f"\n{'='*60}")
    print(f"Notebook: {notebook_name}")
    print(f"ID: {notebook_id}")
    print(f"{'='*60}")

    # Add text summary first
    print(f"\n[1/2] Thêm bản tóm tắt văn bản...")
    try:
        title = f"Tóm tắt tin tức – {date.today().strftime('%d/%m/%Y')}"
        src = await client.sources.add_text(notebook_id, summary_text, title=title)
        print(f"  ✓ Đã thêm: {src.title or title}")
    except Exception as e:
        print(f"  ✗ Lỗi khi thêm text: {e}")

    # Add URLs
    print(f"\n[2/2] Thêm {len(urls)} liên kết URL...")
    ok = 0
    fail = 0
    for i, url in enumerate(urls, 1):
        try:
            src = await client.sources.add_url(notebook_id, url)
            print(f"  ✓ [{i}/{len(urls)}] {src.title or url[:60]}")
            ok += 1
            await asyncio.sleep(1)  # tránh rate limiting
        except Exception as e:
            print(f"  ✗ [{i}/{len(urls)}] {url[:60]}: {e}")
            fail += 1

    print(f"\nKết quả: {ok} thành công, {fail} thất bại")


async def main() -> None:
    print(f"NotebookLM Daily Source Updater — {date.today().strftime('%d/%m/%Y')}")
    print("=" * 60)

    async with await NotebookLMClient.from_storage() as client:
        # Notebook 1: IKI Village & An Khai Hung
        await add_sources_to_notebook(
            client,
            NOTEBOOK_IKI,
            "IKI Village & An Khải Hưng",
            IKI_URLS,
            IKI_SUMMARY_TEXT,
        )

        # Notebook 2: HCMC Real Estate Market
        await add_sources_to_notebook(
            client,
            NOTEBOOK_HCMC,
            "Thị Trường BDS TP. Hồ Chí Minh",
            HCMC_URLS,
            HCMC_SUMMARY_TEXT,
        )

    print("\n✓ Hoàn thành cập nhật tất cả notebooks!")


if __name__ == "__main__":
    try:
        asyncio.run(main())
    except Exception as e:
        print(f"\n✗ Lỗi: {e}")
        print("\nHãy chắc chắn bạn đã đăng nhập trước:")
        print("  notebooklm login")
        sys.exit(1)
