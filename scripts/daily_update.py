#!/usr/bin/env python3
"""
Cập nhật hàng ngày: Tìm kiếm và thêm sources vào NotebookLM.

Notebooks:
  1. IKI Village & An Khải Hưng : fedff7a0-887a-485c-bb52-7f7174c9c429
  2. BĐS TP HCM                 : c12f14d9-2ae4-41d5-bdcc-38843b4d0498

Cách chạy:
  python scripts/daily_update.py

Yêu cầu: đã chạy `notebooklm login` trước.
"""

import asyncio
import sys
from datetime import date

from notebooklm import NotebookLMClient

NOTEBOOK_IKI = "fedff7a0-887a-485c-bb52-7f7174c9c429"
NOTEBOOK_HCM = "c12f14d9-2ae4-41d5-bdcc-38843b4d0498"

# ------------------------------------------------------------------
# Nguồn IKI Village & An Khải Hưng (cập nhật tháng 4/2026)
# ------------------------------------------------------------------
IKI_URLS = [
    "https://ankhaihung.vn/du-an/iki-vn/",
    "https://vnexpress.net/vanh-dai-3-tp-hcm-tao-loi-the-cho-can-ho-iki-village-5066388.html",
    "https://cafef.vn/vanh-dai-3-mo-truc-ket-noi-iki-village-dinh-hinh-an-tru-thinh-vuong-188260424170723056.chn",
    "https://nhipcaudautu.vn/su-kien-doanh-nghiep/an-khai-hung-khoi-cong-iki-village-he-sinh-thai-an-tru-thinh-vuong-3364886/",
    "https://vietnamnet.vn/khoi-cong-du-an-iki-village-tai-cua-ngo-phia-dong-tp-hcm-2507810.html",
    "https://thuonggiaonline.vn/an-khai-hung-khoi-cong-du-an-iki-village-tai-khu-dong-tp-ho-chi-minh-post569603.html",
    "https://doanhnhansaigon.vn/iki-village-dem-toi-trai-nghiem-song-biet-thu-giua-tang-khong-335831.html",
    "https://doanhnghiepkinhtexanh.vn/an-khai-hung-khoi-cong-du-an-iki-village-bo-sung-nguon-cung-can-ho-song-xanh-tai-khu-dong-tphcm-a47167.html",
    "https://cafeland.vn/du-an/iki-village-du-an-can-ho-tai-tphcm-5359.html",
    "https://baovanhoa.vn/kinh-te/vanh-dai-3-mo-truc-ket-noi-iki-village-dinh-hinh-an-tru-thinh-vuong-222256.html",
]

IKI_TEXT_SUMMARY = f"""# Tổng hợp thông tin IKI Village & An Khải Hưng – Cập nhật {date.today()}

## Về dự án IKI Village

**Chủ đầu tư:** Công ty Cổ phần Đầu tư An Khải Hưng
**Vị trí:** Phường Long Phước, TP Thủ Đức (cửa ngõ phía Đông TP.HCM), mặt tiền Vành đai 3
**Quy mô:** 5,1 ha – 2 tòa tháp – 424 căn hộ (limited collection)
**Tiến độ:** Khởi công tháng 4/2026 | Mở bán dự kiến Q3/2026 | Bàn giao Q1/2028

## Điểm nổi bật

- 100% căn hộ có không gian sân vườn riêng – "biệt thự giữa tầng không"
- Hơn 90% căn hộ view sông Tắc và kênh Trâu Trảu
- Định vị "Wellness Real Estate": tích hợp dịch vụ chăm sóc sức khỏe (buồng oxy, liệu pháp ánh sáng, detox)
- Kết nối trực tiếp Vành đai 3 → trung tâm TP.HCM, sân bay Long Thành, các KKT phía Nam

## Về An Khải Hưng

- Chủ đầu tư uy tín khu vực TP.HCM, tập trung phân khúc cao cấp – wellness
- IKI Village là dự án flagship 2026, bổ sung nguồn cung sống xanh tại khu Đông

## Nguồn tham khảo

- Website chủ đầu tư: https://ankhaihung.vn/du-an/iki-vn/
- VnExpress: Vành đai 3 tạo lợi thế cho IKI Village
- CafeF: IKI Village định hình "An trú – Thịnh vượng"
- VietnamNet: Khởi công IKI Village cửa ngõ phía Đông TP.HCM
"""

# ------------------------------------------------------------------
# Nguồn BĐS chung cư TP HCM (cập nhật tháng 4/2026)
# ------------------------------------------------------------------
HCM_URLS = [
    "https://tapchikinhtetaichinh.vn/thi-truong-can-ho-chung-cu-quy-i2026-lech-cung-can-ho-hang-a-ap-dao-153950.html",
    "https://nhandan.vn/dau-2026-nhu-cau-tim-kiem-bat-dong-san-thanh-pho-ho-chi-minh-chiem-50-ca-nuoc-post945905.html",
    "https://cafef.vn/tphcm-gia-can-ho-van-rat-cao-khu-vuc-trung-tam-len-toi-278-trieu-dong-m-188260424064516877.chn",
    "https://vov.vn/kinh-te/thi-truong-bds-quy-i2026-gia-chung-cu-van-cao-du-thanh-khoan-sut-giam-post1286708.vov",
    "https://nhadautu.vn/gia-can-ho-tphcm-tang-3-sau-moi-quy-d104210.html",
    "https://plo.vn/tien-su-dung-dat-moi-de-nang-gia-can-ho-so-cap-bat-tang-post904935.html",
    "https://nhipsongnhadat.vn/mxh/gia-chung-cu-tp-hcm-quy-i-2026-du-an-cao-cap-van-neo-rat-cao.html",
    "https://vnexpress.net/chung-cu-tp-hcm-tiep-tuc-tang-gia-5058472.html",
    "https://thanhnien.vn/vi-sao-gia-chung-cu-mo-ban-moi-tiep-tuc-tang-185260425090019639.htm",
    "https://saovietcorp.vn/gia-chung-cu-bat-dong-san-du-kien-tang-manh-trong-nam-2026.html",
]

HCM_TEXT_SUMMARY = f"""# Thị trường bất động sản chung cư TP Hồ Chí Minh – Cập nhật {date.today()}

## Tổng quan Quý I/2026

**Giá trung bình sơ cấp:** ~112 triệu đồng/m²
**Khu vực trung tâm:** lên tới 278 triệu đồng/m²
**Tăng trưởng giá:** +11% so cùng kỳ 2025; +3% mỗi quý

## Nguồn cung & Thanh khoản

- Nguồn cung sơ cấp: ~4.300 căn, giảm 65% so quý trước, giảm 23% so cùng kỳ 2025
- Thanh khoản sụt giảm 36% nhưng giá vẫn tăng 3-5%
- Căn hộ hạng A và hạng sang chiếm tỷ trọng giao dịch lớn nhất (lệch cung)
- Nhu cầu tìm kiếm BĐS TP.HCM chiếm 50% cả nước (đầu 2026)

## Nguyên nhân tăng giá

- Nghị định 50/2026 về tiền sử dụng đất áp sát thị trường
- Quyết định 11/2026 của UBND TP.HCM đưa giá đất theo thị trường
- Chi phí đất tăng → chủ đầu tư phân bổ trực tiếp vào giá bán

## Phân khúc cho thuê

- Phòng trọ cho thuê: tăng trưởng tìm kiếm +130%
- Chung cư cho thuê: +52%
- Nhà riêng cho thuê: +50%

## Nguồn tham khảo

- Tạp chí Kinh tế Tài chính: Quý I/2026 lệch cung căn hộ hạng A
- Nhân Dân: Nhu cầu BĐS TP.HCM chiếm 50% cả nước
- CafeF: Giá căn hộ trung tâm lên 278 triệu/m²
- VOV: Thị trường BĐS Quý I/2026 giá cao, thanh khoản giảm
- PLO: Tiền sử dụng đất mới đẩy giá căn hộ sơ cấp tăng
- VnExpress: Chung cư TP HCM tiếp tục tăng giá
- Thanh Niên: Vì sao giá chung cư mở bán mới tiếp tục tăng
"""


async def add_sources(client: NotebookLMClient, notebook_id: str, urls: list[str], text: str, text_title: str) -> None:
    print(f"\n{'='*60}")
    print(f"Notebook: {notebook_id}")
    print(f"{'='*60}")

    print(f"\n[1/2] Thêm tóm tắt văn bản: '{text_title}'")
    try:
        result = await client.sources.add_text(notebook_id, text, title=text_title)
        print(f"  ✓ Đã thêm: {result.title if hasattr(result, 'title') else 'OK'}")
    except Exception as e:
        print(f"  ✗ Lỗi thêm text: {e}")

    print(f"\n[2/2] Thêm {len(urls)} URL sources:")
    for i, url in enumerate(urls, 1):
        try:
            result = await client.sources.add_url(notebook_id, url)
            title = result.title if hasattr(result, "title") else url[:60]
            print(f"  [{i}/{len(urls)}] ✓ {title}")
        except Exception as e:
            print(f"  [{i}/{len(urls)}] ✗ {url[:60]}... → {e}")
        await asyncio.sleep(2)  # tránh rate limit


async def main() -> None:
    print(f"NotebookLM Daily Update – {date.today()}")
    print("Kết nối với NotebookLM...")

    try:
        async with await NotebookLMClient.from_storage() as client:
            # Notebook 1: IKI Village & An Khải Hưng
            await add_sources(
                client,
                NOTEBOOK_IKI,
                IKI_URLS,
                IKI_TEXT_SUMMARY,
                f"Tổng hợp IKI Village & An Khải Hưng – {date.today()}",
            )

            # Notebook 2: BĐS TP HCM
            await add_sources(
                client,
                NOTEBOOK_HCM,
                HCM_URLS,
                HCM_TEXT_SUMMARY,
                f"Thị trường BĐS chung cư TP.HCM – {date.today()}",
            )

    except Exception as e:
        print(f"\nLỗi kết nối: {e}")
        print("\nHãy chạy: notebooklm login")
        sys.exit(1)

    print("\n✓ Hoàn thành! Các sources đã được thêm vào cả 2 notebooks.")


if __name__ == "__main__":
    asyncio.run(main())
