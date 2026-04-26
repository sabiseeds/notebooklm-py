#!/usr/bin/env python3
"""
Cập nhật hàng ngày thông tin về IKI Village, An Khải Hưng và BĐS TP.HCM
vào 2 NotebookLM notebooks.

Notebook 1 - IKI Village / An Khải Hưng:
  https://notebooklm.google.com/notebook/fedff7a0-887a-485c-bb52-7f7174c9c429

Notebook 2 - Bất động sản TP.HCM:
  https://notebooklm.google.com/notebook/c12f14d9-2ae4-41d5-bdcc-38843b4d0498

Sử dụng:
  1. Xác thực trước: notebooklm login
  2. Chạy script: python scripts/update_notebooks_daily.py
  3. Hoặc thêm vào cron: 0 8 * * * cd /path/to/notebooklm-py && python scripts/update_notebooks_daily.py
"""

import asyncio
import sys
from datetime import date

from notebooklm import NotebookLMClient

# IDs của 2 notebooks
NOTEBOOK_IKI = "fedff7a0-887a-485c-bb52-7f7174c9c429"
NOTEBOOK_BDS = "c12f14d9-2ae4-41d5-bdcc-38843b4d0498"

# ── Nguồn cho Notebook 1: IKI Village / An Khải Hưng ─────────────────────────
# Cập nhật ngày: 2026-04-26
IKI_URLS = [
    # Trang chủ dự án (nguồn chính thức)
    "https://ankhaihung.vn/du-an/iki-vn/",
    # Khởi công dự án - tin tức chính
    "https://vietnamnet.vn/khoi-cong-du-an-iki-village-tai-cua-ngo-phia-dong-tp-hcm-2507810.html",
    "https://nhipcaudautu.vn/su-kien-doanh-nghiep/an-khai-hung-khoi-cong-iki-village-he-sinh-thai-an-tru-thinh-vuong-3364886/",
    "https://vir.com.vn/an-khai-hung-launches-iki-village-residential-project-in-ho-chi-minh-city-150942.html",
    # Vành đai 3 và lợi thế vị trí
    "https://vnexpress.net/vanh-dai-3-tp-hcm-tao-loi-the-cho-can-ho-iki-village-5066388.html",
    "https://cafef.vn/vanh-dai-3-mo-truc-ket-noi-iki-village-dinh-hinh-an-tru-thinh-vuong-188260424170723056.chn",
    # Thêm góc độ phân tích
    "https://thuonggiaonline.vn/an-khai-hung-khoi-cong-du-an-iki-village-tai-khu-dong-tp-ho-chi-minh-post569603.html",
    "https://doanhnghiepkinhtexanh.vn/an-khai-hung-khoi-cong-du-an-iki-village-bo-sung-nguon-cung-can-ho-song-xanh-tai-khu-dong-tphcm-a47167.html",
    "https://giadinhonline.vn/iki-village-noi-thien-nhien-cham-ngo-binh-yen-o-lai-d211809.html",
    "https://news.laodong.vn/ldt/thi-truong/an-khai-hung-khoi-cong-iki-village-he-sinh-thai-an-tru-thinh-vuong-1687010.ldo",
]

# ── Nguồn cho Notebook 2: Bất động sản TP.HCM ────────────────────────────────
# Cập nhật ngày: 2026-04-26
BDS_URLS = [
    # Tổng quan thị trường Q1/2026
    "https://nhandan.vn/quy-i2026-nguon-cung-can-ho-tang-manh-tai-ha-noi-va-thanh-pho-ho-chi-minh-post954008.html",
    "https://tapchikinhtetaichinh.vn/thi-truong-can-ho-chung-cu-quy-i2026-lech-cung-can-ho-hang-a-ap-dao-153950.html",
    "https://thoibaonganhang.vn/bat-dong-san-quy-i2026-chung-cu-dan-song-dat-nen-tram-lang-180898.html",
    "https://24hmoney.vn/news/thi-truong-bat-dong-san-quy-i-2026-gia-nha-lap-dinh-nhung-thanh-khoan-cham-lai-c3a2771117.html",
    # Dự báo và xu hướng 2026
    "https://nhandan.vn/nam-2026-du-bao-nguon-cung-moi-tiep-tuc-tang-o-ha-noi-va-thanh-pho-ho-chi-minh-post936081.html",
    "https://tapchikinhtetaichinh.vn/sap-co-30-du-an-chung-cu-mo-ban-gia-co-noi-cham-200-trieu-dongm2-153729.html",
    "https://saovietcorp.vn/gia-chung-cu-bat-dong-san-du-kien-tang-manh-trong-nam-2026.html",
    # Cầu & tìm kiếm BĐS TP.HCM
    "https://www.doanhnhanthuonghieu.vn/2026/02/dau-nam-2026-nhu-cau-tim-kiem-bat-dong-san.html",
    # Các dự án đang mở bán
    "https://www.infocanho.com/cac-du-an-can-ho-chung-cu-moi-tai-tphcm-dang-mo-ban.html",
    # Phân khúc thị trường TP.HCM
    "https://ttbc-hcm.gov.vn/da-dang-phan-khuc-thi-truong-nha-o-tai-thanh-pho-ho-chi-minh-1021138.html",
]


async def add_urls_to_notebook(
    client: NotebookLMClient,
    notebook_id: str,
    urls: list[str],
    notebook_name: str,
) -> tuple[int, int]:
    """Thêm danh sách URLs vào notebook. Trả về (thành_công, thất_bại)."""
    success = 0
    failed = 0

    print(f"\n{'=' * 60}")
    print(f"Notebook: {notebook_name}")
    print(f"ID: {notebook_id}")
    print(f"Số URL cần thêm: {len(urls)}")
    print("=" * 60)

    for i, url in enumerate(urls, 1):
        print(f"\n[{i}/{len(urls)}] Đang thêm: {url[:80]}...")
        try:
            source = await client.sources.add_url(notebook_id, url)
            print(f"  ✓ Đã thêm: {source.title or '(đang xử lý)'} [ID: {source.id[:8]}...]")
            success += 1
        except Exception as e:
            err = str(e)
            if "already exists" in err.lower() or "duplicate" in err.lower():
                print("  ↷ Đã có sẵn, bỏ qua")
                success += 1
            else:
                print(f"  ✗ Lỗi: {err}")
                failed += 1

    return success, failed


async def main() -> None:
    today = date.today().isoformat()
    print(f"NotebookLM Daily Update — {today}")
    print("Đang kết nối...")

    try:
        async with await NotebookLMClient.from_storage() as client:
            total_ok = 0
            total_fail = 0

            # Notebook 1: IKI Village / An Khải Hưng
            ok, fail = await add_urls_to_notebook(
                client,
                NOTEBOOK_IKI,
                IKI_URLS,
                "IKI Village & An Khải Hưng",
            )
            total_ok += ok
            total_fail += fail

            # Notebook 2: Bất động sản TP.HCM
            ok, fail = await add_urls_to_notebook(
                client,
                NOTEBOOK_BDS,
                BDS_URLS,
                "Bất động sản TP Hồ Chí Minh",
            )
            total_ok += ok
            total_fail += fail

            print(f"\n{'=' * 60}")
            print(f"Hoàn thành: {total_ok} thành công / {total_fail} thất bại")
            print("=" * 60)

            if total_fail > 0:
                sys.exit(1)

    except FileNotFoundError:
        print(
            "\nLỗi: Chưa xác thực. Vui lòng chạy: notebooklm login",
            file=sys.stderr,
        )
        sys.exit(1)
    except Exception as e:
        print(f"\nLỗi không mong đợi: {e}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    asyncio.run(main())
