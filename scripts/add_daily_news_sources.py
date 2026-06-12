#!/usr/bin/env python3
"""
Script thêm tin tức mới nhất về IKI Village, An Khai Hung
và thị trường bất động sản TP HCM vào các NotebookLM notebooks.

Notebooks:
  1. IKI Village / An Khai Hung: fedff7a0-887a-485c-bb52-7f7174c9c429
  2. Bất động sản TP HCM:        c12f14d9-2ae4-41d5-bdcc-38843b4d0498

Yêu cầu xác thực:
  - Chạy `notebooklm login` trước, HOẶC
  - Set env var: export NOTEBOOKLM_AUTH_JSON='<nội dung storage_state.json>'

Cách dùng:
  python scripts/add_daily_news_sources.py
  python scripts/add_daily_news_sources.py --dry-run   # Chỉ hiển thị URLs, không thêm
"""

import argparse
import asyncio
import sys
from datetime import date

from notebooklm.client import NotebookLMClient

TODAY = date.today().strftime("%Y-%m-%d")

NOTEBOOK_IKI = "fedff7a0-887a-485c-bb52-7f7174c9c429"
NOTEBOOK_BDS = "c12f14d9-2ae4-41d5-bdcc-38843b4d0498"

# ─────────────────────────────────────────────────────────
# URLs về IKI Village và An Khai Hung (cập nhật 2026-06-12)
# ─────────────────────────────────────────────────────────
IKI_VILLAGE_URLS = [
    "https://dantri.com.vn/bat-dong-san/du-an-iki-village-mat-tien-vanh-dai-3-tphcm-chinh-thuc-khoi-cong-20260417214111369.htm",
    "https://vietnamnet.vn/khoi-cong-du-an-iki-village-tai-cua-ngo-phia-dong-tp-hcm-2507810.html",
    "https://vnexpress.net/vanh-dai-3-tp-hcm-tao-loi-the-cho-can-ho-iki-village-5066388.html",
    "https://thuonggiaonline.vn/an-khai-hung-khoi-cong-du-an-iki-village-tai-khu-dong-tp-ho-chi-minh-post569603.html",
    "https://thitruongtaichinhtiente.vn/an-khai-hung-khoi-cong-iki-village-tai-mat-tien-vanh-dai-3-82235.html",
    "https://nhipcaudautu.vn/su-kien-doanh-nghiep/an-khai-hung-khoi-cong-iki-village-he-sinh-thai-an-tru-thinh-vuong-3364886/",
    "https://doanhnghiepkinhtexanh.vn/an-khai-hung-khoi-cong-du-an-iki-village-bo-sung-nguon-cung-can-ho-song-xanh-tai-khu-dong-tphcm-a47167.html",
    "https://cafeland.vn/du-an/iki-village-du-an-can-ho-tai-tphcm-5359.html",
    "https://vir.com.vn/an-khai-hung-launches-iki-village-residential-project-in-ho-chi-minh-city-150942.html",
    "https://robbreport.com.vn/an-khai-hung-khoi-cong-iki-village-he-sinh-thai-an-tru-thinh-vuong",
    "https://vccinews.vn/news/63142/an-khai-hung-khoi-cong-iki-village-he-sinh-thai-%E2%80%9Can-tru-%E2%80%93-thinh-vuong%E2%80%9D.html",
]

# Tóm tắt nội dung IKI Village làm text source
IKI_SUMMARY_TEXT = f"""# Tóm tắt: IKI Village – An Khải Hưng (cập nhật {TODAY})

## Thông tin dự án
- **Chủ đầu tư**: An Khải Hưng (An Khai Hung)
- **Tên dự án**: IKI Village
- **Vị trí**: Mặt tiền Vành đai 3, phường Long Phước, khu Đông TP.HCM
- **Quy mô**: ~5,1 ha, 2 tòa tháp, 424 căn hộ
- **Khởi công**: 17/4/2026
- **Mở bán dự kiến**: Quý III/2026
- **Bàn giao**: Quý I/2028

## Điểm nổi bật
- Mặt tiền kép sông Tắc và rạch Trau Trảu
- Mô hình "wellness living" – căn hộ tích hợp sân vườn riêng 100%
- Cảnh quan công viên ven sông ~1 ha, thiết kế bởi Belt Collins (quốc tế)
- Tiện ích sức khỏe: liệu pháp oxy, ánh sáng, phục hồi chức năng
- Kết nối Vành đai 3 → Sân bay Long Thành, trung tâm TP.HCM

## Phân khúc & định vị
- Phân khúc cao cấp, "villa trên không"
- Xu hướng bất động sản "wellness" đang nổi tại khu Đông TP.HCM
- Cạnh tranh trực tiếp với các dự án xanh dọc Vành đai 3

## Nguồn tham khảo chính
- Dân trí, VnExpress, Vietnamnet, Cafeland, VIR, Nhịp cầu đầu tư
"""

# ─────────────────────────────────────────────────────────
# URLs về thị trường BĐS chung cư TP HCM (cập nhật 2026-06-12)
# ─────────────────────────────────────────────────────────
BDS_HCMC_URLS = [
    "https://doanhnghiephoinhap.vn/bat-dong-san-tphcm-quy-ii2026-thi-truong-nin-tho-cho-luc-cau-gia-van-chua-ha-nhiet-132477.html",
    "https://nhipsongnhadat.vn/mxh/bung-no-nguon-cung-can-ho-dong-bac-tp-hcm-tu-quy-ii-2026-gia-tren-60-trieu-m2.html",
    "https://vietnamfinance.vn/thi-truong-chung-cu-quy-ii-cung-tang-gia-co-xu-huong-di-ngang-d144779.html",
    "https://tapchikinhtetaichinh.vn/thi-truong-can-ho-chung-cu-quy-i2026-lech-cung-can-ho-hang-a-ap-dao-153950.html",
    "https://nhandan.vn/tai-can-bang-thi-truong-can-ho-thanh-pho-ho-chi-minh-post968042.html",
    "https://tienphong.vn/ly-do-gia-can-ho-chung-cu-o-tphcm-tang-vot-nam-2026-post1813376.tpo",
    "https://nhadautu.vn/gia-can-ho-tphcm-tang-3-sau-moi-quy-d104210.html",
    "https://vneconomy.vn/thi-truong-bat-dong-san-2026-ha-noi-on-dinh-tphcm-tang-toc.htm",
    "https://thoibaotaichinhvietnam.vn/thi-truong-bat-dong-san-2026-mo-cua-chu-ky-moi-nhung-sang-loc-manh-193248.html",
    "https://nhipsongkinhdoanh.vn/thi-truong-bat-dong-san-tp--ho-chi-minh-co-cau-phan-khuc-can-ho-thay-doi-da-dang-hon-27784.htm",
    "https://laodong.vn/bat-dong-san/du-bao-bat-ngo-ve-thi-truong-chung-cu-ha-noi-va-tphcm-nam-2026-1637234.ldo",
]

# Tóm tắt nội dung BĐS TP HCM làm text source
BDS_SUMMARY_TEXT = f"""# Tóm tắt: Thị trường BĐS chung cư TP HCM – Quý II/2026 (cập nhật {TODAY})

## Tổng quan
Thị trường căn hộ TP.HCM quý II/2026 đang trong giai đoạn "nín thở" chờ lực cầu thực sự, trong khi nguồn cung tiếp tục tăng và giá chưa hạ nhiệt.

## Giá cả
- Giá sơ cấp trung bình: ~100 triệu đồng/m²
- Khu trung tâm: 120–150 triệu đồng/m²
- Khu Đông Bắc TP.HCM (Thủ Đức, Nhơn Trạch): >60 triệu đồng/m²
- Tăng trung bình 3% mỗi quý kể từ đầu năm 2026
- 43%+ nguồn cung mới có giá >120 triệu/m²

## Nguồn cung Quý II/2026
- Bùng nổ nguồn cung tại khu vực Đông Bắc TP.HCM từ Q2/2026
- Toàn thị trường: nguồn cung tăng gần gấp đôi so với 2025
- 60% nguồn cung đến từ khu Đông (TP Thủ Đức và lân cận)
- Phân khúc hạng A (cao cấp) chiếm ưu thế áp đảo

## Xu hướng thị trường
- Cung tăng, giá đi ngang hoặc tăng nhẹ
- Tâm lý "phòng thủ" của người mua còn cao
- Nhà đầu tư phía Bắc đổ vốn vào TP.HCM sau sáp nhập
- Nhu cầu ở thực vẫn là trụ cột chính
- Giá vật liệu xây dựng tăng tạo áp lực giữ giá cao

## Yếu tố ảnh hưởng
- Chính sách hỗ trợ pháp lý cho dự án mới
- Vành đai 3 và các trục hạ tầng kích thích khu Đông
- Lãi suất vay mua BĐS có xu hướng tăng nhẹ
- Sau sáp nhập hành chính, kỳ vọng thị trường mở rộng

## Dự báo
- Thị trường tiếp tục phân hóa: vùng ven dễ tiếp cận, trung tâm vẫn cao
- Chu kỳ mới mở ra với sàng lọc mạnh về chủ đầu tư và sản phẩm
- TP.HCM dự báo "bứt phá" trong khi Hà Nội ổn định

## Nguồn tham khảo
- VietnamFinance, Nhân dân, Tiền Phong, VnEconomy, Thời báo Tài chính VN
- Nhịp sống nhà đất, Tạp chí kinh tế tài chính, Nhà đầu tư
"""


async def add_sources_to_notebook(client, notebook_id, urls, text_title, text_content, dry_run):
    """Thêm URLs và text summary vào notebook."""
    notebook_label = notebook_id[:8] + "..."

    print(f"\n{'='*60}")
    print(f"Notebook: {notebook_label}")
    print(f"{'='*60}")

    # Thêm text summary trước
    print(f"\n[TEXT] Thêm tóm tắt: {text_title}")
    if not dry_run:
        try:
            src = await client.sources.add_text(notebook_id, text_title, text_content)
            print(f"  ✓ Đã thêm text source: {src.id}")
        except Exception as e:
            print(f"  ✗ Lỗi thêm text: {e}")
    else:
        print("  [DRY-RUN] Bỏ qua")

    # Thêm từng URL
    added, failed = 0, 0
    for url in urls:
        short = url[:80] + "..." if len(url) > 80 else url
        print(f"\n[URL] {short}")
        if not dry_run:
            try:
                src = await client.sources.add_url(notebook_id, url)
                print(f"  ✓ Source ID: {src.id}")
                added += 1
            except Exception as e:
                print(f"  ✗ Lỗi: {e}")
                failed += 1
        else:
            print("  [DRY-RUN] Bỏ qua")

    if not dry_run:
        print(f"\nKết quả: {added} thành công, {failed} thất bại")

    return added, failed


async def main(dry_run: bool = False):
    if dry_run:
        print("=== CHẾ ĐỘ DRY-RUN: Chỉ hiển thị URLs, không gửi lên NotebookLM ===\n")

    if dry_run:
        # Dry-run không cần auth – chỉ in danh sách
        await add_sources_to_notebook(
            None,
            NOTEBOOK_IKI,
            IKI_VILLAGE_URLS,
            f"Tóm tắt IKI Village & An Khai Hung – {TODAY}",
            IKI_SUMMARY_TEXT,
            dry_run=True,
        )
        await add_sources_to_notebook(
            None,
            NOTEBOOK_BDS,
            BDS_HCMC_URLS,
            f"Tóm tắt BĐS chung cư TP HCM Q2/2026 – {TODAY}",
            BDS_SUMMARY_TEXT,
            dry_run=True,
        )
        total_urls = len(IKI_VILLAGE_URLS) + len(BDS_HCMC_URLS)
        print(f"\n[DRY-RUN] Sẵn sàng thêm {total_urls} URLs + 2 text summaries vào 2 notebooks.")
        return

    try:
        client_ctx = await NotebookLMClient.from_storage()
    except Exception as e:
        print(f"\n❌ Lỗi xác thực: {e}")
        print("\n📋 Hướng dẫn xác thực:")
        print("  1. Chạy lệnh: notebooklm login")
        print("  2. Hoặc set: export NOTEBOOKLM_AUTH_JSON='<nội dung storage_state.json>'")
        print("\n  storage_state.json thường ở: ~/.notebooklm/storage_state.json")
        sys.exit(1)

    async with client_ctx as client:
        total_added = 0

        # Notebook 1: IKI Village / An Khai Hung
        added, _ = await add_sources_to_notebook(
            client,
            NOTEBOOK_IKI,
            IKI_VILLAGE_URLS,
            f"Tóm tắt IKI Village & An Khai Hung – {TODAY}",
            IKI_SUMMARY_TEXT,
            dry_run=False,
        )
        total_added += added

        # Notebook 2: Bất động sản TP HCM
        added, _ = await add_sources_to_notebook(
            client,
            NOTEBOOK_BDS,
            BDS_HCMC_URLS,
            f"Tóm tắt BĐS chung cư TP HCM Q2/2026 – {TODAY}",
            BDS_SUMMARY_TEXT,
            dry_run=False,
        )
        total_added += added

        print(f"\n✅ Hoàn thành! Tổng cộng {total_added} URLs đã thêm vào 2 notebooks.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Thêm tin tức BĐS vào NotebookLM")
    parser.add_argument("--dry-run", action="store_true", help="Chỉ hiển thị, không thêm")
    args = parser.parse_args()
    asyncio.run(main(dry_run=args.dry_run))
