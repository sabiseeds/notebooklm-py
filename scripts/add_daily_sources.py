"""
Thêm thông tin cập nhật hàng ngày về IKI Village, An Khai Hung,
và thị trường BDS TP HCM vào các notebook NotebookLM.

Notebook 1 - IKI Village & An Khai Hung:
  https://notebooklm.google.com/notebook/fedff7a0-887a-485c-bb52-7f7174c9c429

Notebook 2 - BDS TP HCM:
  https://notebooklm.google.com/notebook/c12f14d9-2ae4-41d5-bdcc-38843b4d0498

Yêu cầu: Xác thực qua NOTEBOOKLM_AUTH_JSON hoặc đã chạy `notebooklm login`
"""

import asyncio
from datetime import date

from notebooklm import NotebookLMClient

NOTEBOOK_IKI = "fedff7a0-887a-485c-bb52-7f7174c9c429"
NOTEBOOK_BDS = "c12f14d9-2ae4-41d5-bdcc-38843b4d0498"

TODAY = date.today().strftime("%Y-%m-%d")

# ──────────────────────────────────────────────────────────────────────────────
# Nguồn về IKI Village & An Khai Hung (cập nhật 2026-05-30)
# ──────────────────────────────────────────────────────────────────────────────
IKI_URLS = [
    "https://thitruongtaichinhtiente.vn/an-khai-hung-khoi-cong-iki-village-tai-mat-tien-vanh-dai-3-82235.html",
    "https://thuonggiaonline.vn/an-khai-hung-khoi-cong-du-an-iki-village-tai-khu-dong-tp-ho-chi-minh-post569603.html",
    "https://vietnamnet.vn/khoi-cong-du-an-iki-village-tai-cua-ngo-phia-dong-tp-hcm-2507810.html",
    "https://nhipcaudautu.vn/su-kien-doanh-nghiep/an-khai-hung-khoi-cong-iki-village-he-sinh-thai-an-tru-thinh-vuong-3364886/",
    "https://vnexpress.net/vanh-dai-3-tp-hcm-tao-loi-the-cho-can-ho-iki-village-5066388.html",
    "https://cafeland.vn/du-an/iki-village-du-an-can-ho-tai-tphcm-5359.html",
    "https://cafef.vn/vanh-dai-3-mo-truc-ket-noi-iki-village-dinh-hinh-an-tru-thinh-vuong-188260424170723056.chn",
    "https://vccinews.vn/news/63142/an-khai-hung-khoi-cong-iki-village-he-sinh-thai-an-tru-thinh-vuong.html",
    "https://baovanhoa.vn/kinh-te/vanh-dai-3-mo-truc-ket-noi-iki-village-dinh-hinh-an-tru-thinh-vuong-222256.html",
    "https://doanhnghiepkinhtexanh.vn/an-khai-hung-khoi-cong-du-an-iki-village-bo-sung-nguon-cung-can-ho-song-xanh-tai-khu-dong-tphcm-a47167.html",
]

IKI_TEXT_SUMMARY = f"""[CẬP NHẬT {TODAY}] TÓM TẮT DỰ ÁN IKI VILLAGE - AN KHẢI HƯNG

TỔNG QUAN DỰ ÁN
===============
- Tên dự án: IKI VILLAGE
- Chủ đầu tư: Công ty Cổ phần Đầu tư An Khải Hưng (thành lập 2017)
  Địa chỉ: L17-11, Tầng 17, Vincom Center, 72 Lê Thánh Tôn, phường Sài Gòn, TP.HCM
- Vị trí: Mặt tiền đường Lò Lu kéo dài (nối dài), Phường Long Phước, TP.HCM
  (Cửa ngõ phía Đông – tiếp giáp Vành đai 3)
- Ngày khởi công: 17/04/2026

QUY MÔ & THIẾT KẾ
==================
- Diện tích khu đất: 5,1 hecta
- Quy mô: 2 tòa tháp, tổng cộng 424 căn hộ
- Đặc điểm nổi bật: 100% căn hộ có sân vườn riêng (private garden)
- Mặt tiền: 2 mặt sông (sông Tắc + rạch Trâu Trảu)
- Thiết kế cảnh quan: Belt Collins (công ty thiết kế quốc tế)

TIỆN ÍCH & HỆ SINH THÁI
========================
- Công viên cảnh quan & ven sông: ~1 hecta
- Hệ sinh thái "An Trú – Thịnh Vượng" (wellness ecosystem tích hợp)
- Trung tâm chăm sóc sức khỏe: buồng oxy, liệu pháp ánh sáng, detox
- Lối đi bộ trên cao (elevated walkways)
- Vườn năng lượng, khu sinh hoạt cộng đồng, khu thư giãn ngoài trời

HẠ TẦNG KẾT NỐI
================
- Vành đai 3 TP.HCM: đang giai đoạn hoàn thiện cuối, dự kiến hoàn thành 6/2026
- Kết nối trực tiếp với các trục giao thông trọng điểm khu Đông
- Cách trung tâm TP.HCM ~15km

TIẾN ĐỘ & BÀN GIAO
====================
- Ra mắt thị trường: Quý III/2026
- Bàn giao: Quý I/2028
- Tình trạng hiện tại (5/2026): Đang thi công móng
- Bàn giao hoàn thiện: sân vườn, bếp, vệ sinh, nội thất liền tường cao cấp

PHÁP LÝ
========
- Pháp lý rõ ràng, đầy đủ
- Dự án tuân thủ quy định pháp luật hiện hành
- Đảm bảo tính minh bạch trong quá trình thực hiện và giao dịch

NGUỒN THAM KHẢO
===============
- VietnamNet: https://vietnamnet.vn/khoi-cong-du-an-iki-village-tai-cua-ngo-phia-dong-tp-hcm-2507810.html
- Nhịp Cầu Đầu Tư: https://nhipcaudautu.vn/su-kien-doanh-nghiep/an-khai-hung-khoi-cong-iki-village-he-sinh-thai-an-tru-thinh-vuong-3364886/
- VnExpress: https://vnexpress.net/vanh-dai-3-tp-hcm-tao-loi-the-cho-can-ho-iki-village-5066388.html
- CafeLand: https://cafeland.vn/du-an/iki-village-du-an-can-ho-tai-tphcm-5359.html
- CafeF: https://cafef.vn/vanh-dai-3-mo-truc-ket-noi-iki-village-dinh-hinh-an-tru-thinh-vuong-188260424170723056.chn
"""

# ──────────────────────────────────────────────────────────────────────────────
# Nguồn về thị trường BDS TP HCM (cập nhật 2026-05-30)
# ──────────────────────────────────────────────────────────────────────────────
BDS_URLS = [
    "https://tapchikinhtetaichinh.vn/thi-truong-can-ho-chung-cu-quy-i2026-lech-cung-can-ho-hang-a-ap-dao-153950.html",
    "https://tienphong.vn/ly-do-gia-can-ho-chung-cu-o-tphcm-tang-vot-nam-2026-post1813376.tpo",
    "https://vietstock.vn/2026/03/can-ho-vung-giap-ranh-tp-hcm-dua-tang-gia-4220-1412574.htm",
    "https://tuoitre.vn/nam-2026-nguon-cung-chung-cu-tang-manh-sao-gia-ban-chua-giam-20260324140740796.htm",
    "https://m.nhipcaudautu.vn/bat-dong-san/nguon-cung-bat-dong-san-moi-tai-tphcm-dang-co-dau-hieu-tang-tro-lai-3364294/",
    "https://nhadautu.vn/gia-can-ho-tphcm-tang-3-sau-moi-quy-d104210.html",
    "https://nhipsongnhadat.vn/mxh/bung-no-nguon-cung-can-ho-dong-bac-tp-hcm-tu-quy-ii-2026-gia-tren-60-trieu-m2.html",
    "https://vietbao.vn/thi-truong-can-ho-tai-tp-ho-chi-minh-tiep-tuc-nong-len-589048.html",
]

BDS_TEXT_SUMMARY = f"""[CẬP NHẬT {TODAY}] THỊ TRƯỜNG BẤT ĐỘNG SẢN CHUNG CƯ TP HỒ CHÍ MINH - THÁNG 5/2026

TỔNG QUAN THỊ TRƯỜNG
=====================
Thị trường chung cư TP.HCM tiếp tục duy trì xu hướng tăng giá trong nửa đầu năm 2026, dù tốc độ chậm hơn giai đoạn 2024-2025.

GIÁ BÁN
========
- Giá sơ cấp trung bình toàn TP: ~100 triệu đồng/m²
- Khu vực trung tâm: 120–150 triệu đồng/m²
- Khu Đông (Long Phước, Bình Trưng, Đa Kao): trên 60–75 triệu đồng/m²
- Căn hộ bình dân (< 50tr/m²): chỉ còn ~12% nguồn cung mới
- Căn hộ hạng A (> 110tr/m²): chiếm ~56% nguồn cung sơ cấp

BIẾN ĐỘNG GIÁ (SO SÁNH)
========================
- So với tháng trước (4/2026): giảm nhẹ 0,5%
- So với cùng kỳ năm ngoái (5/2025): tăng 13,2%
- Căn hộ 42m² năm 2024-2025: 1,5–2 tỷ → năm 2026: 3–3,5 tỷ đồng

NGUỒN CUNG
==========
- Quý I/2026: ~1.900 căn mới, tỷ lệ hấp thụ giảm xuống 40%
- Quý II/2026: bùng nổ nguồn cung khu Đông Bắc TP.HCM
- Tổng lượng cần bán: >7.412 căn/ngày trên thị trường thứ cấp
- Giá trung bình thứ cấp: 3,68 tỷ đồng/căn (dao động 2,7–11,9 tỷ)

KHU VỰC GIÁ CAO NHẤT (QUÝ I/2026)
====================================
1. Phường Đa Kao
2. Phường Bình Trưng
3. Phường Long Bình

NGUYÊN NHÂN GIÁ CAO
====================
- Chi phí đầu vào đất tăng vọt
- Vật liệu xây dựng, nhân công tăng
- Lãi vay và chi phí pháp lý kéo dài
- Nguồn cung khan hiếm ở phân khúc bình dân
- Nhu cầu ở thực vẫn cao nhưng khoảng cách với thu nhập là rào cản lớn

XU HƯỚNG & DỰ BÁO
==================
- Giá căn hộ tăng ~3% sau mỗi quý
- Phân khúc hạng sang & hạng A tiếp tục dẫn dắt thị trường
- Khu Đông Bắc TP.HCM hưởng lợi từ hoàn thành Vành đai 3 (6/2026)
- Căn hộ vùng giáp ranh (Bình Dương, Long An) cũng đua tăng giá
- Dự án mới khu Đông Q2/2026: Khải Hoàn Imperial, The Emerald Garden View,
  Bcons NewSky, Setia Edenia, Green Skyline (giá 40–75 tr/m²)

NGUỒN THAM KHẢO
===============
- Tạp chí Kinh tế Tài chính: https://tapchikinhtetaichinh.vn/thi-truong-can-ho-chung-cu-quy-i2026-lech-cung-can-ho-hang-a-ap-dao-153950.html
- Tiền Phong: https://tienphong.vn/ly-do-gia-can-ho-chung-cu-o-tphcm-tang-vot-nam-2026-post1813376.tpo
- Vietstock: https://vietstock.vn/2026/03/can-ho-vung-giap-ranh-tp-hcm-dua-tang-gia-4220-1412574.htm
- Tuổi Trẻ: https://tuoitre.vn/nam-2026-nguon-cung-chung-cu-tang-manh-sao-gia-ban-chua-giam-20260324140740796.htm
- Nhà Đầu Tư: https://nhadautu.vn/gia-can-ho-tphcm-tang-3-sau-moi-quy-d104210.html
"""


async def add_sources_to_notebook(
    client: NotebookLMClient,
    notebook_id: str,
    urls: list[str],
    text_summary: str,
    notebook_name: str,
) -> None:
    """Thêm URLs và text summary vào notebook."""
    print(f"\n{'='*60}")
    print(f"Notebook: {notebook_name} ({notebook_id})")
    print(f"{'='*60}")

    # Thêm text summary trước
    print(f"\n[1/2] Thêm tóm tắt văn bản ({len(text_summary)} ký tự)...")
    try:
        src = await client.sources.add_text(
            notebook_id,
            text_summary,
            title=f"Tóm tắt cập nhật {TODAY} - {notebook_name}",
        )
        print(f"  ✓ Đã thêm text source: {src.id}")
    except Exception as e:
        print(f"  ✗ Lỗi thêm text: {e}")

    # Thêm URLs
    print(f"\n[2/2] Thêm {len(urls)} URLs...")
    success, failed = 0, 0
    for i, url in enumerate(urls, 1):
        try:
            src = await client.sources.add_url(notebook_id, url)
            print(f"  [{i}/{len(urls)}] ✓ {url[:70]}...")
            success += 1
        except Exception as e:
            print(f"  [{i}/{len(urls)}] ✗ {url[:70]}... → {e}")
            failed += 1
        await asyncio.sleep(1.5)  # tránh rate limit

    print(f"\n  Kết quả: {success} thành công, {failed} thất bại")


async def main() -> None:
    print("NotebookLM Daily Source Updater")
    print(f"Ngày cập nhật: {TODAY}")
    print("Đang kết nối...")

    async with await NotebookLMClient.from_storage() as client:
        # Notebook 1: IKI Village & An Khai Hung
        await add_sources_to_notebook(
            client,
            NOTEBOOK_IKI,
            IKI_URLS,
            IKI_TEXT_SUMMARY,
            "IKI Village & An Khải Hưng",
        )

        # Notebook 2: BDS TP HCM
        await add_sources_to_notebook(
            client,
            NOTEBOOK_BDS,
            BDS_URLS,
            BDS_TEXT_SUMMARY,
            "Bất động sản TP HCM",
        )

    print("\n✅ Hoàn thành cập nhật sources!")


if __name__ == "__main__":
    asyncio.run(main())
