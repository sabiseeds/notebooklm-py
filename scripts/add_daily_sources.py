#!/usr/bin/env python3
"""
Daily source updater for NotebookLM notebooks.

Adds daily internet research about:
- IKI Village and An Khải Hưng (Notebook 1)
- Ho Chi Minh City apartment real estate market (Notebook 2)

Usage:
    # Ensure auth is set (one of):
    #   export NOTEBOOKLM_AUTH_JSON='{"cookies":[...]}'  # from storage_state.json
    #   or run: notebooklm login
    python scripts/add_daily_sources.py
"""

import asyncio
import sys
from datetime import date

# Notebook IDs
NOTEBOOK_IKI = "fedff7a0-887a-485c-bb52-7f7174c9c429"   # IKI Village + An Khải Hưng
NOTEBOOK_BDS = "c12f14d9-2ae4-41d5-bdcc-38843b4d0498"   # HCMC real estate market

TODAY = date.today().strftime("%d/%m/%Y")

# ── Sources for Notebook 1: IKI Village + An Khải Hưng ───────────────────────
IKI_URLS = [
    "https://ankhaihung.vn/du-an/iki-vn/",
    "https://vietnamnet.vn/khoi-cong-du-an-iki-village-tai-cua-ngo-phia-dong-tp-hcm-2507810.html",
    "https://vnexpress.net/vanh-dai-3-tp-hcm-tao-loi-the-cho-can-ho-iki-village-5066388.html",
    "https://thitruongtaichinhtiente.vn/an-khai-hung-khoi-cong-iki-village-tai-mat-tien-vanh-dai-3-82235.html",
    "https://nhipcaudautu.vn/su-kien-doanh-nghiep/an-khai-hung-khoi-cong-iki-village-he-sinh-thai-an-tru-thinh-vuong-3364886/",
    "https://tuoitre.vn/lan-dau-tien-tp-hcm-co-du-an-bat-dong-san-dua-san-vuon-xanh-vao-100-can-ho-20260417132829381.htm",
    "https://cafef.vn/vanh-dai-3-mo-truc-ket-noi-iki-village-dinh-hinh-an-tru-thinh-vuong-188260424170723056.chn",
    "https://cafeland.vn/du-an/iki-village-du-an-can-ho-tai-tphcm-5359.html",
    "https://nagecco.com/khoi-cong-du-an-iki-village-dau-an-chien-luoc-cua-nagecco.html",
    "https://thuonggiaonline.vn/an-khai-hung-khoi-cong-du-an-iki-village-tai-khu-dong-tp-ho-chi-minh-post569603.html",
    "https://baovanhoa.vn/kinh-te/vanh-dai-3-mo-truc-ket-noi-iki-village-dinh-hinh-an-tru-thinh-vuong-222256.html",
    "https://doanhnghiepkinhtexanh.vn/an-khai-hung-khoi-cong-du-an-iki-village-bo-sung-nguon-cung-can-ho-song-xanh-tai-khu-dong-tphcm-a47167.html",
    "https://giadinhonline.vn/iki-village-noi-thien-nhien-cham-ngo-binh-yen-o-lai-d211809.html",
    "https://baoquocte.vn/chinh-thuc-khoi-cong-du-an-iki-village-383033.html",
    "https://baogialai.com.vn/khoi-cong-iki-village-can-ho-vuon-rieng-mo-loi-song-khac-biet-post584981.html",
    "https://doanhnhansaigon.vn/iki-village-dem-toi-trai-nghiem-song-biet-thu-giua-tang-khong-335831.html",
]

IKI_SUMMARY = f"""TỔNG HỢP THÔNG TIN IKI VILLAGE & AN KHẢI HƯNG — Cập nhật {TODAY}

=== DỰ ÁN IKI VILLAGE ===

Địa điểm: Mặt tiền đường Lò Lu nối dài, phường Long Phước, TP.HCM (Quận 9 cũ / TP Thủ Đức).
Chủ đầu tư: Công ty Cổ phần Đầu tư An Khải Hưng (hoạt động từ 2017).
Quy mô: 5,1 ha, 2 tòa tháp, 424 căn hộ.
Quy mô xây dựng: 30 tầng nổi + 2 tầng hầm, GFA 151.889 m².

Khởi công: 17/4/2026.
Ra mắt thị trường: Quý III/2026.
Bàn giao: Quý I/2028.

Điểm đặc biệt:
- Lần đầu tiên tại TP.HCM, 100% căn hộ có sân vườn riêng (25–40 m²).
- Hơn 90% căn hộ hướng sông (sông Tắc & rạch Trau Trảu).
- Hai mặt tiền giáp sông, kết nối trực tiếp Vành đai 3.
- Triết lý IKIGAI: cân bằng sức khỏe – tài chính – tinh thần.
- Hệ sinh thái sức khỏe trong dự án: oxygen therapy, light therapy.

Vị trí chiến lược:
- Mặt tiền Vành đai 3 (tuyến giao thông chiến lược TP.HCM).
- Kết nối nhanh đến: Trung tâm TP.HCM, sân bay Long Thành, vùng kinh tế trọng điểm phía Nam.

Đơn vị tư vấn:
- Belt Collins: thiết kế cảnh quan.
- MIA Architects: thiết kế Sales Gallery.
- Nagecco: quy hoạch tổng thể.
- Bachy Soletanche: thi công cọc.
- Core Asia: quản lý dự án.
- CBRE: vận hành.

=== CÔNG TY AN KHẢI HƯNG ===

Tên đầy đủ: Công ty Cổ phần Đầu tư An Khải Hưng.
Thành lập: 2017.
Đại diện pháp luật: Ông Huỳnh Trọng Nghĩa.
Trụ sở: L17-11, Tầng 17, Tòa nhà Vincom Center, 72 Lê Thánh Tôn, P. Sài Gòn, TP.HCM.
Website: ankhaihung.vn.
Lĩnh vực: Kinh doanh bất động sản cao cấp định hướng sống xanh.

Định vị thương hiệu: "An Trú – Thịnh Vượng" – phát triển hệ sinh thái sống khỏe mạnh gắn liền với tự nhiên.
"""

# ── Sources for Notebook 2: HCMC Real Estate Market ──────────────────────────
BDS_URLS = [
    "https://nhandan.vn/dau-2026-nhu-cau-tim-kiem-bat-dong-san-thanh-pho-ho-chi-minh-chiem-50-ca-nuoc-post945905.html",
    "https://nhandan.vn/quy-i2026-nguon-cung-can-ho-tang-manh-tai-ha-noi-va-thanh-pho-ho-chi-minh-post954008.html",
    "https://doanhnghiephoinhap.vn/bat-dong-san-tphcm-quy-ii2026-thi-truong-nin-tho-cho-luc-cau-gia-van-chua-ha-nhiet-132477.html",
    "https://nhipsongnhadat.vn/mxh/bung-no-nguon-cung-can-ho-dong-bac-tp-hcm-tu-quy-ii-2026-gia-tren-60-trieu-m2.html",
    "https://tienphong.vn/ly-do-gia-can-ho-chung-cu-o-tphcm-tang-vot-nam-2026-post1813376.tpo",
    "https://nhadautu.vn/gia-can-ho-tphcm-tang-3-sau-moi-quy-d104210.html",
    "https://vnexpress.net/thi-truong-chung-cu-se-ra-sao-nam-2026-4996545.html",
    "https://nhandan.vn/du-bao-nam-2026-bat-dong-san-ha-noi-tang-truong-thanh-pho-ho-chi-minh-hoi-phuc-post927201.html",
    "https://antv.gov.vn/kinh-te-5/can-ho-tp-hcm-khong-ngung-thiet-lap-mat-bang-gia-moi-ky-vong-phuc-hoi-tu-cac-chinh-sach-vi-mo-5112981D7.html",
    "https://laodong.vn/bat-dong-san/du-bao-bat-ngo-ve-thi-truong-chung-cu-ha-noi-va-tphcm-nam-2026-1637234.ldo",
    "https://cafef.vn/chuyen-gia-du-doan-gia-chung-cu-2026-188260128145910316.chn",
    "https://saovietcorp.vn/gia-chung-cu-bat-dong-san-du-kien-tang-manh-trong-nam-2026.html",
]

BDS_SUMMARY = f"""TỔNG HỢP THỊ TRƯỜNG BẤT ĐỘNG SẢN CHUNG CƯ TP HỒ CHÍ MINH — Cập nhật {TODAY}

=== TÌNH HÌNH GIÁ CẢ (Tháng 5/2026) ===

Giá sơ cấp trung bình: ~100 triệu đồng/m².
Giá khu vực trung tâm: 102–150 triệu đồng/m².
Căn hộ cao cấp khu Đông: từ 60 triệu đồng/m².
Hơn 43% nguồn cung mới có giá trên 120 triệu đồng/m².

Xu hướng: Giá tăng ~3% sau mỗi quý trong Q1/2026.
So sánh: Năm 2024–2025, căn hộ 42m² giá 1,5–2 tỷ đồng → năm 2026 tăng lên 3–3,5 tỷ đồng.

=== NGUỒN CUNG ===

Quý I/2026: Nguồn cung căn hộ tăng mạnh tại cả Hà Nội và TP.HCM.
Khu Đông Bắc TP.HCM: Tâm điểm nguồn cung, nhiều dự án mới từ Q2/2026.
Xu hướng: Dự án hướng đến sống xanh, tích hợp sân vườn, gần thiên nhiên.

=== NHU CẦU & THANH KHOẢN ===

TP.HCM chiếm 50% tổng lượng tìm kiếm bất động sản cả nước (đầu 2026).
Chung cư cho thuê tăng 52%, nhà riêng cho thuê tăng 50%.
Quý II/2026: Thị trường "nín thở" – nhu cầu có nhưng giá cao là rào cản.
Nhà đầu tư cầm chừng do biến động lãi suất và vĩ mô.

=== DỰ BÁO ===

Năm 2026: TP.HCM đang trong giai đoạn hồi phục (so với Hà Nội tăng trưởng mạnh hơn).
Giá nhà khó giảm, duy trì mặt bằng cao đến 2026–2027.
Khu vực phía Đông (TP. Thủ Đức, Q7, Nhà Bè) tiếp tục là điểm nóng.
Một số khu vực tăng 15–20% chỉ sau một năm nhờ hạ tầng Vành đai 3 hoàn thiện.

=== CÁC YẾU TỐ TÁC ĐỘNG ===

Tích cực:
- Vành đai 3 TP.HCM đang được đẩy nhanh tiến độ.
- Chính sách vĩ mô hỗ trợ thị trường phục hồi.
- Nhu cầu ở thực cao, đặc biệt phân khúc trung – cao cấp.

Thách thức:
- Giá cao vượt sức mua của đại bộ phận dân số.
- Lãi suất và tín dụng chưa nới lỏng đủ mạnh.
- Nguồn cung phân khúc giá hợp lý (<2 tỷ) rất khan hiếm.
- Chi phí vật liệu xây dựng tăng cao trong bối cảnh đẩy mạnh thi công.
"""


async def add_sources_to_notebook(client, notebook_id: str, urls: list, summary_title: str, summary_text: str):
    """Add URLs and a text summary to a notebook."""
    added = []
    failed = []

    # Add text summary first
    print(f"\n  Thêm tóm tắt văn bản: {summary_title}")
    try:
        src = await client.sources.add_text(notebook_id, summary_title, summary_text)
        print(f"  ✓ Đã thêm tóm tắt (ID: {src.id})")
        added.append(src.id)
    except Exception as e:
        print(f"  ✗ Lỗi thêm tóm tắt: {e}")
        failed.append(("text:" + summary_title, str(e)))

    # Add each URL
    for url in urls:
        print(f"  Thêm URL: {url[:70]}...")
        try:
            src = await client.sources.add_url(notebook_id, url)
            print(f"  ✓ Đã thêm (ID: {src.id})")
            added.append(src.id)
        except Exception as e:
            print(f"  ✗ Lỗi: {e}")
            failed.append((url, str(e)))
        # Small delay to avoid rate limiting
        await asyncio.sleep(1)

    return added, failed


async def main():
    try:
        from notebooklm import NotebookLMClient
    except ImportError:
        print("Lỗi: Chưa cài đặt notebooklm-py.")
        print("Chạy: pip install -e '.[all]'")
        sys.exit(1)

    print(f"=== Cập nhật nguồn NotebookLM — {TODAY} ===\n")

    try:
        client = await NotebookLMClient.from_storage()
    except (FileNotFoundError, ValueError) as e:
        print(f"Lỗi xác thực: {e}")
        print("\nHướng dẫn xác thực:")
        print("  1. Chạy: notebooklm login  (mở trình duyệt đăng nhập Google)")
        print("  2. Hoặc đặt biến môi trường: export NOTEBOOKLM_AUTH_JSON='...'")
        sys.exit(1)

    async with client:
        # ── Notebook 1: IKI Village ─────────────────────────────────────────
        print(f"[Notebook 1] IKI Village & An Khải Hưng (ID: {NOTEBOOK_IKI})")
        added1, failed1 = await add_sources_to_notebook(
            client,
            NOTEBOOK_IKI,
            IKI_URLS,
            f"[{TODAY}] Tổng hợp IKI Village & An Khải Hưng",
            IKI_SUMMARY,
        )
        print(f"\n  Kết quả: {len(added1)} thành công, {len(failed1)} thất bại")

        # ── Notebook 2: HCMC Real Estate Market ────────────────────────────
        print(f"\n[Notebook 2] Thị trường BĐS TP.HCM (ID: {NOTEBOOK_BDS})")
        added2, failed2 = await add_sources_to_notebook(
            client,
            NOTEBOOK_BDS,
            BDS_URLS,
            f"[{TODAY}] Tổng hợp thị trường BĐS chung cư TP.HCM",
            BDS_SUMMARY,
        )
        print(f"\n  Kết quả: {len(added2)} thành công, {len(failed2)} thất bại")

    # Summary
    total_added = len(added1) + len(added2)
    total_failed = len(failed1) + len(failed2)
    print(f"\n=== HOÀN THÀNH: {total_added} nguồn đã thêm, {total_failed} thất bại ===")

    if failed1 or failed2:
        print("\nDanh sách thất bại:")
        for url, err in failed1 + failed2:
            print(f"  - {url[:60]}: {err}")

    sys.exit(0 if total_failed == 0 else 1)


if __name__ == "__main__":
    asyncio.run(main())
