#!/usr/bin/env python3
"""
Daily source updater for NotebookLM notebooks.

Tự động tìm kiếm và thêm thông tin mới nhất về:
1. IKI Village / An Khai Hung → Notebook 1
2. Thị trường BĐS chung cư TP HCM → Notebook 2

Usage:
    python scripts/add_daily_sources.py

Requires NOTEBOOKLM_AUTH_JSON or storage_state.json in ~/.notebooklm/
"""

import asyncio
import subprocess
import sys
from datetime import date

NOTEBOOK_IKI = "fedff7a0-887a-485c-bb52-7f7174c9c429"
NOTEBOOK_BDS = "c12f14d9-2ae4-41d5-bdcc-38843b4d0498"

# --- Sources for IKI Village / An Khai Hung ---
IKI_URLS = [
    # Official project page
    "https://ankhaihung.vn/du-an/iki-vn/",
    # Groundbreaking news (April 2026)
    "https://vir.com.vn/an-khai-hung-launches-iki-village-residential-project-in-ho-chi-minh-city-150942.html",
    "https://vietnamnet.vn/khoi-cong-du-an-iki-village-tai-cua-ngo-phia-dong-tp-hcm-2507810.html",
    "https://thuonggiaonline.vn/an-khai-hung-khoi-cong-du-an-iki-village-tai-khu-dong-tp-ho-chi-minh-post569603.html",
    "https://nhipcaudautu.vn/su-kien-doanh-nghiep/an-khai-hung-khoi-cong-iki-village-he-sinh-thai-an-tru-thinh-vuong-3364886/",
    "https://vccinews.vn/news/63142/an-khai-hung-khoi-cong-iki-village-he-sinh-thai-%E2%80%9Can-tru-%E2%80%93-thinh-vuong%E2%80%9D.html",
    # Strategic partnership (January 2026)
    "https://www.bachy-soletanche.vn/en/strategic-partnership-signing-ceremony-for-iki-village-crafting-enduring-values/",
    # Ring Road 3 connectivity advantage
    "https://cafef.vn/vanh-dai-3-mo-truc-ket-noi-iki-village-dinh-hinh-an-tru-thinh-vuong-188260424170723056.chn",
    "https://vnexpress.net/vanh-dai-3-tp-hcm-tao-loi-the-cho-can-ho-iki-village-5066388.html",
    # Project overview & lifestyle features
    "https://giadinhonline.vn/iki-village-noi-thien-nhien-cham-ngo-binh-yen-o-lai-d211809.html",
    "https://cafeland.vn/du-an/iki-village-du-an-can-ho-tai-tphcm-5359.html",
    "https://saigonsouthresidences.com.vn/iki-village-tong-quan-du-an-can-ho-dang-chu-y/",
]

IKI_TEXT_SUMMARY = f"""# Tóm tắt thông tin IKI Village & An Khai Hung (cập nhật {date.today()})

## Tổng quan dự án IKI Village

**Chủ đầu tư:** An Khải Hưng (An Khai Hung Investment Joint Stock Company)
**Vị trí:** Phường Long Phước, TP. Thủ Đức, TP. Hồ Chí Minh (khu Đông)
**Diện tích:** 5,1 ha
**Quy mô:** 2 tòa tháp, 424 căn hộ
**Đặc điểm:** Mỗi căn hộ có vườn riêng, hướng sông Tắc và kênh Trâu Trâu

## Mốc thời gian quan trọng

- **14/01/2026:** Lễ ký kết hợp tác chiến lược với Bachy Soletanche Vietnam (thi công cọc khoan nhồi)
- **17/04/2026:** Lễ khởi công chính thức dự án IKI Village
- **Quý III/2026:** Dự kiến mở bán chính thức ra thị trường
- **Quý I/2028:** Dự kiến bàn giao căn hộ (kèm nội thất cao cấp gắn tường)

## Lợi thế vị trí

- Nằm trên mặt đường Lò Lu kéo dài, giáp Vành đai 3 TP HCM
- Vành đai 3 dự kiến thông xe vào tháng 6/2026 — kết nối trực tiếp trung tâm TP HCM, sân bay Long Thành, và các cực kinh tế phía Nam
- Có 2 mặt sông (sông Tắc và kênh Trâu Trâu)

## Hệ sinh thái dự án: "An Trú – Thịnh Vượng"

- **Thiết kế cảnh quan:** Belt Collins (quốc tế)
- **Thiết kế Sales Gallery:** MIA Architects
- **Thiết kế tổng thể:** Nagecco
- **Thi công cọc:** Bachy Soletanche Vietnam
- **Quản lý dự án:** Core Asia
- **Vận hành:** CBRE

## Định vị thị trường

Phân khúc cao cấp – wellness living, giá trên 100 triệu đồng/m². Căn hộ có vườn riêng (private garden), theo xu hướng sống xanh gắn với thiên nhiên và chăm sóc sức khỏe.
"""

# --- Sources for HCMC Real Estate Market ---
BDS_URLS = [
    # Q1 2026 market report
    "https://nhipsongnhadat.vn/mxh/gia-chung-cu-tp-hcm-quy-i-2026-du-an-cao-cap-van-neo-rat-cao.html",
    # Q2 2026 outlook
    "https://doanhnghiephoinhap.vn/bat-dong-san-tphcm-quy-ii2026-thi-truong-nin-tho-cho-luc-cau-gia-van-chua-ha-nhiet-132477.html",
    "https://cafef.vn/bds-tphcm-va-vung-phu-can-quy-ii-2026-cung-it-gia-van-neo-cao-188260413091119135.chn",
    # Liquidity tightened by interest rates
    "https://plo.vn/bat-dong-san-nha-o-tphcm-dau-nam-lai-suat-siet-chat-thanh-khoan-post903263.html",
    # Price records
    "https://vietstock.vn/2026/04/gia-chung-cu-ha-noi-tphcm-lap-dinh-moi-nguoi-tre-chat-vat-mua-nha-4220-1434230.htm",
    "https://vnexpress.net/gia-chung-cu-tp-hcm-lap-ky-luc-gan-120-trieu-moi-m2-4871503.html",
    # Price growth per quarter
    "https://nhadautu.vn/gia-can-ho-tphcm-tang-3-sau-moi-quy-d104210.html",
    # Why prices surged
    "https://tienphong.vn/ly-do-gia-can-ho-chung-cu-o-tphcm-tang-vot-nam-2026-post1813376.tpo",
    # Expert forecasts
    "https://cafef.vn/chuyen-gia-du-doan-gia-chung-cu-2026-188260128145910316.chn",
    # Market challenges
    "https://vnexpress.net/ba-nghich-ly-thach-thuc-thi-truong-dia-oc-2026-5042709.html",
    # Market entering selective phase
    "https://danviet.vn/bat-dong-san-tphcm-2026-het-thoi-mua-dau-cung-thang-thi-truong-buoc-vao-giai-doan-chon-loc-d1395524.html",
    # Recovery trend
    "https://plo.vn/thi-truong-bat-dong-san-viet-nam-2026-xu-huong-phuc-hoi-va-nhung-tin-hieu-dang-chu-y-post899311.html",
    # Market shifting to real value
    "https://nhadautu.vn/nam-2026-thi-truong-chuyen-dich-theo-gia-tri-thuc-d104103.html",
]

BDS_TEXT_SUMMARY = f"""# Tóm tắt thị trường bất động sản chung cư TP Hồ Chí Minh (cập nhật {date.today()})

## Giá thị trường (Quý I–II/2026)

- **Giá sơ cấp trung bình:** ~100 triệu đồng/m² (nhiều dự án trung tâm đạt 120–150 triệu/m²)
- **Hơn 43% nguồn cung mới** có giá trên 120 triệu đồng/m²
- Giá căn hộ chung cư tăng trung bình **3% mỗi quý**
- Giá trung bình toàn thị trường TP HCM: ~112 triệu/m² (3,6 tỷ/căn)
- **Kỷ lục mới:** Nhiều dự án khu Đông đã chạm ngưỡng ~120 triệu/m²

## Nguồn cung

- Quý II/2026: dự kiến ~9.500 căn hộ mở bán mới, chủ yếu phân khúc cao cấp
- Năm 2026 tổng cung ước ~10.000 căn; năm 2027 dự kiến vượt 15.000 căn
- Nguồn cung tập trung tại: TP Thủ Đức, Quận 3, Quận 6, một phần Quận 8

## Giao dịch (Quý I/2026)

- Tổng giao dịch BĐS: 139.855 (bằng 92,4% quý trước, bằng 103,9% cùng kỳ)
- Riêng căn hộ + nhà ở riêng lẻ: 30.857 giao dịch (giảm 18,5% so với quý trước)
- Tỷ lệ hấp thụ toàn thị trường: ~40% (sụt do thanh khoản cao cấp chậm)

## Xu hướng Quý II/2026

- **Giá chưa hạ nhiệt** — nguồn cung khan hiếm, chi phí đầu vào cao
- **Thanh khoản suy yếu** — lãi suất thắt chặt, cầu tiêu dùng thận trọng
- **Thị trường phân hóa:** Phân khúc cao cấp chiếm ~2/3 nguồn cung mới
- **Giai đoạn chọn lọc:** Không còn "mua đâu cũng thắng", chỉ dự án tốt có thanh khoản

## Các dự án nổi bật đang triển khai

| Dự án | Vị trí | Phân khúc |
|-------|---------|-----------|
| Masteri Park Place | The Global City (Thủ Đức) | Hạng sang |
| The Regency Phú Mỹ Hưng | Quận 7 | Cao cấp (114 căn) |
| IKI Village | Long Phước, Thủ Đức | Cao cấp (424 căn có vườn) |
| Sunshine Venica | Sala Thủ Thiêm, Q.2 | Cao cấp |

## Nguyên nhân giá tăng vọt

1. Khan hiếm nguồn cung dài hạn
2. Chi phí đất đai, vật liệu xây dựng leo thang
3. Thủ tục pháp lý dự án kéo dài
4. Lạm phát và kỳ vọng thị trường
5. Cơ sở hạ tầng (Vành đai 3, metro) nâng giá khu Đông
"""


def run_cli(args: list[str]) -> tuple[bool, str]:
    """Run notebooklm CLI command and return (success, output)."""
    cmd = [".venv/bin/notebooklm"] + args
    result = subprocess.run(cmd, capture_output=True, text=True)
    output = result.stdout.strip() or result.stderr.strip()
    return result.returncode == 0, output


def check_auth() -> bool:
    ok, output = run_cli(["auth", "check"])
    if not ok:
        print(f"[AUTH ERROR] {output}")
        print()
        print("Vui lòng xác thực trước:")
        print("  1. Chạy: notebooklm login")
        print("  2. Hoặc đặt biến môi trường NOTEBOOKLM_AUTH_JSON")
        return False
    return True


def add_text_source(notebook_id: str, title: str, content: str) -> bool:
    """Add text content as a source using a temp file."""
    import tempfile
    import os
    with tempfile.NamedTemporaryFile(mode="w", suffix=".md", delete=False, encoding="utf-8") as f:
        f.write(content)
        tmp_path = f.name
    try:
        ok, output = run_cli(["source", "add", tmp_path, "--notebook", notebook_id])
        if ok:
            print(f"  [OK] Text source added: {title}")
        else:
            print(f"  [FAIL] Text source: {output}")
        return ok
    finally:
        os.unlink(tmp_path)


def add_urls_to_notebook(notebook_id: str, urls: list[str], label: str) -> None:
    print(f"\n{'='*60}")
    print(f"Notebook: {label}")
    print(f"ID: {notebook_id}")
    print(f"Adding {len(urls)} URL sources...")
    print("="*60)

    success = 0
    for i, url in enumerate(urls, 1):
        ok, output = run_cli(["source", "add", url, "--notebook", notebook_id])
        status = "OK" if ok else "FAIL"
        print(f"  [{status}] ({i}/{len(urls)}) {url[:80]}")
        if not ok:
            print(f"          Error: {output}")
        else:
            success += 1

    print(f"\nResult: {success}/{len(urls)} sources added successfully.")


async def main():
    print("NotebookLM Daily Source Updater")
    print(f"Date: {date.today()}")
    print()

    if not check_auth():
        sys.exit(1)

    # --- Notebook 1: IKI Village / An Khai Hung ---
    add_urls_to_notebook(NOTEBOOK_IKI, IKI_URLS, "IKI Village / An Khai Hung")
    add_text_source(NOTEBOOK_IKI, f"Tóm tắt IKI Village {date.today()}", IKI_TEXT_SUMMARY)

    # --- Notebook 2: HCMC Real Estate Market ---
    add_urls_to_notebook(NOTEBOOK_BDS, BDS_URLS, "BĐS TP Hồ Chí Minh")
    add_text_source(NOTEBOOK_BDS, f"Tóm tắt BĐS TP HCM {date.today()}", BDS_TEXT_SUMMARY)

    print("\n✓ Hoàn thành! Kiểm tra notebook tại https://notebooklm.google.com/")


if __name__ == "__main__":
    asyncio.run(main())
