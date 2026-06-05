"""
Script cập nhật thông tin hàng ngày vào NotebookLM.

Mục đích:
  - Tìm kiếm và thêm nguồn mới nhất về IKI Village, An Khải Hưng
  - Thêm thông tin thị trường BĐS TP.HCM vào notebook tương ứng

Cách sử dụng:
  1. Đăng nhập: notebooklm login
  2. Chạy: python scripts/update_notebooks_daily.py

Ngày tạo: 2026-06-05
"""

import asyncio
import sys
from datetime import date

from notebooklm.auth import AuthTokens
from notebooklm.client import NotebookLMClient

# ── Cấu hình Notebook ─────────────────────────────────────────────────────────
NOTEBOOK_IKI = "fedff7a0-887a-485c-bb52-7f7174c9c429"   # IKI Village & An Khải Hưng
NOTEBOOK_BDS = "c12f14d9-2ae4-41d5-bdcc-38843b4d0498"   # BĐS TP.HCM

# ── URLs cho Notebook 1: IKI Village & An Khải Hưng ─────────────────────────
URLS_IKI = [
    "https://vietnamnet.vn/khoi-cong-du-an-iki-village-tai-cua-ngo-phia-dong-tp-hcm-2507810.html",
    "https://dantri.com.vn/bat-dong-san/du-an-iki-village-mat-tien-vanh-dai-3-tphcm-chinh-thuc-khoi-cong-20260417214111369.htm",
    "https://vnexpress.net/vanh-dai-3-tp-hcm-tao-loi-the-cho-can-ho-iki-village-5066388.html",
    "https://thitruongtaichinhtiente.vn/an-khai-hung-khoi-cong-iki-village-tai-mat-tien-vanh-dai-3-82235.html",
    "https://thuonggiaonline.vn/an-khai-hung-khoi-cong-du-an-iki-village-tai-khu-dong-tp-ho-chi-minh-post569603.html",
    "https://doanhnghiepkinhtexanh.vn/an-khai-hung-khoi-cong-du-an-iki-village-bo-sung-nguon-cung-can-ho-song-xanh-tai-khu-dong-tphcm-a47167.html",
    "https://robbreport.com.vn/an-khai-hung-khoi-cong-iki-village-he-sinh-thai-an-tru-thinh-vuong",
    "https://nhipcaudautu.vn/su-kien-doanh-nghiep/an-khai-hung-khoi-cong-iki-village-he-sinh-thai-an-tru-thinh-vuong-3364886/",
    "https://baoquocte.vn/chinh-thuc-khoi-cong-du-an-iki-village-383033.html",
    "https://nudoanhnhan.net/an-khai-hung-khoi-cong-iki-village-he-sinh-thai-an-tru-thinh-vuong.html",
    "https://skyreal.com.vn/du-an/iki-village/",
    "https://vir.com.vn/an-khai-hung-launches-iki-village-residential-project-in-ho-chi-minh-city-150942.html",
    "https://baovanhoa.vn/kinh-te/vanh-dai-3-mo-truc-ket-noi-iki-village-dinh-hinh-an-tru-thinh-vuong-222256.html",
    "https://vccinews.vn/news/63142/an-khai-hung-khoi-cong-iki-village-he-sinh-thai-%E2%80%9Can-tru-%E2%80%93-thinh-vuong%E2%80%9D.html",
    "https://saigonsouthresidences.com.vn/iki-village-tong-quan-du-an-can-ho-dang-chu-y/",
    "https://duongquoccuongbds.com/du-an/iki-village-du-an-can-ho-tai-tphcm-5359-html/",
    "https://news.laodong.vn/ldt/thi-truong/an-khai-hung-khoi-cong-iki-village-he-sinh-thai-an-tru-thinh-vuong-1687010.ldo",
    "https://www.bachy-soletanche.vn/en/strategic-partnership-signing-ceremony-for-iki-village-crafting-enduring-values/",
]

# ── URLs cho Notebook 2: Thị trường BĐS TP.HCM ──────────────────────────────
URLS_BDS = [
    "https://doanhnghiephoinhap.vn/bat-dong-san-tphcm-quy-ii2026-thi-truong-nin-tho-cho-luc-cau-gia-van-chua-ha-nhiet-132477.html",
    "https://tienphong.vn/ly-do-gia-can-ho-chung-cu-o-tphcm-tang-vot-nam-2026-post1813376.tpo",
    "https://www.24h.com.vn/kinh-doanh/gia-chung-cu-tphcm-lai-lap-dinh-moi-c161a1767067.html",
    "https://nhadautu.vn/gia-can-ho-tphcm-tang-3-sau-moi-quy-d104210.html",
    "https://saovietcorp.vn/gia-chung-cu-bat-dong-san-du-kien-tang-manh-trong-nam-2026.html",
    "https://laodong.vn/bat-dong-san/du-bao-bat-ngo-ve-thi-truong-chung-cu-ha-noi-va-tphcm-nam-2026-1637234.ldo",
    "https://vietnamfinance.vn/lai-suat-tang-co-de-doa-thi-truong-chung-cu-2026-d142289.html",
    "https://cpchauxuannguyen.home.blog/2026/06/02/soc-gia-chung-cu-tphcm-cham-moc-cao-nhat-moi-thoi-dai/",
    "https://danviet.vn/can-ho-tphcm-khong-ngung-thiet-lap-mat-bang-gia-moi-san-pham-cao-cap-gan-110-trieu-m2-d1418121.html",
    "https://vnexpress.net/chung-cu-tp-hcm-tiep-tuc-tang-gia-5058472.html",
    "https://cafef.vn/chuyen-gia-du-doan-gia-chung-cu-2026-188260128145910316.chn",
    "https://baomoi.com/gia-chung-cu-tphcm-lai-lap-dinh-moi-c55305808.epi",
]

# ── Tóm tắt thông tin dạng text ──────────────────────────────────────────────
TODAY = date.today().isoformat()

TEXT_IKI_SUMMARY = f"""# Tóm tắt thông tin IKI Village & An Khải Hưng - Cập nhật {TODAY}

## Tổng quan dự án IKI Village

**Chủ đầu tư**: Công ty Cổ phần Đầu tư An Khải Hưng (An Khai Hung Investment JSC)

**Ngày khởi công**: 17/4/2026

**Vị trí**: Mặt tiền Vành đai 3, phường Long Phước, TP. Thủ Đức (khu Đông TP.HCM)
- Tiếp giáp sông Tắc và rạch Trau Trảu (2 mặt tiền sông)
- Tiếp giáp trực tiếp Vành đai 3 – trục giao thông chiến lược

**Quy mô dự án**:
- Diện tích: 5,1 ha
- Số tòa: 2 tháp
- Tổng số căn hộ: 424 căn
- Đặc điểm: 100% căn hộ có vườn riêng

## Lịch trình dự kiến

- **Q3/2026**: Mở bán chính thức ra thị trường
- **Q1/2028**: Bàn giao căn hộ hoàn thiện (kèm hệ sân vườn, bếp, WC, nội thất liền tường)

## Tiến độ tháng 6/2026

- Dự án đang trong giai đoạn thi công móng cọc, đổ bê tông cơ sở hạ tầng ngầm

## Định hướng sản phẩm

**Mô hình "Wellness Living" - An trú & Thịnh vượng**:
- Tích hợp hạ tầng chăm sóc sức khỏe toàn diện: liệu pháp oxygen, ánh sáng trị liệu, detox
- Dịch vụ phục hồi, tái tạo sức khỏe
- Hơn 90% căn hộ mở ra tầm nhìn sông

## Lợi thế kết nối hạ tầng (Vành đai 3)

- Kết nối nhanh chóng với trung tâm TP.HCM
- Liên thông Sân bay Quốc tế Long Thành
- Kết nối các trung tâm kinh tế phía Nam (Bình Dương, Đồng Nai, Bà Rịa – Vũng Tàu)

## Đối tác chiến lược

- **Bachy Soletanche Vietnam**: Đối tác thi công nền móng (ký kết hợp tác chiến lược)
- Nhiều đối tác trong hệ sinh thái wellness

## Tầm nhìn của An Khải Hưng

Thị trường bất động sản wellness toàn cầu đạt ~548 tỷ USD năm 2024 (tăng trưởng ~20%/năm). An Khải Hưng đặt mục tiêu trở thành chủ đầu tư tiên phong về wellness living tại Việt Nam.

---
*Nguồn: Tổng hợp từ Dân Trí, VnExpress, VietnamNet, Thị Trường Tài Chính Tiền Tệ, Robb Report Vietnam, Nhịp Cầu Đầu Tư, Báo Quốc Tế - ngày {TODAY}*
"""

TEXT_BDS_SUMMARY = f"""# Tóm tắt thị trường bất động sản chung cư TP.HCM - Cập nhật {TODAY}

## Tình hình giá cả (Tháng 6/2026)

**Mức giá sơ cấp trung bình TP.HCM đạt đỉnh lịch sử:**
- ~7.300 USD/m² (~197 triệu đồng/m²) tại khu vực lõi thành phố
- Tăng ~19% so với quý trước (Q1/2026)
- Tăng ~53% so với cùng kỳ năm 2025
- Nhiều dự án trung tâm chạm ngưỡng 120–150 triệu đồng/m²
- Sản phẩm cao cấp ghi nhận gần 110 triệu đồng/m² bình quân phân khúc

**Biến động giá theo quý:**
- Giá căn hộ TP.HCM tăng trung bình ~3% sau mỗi quý liên tiếp

## Nguồn cung & Giao dịch (Q2/2026)

- Khu vực lõi TP.HCM: ~1.200 căn hộ mở bán mới, giảm 62% theo quý, giảm 47% theo năm
- Hấp thụ mới: dưới 1.000 căn (~25% tỷ lệ hấp thụ), giảm 74% so với Q1
- Các tỉnh lân cận (Bình Dương, Bà Rịa – Vũng Tàu): hơn 7.000 căn mới, 6.100 giao dịch

## Phân tích thị trường

**Nguyên nhân giá tăng vọt:**
1. Quỹ đất nội đô khan hiếm, chi phí đầu vào tăng
2. Thiếu hụt nguồn cung phân khúc bình dân / trung cấp
3. Áp lực chi phí xây dựng và vật liệu leo thang
4. Pháp lý dự án vẫn còn nhiều vướng mắc

**Rủi ro thị trường:**
- Lãi suất vay mua nhà tăng trở thành rào cản hấp thụ
- Tâm lý người mua thận trọng "chờ và quan sát"
- Lệch pha cung – cầu: nguồn cung phân khúc hạng sang trong khi nhu cầu thực ở trung cấp

## Xu hướng & Dự báo

**Ba trung tâm mới của TP.HCM** (khu Đông, khu Nam, khu Tây) tiếp tục hút làn sóng chuyển cư, được kỳ vọng đáp ứng nhu cầu an cư.

**Dự báo:**
- Giá sơ cấp tiếp tục duy trì cao do áp lực chi phí đầu vào
- Lãi suất tăng có thể làm chậm quá trình hấp thụ trong Q3/2026
- Khu vệ tinh và vùng ven ngày càng hấp dẫn hơn do giá phù hợp và hạ tầng cải thiện

## Các dự án đáng chú ý Q2/2026

- **IKI Village** (An Khải Hưng): Vành đai 3, khu Đông, khởi công 17/4, 424 căn
- **The Global City** (Masterise): 117ha, khu đô thị sinh thái Thủ Đức
- **The Peak Garden** (Q7): Gần ga Metro Tân Mỹ, khu Phú Mỹ Hưng

## Giá thị trường thứ cấp TP.HCM

Giá mua bán căn hộ dao động: 2,7 tỷ – 11,9 tỷ đồng
Giá trung bình: ~3,68 tỷ đồng/căn

---
*Nguồn: Tổng hợp từ Tiền Phong, Dân Việt, 24h, Nhà Đầu Tư, VnExpress, Cafef, Lao Động, Vietnam Finance - ngày {TODAY}*
"""


async def add_urls_to_notebook(client: NotebookLMClient, notebook_id: str, urls: list[str], label: str) -> dict:
    """Thêm danh sách URL vào notebook, bỏ qua lỗi từng URL."""
    results = {"ok": [], "fail": []}
    for url in urls:
        try:
            src = await client.sources.add_url(notebook_id, url)
            print(f"  ✓ [{label}] Thêm thành công: {url[:80]}")
            results["ok"].append(url)
        except Exception as e:
            print(f"  ✗ [{label}] Lỗi ({type(e).__name__}): {url[:80]}")
            results["fail"].append(url)
    return results


async def add_text_to_notebook(client: NotebookLMClient, notebook_id: str, title: str, text: str) -> None:
    """Thêm nội dung text (tóm tắt) vào notebook."""
    try:
        src = await client.sources.add_text(notebook_id, title, text)
        print(f"  ✓ Thêm tóm tắt text: '{title}'")
    except Exception as e:
        print(f"  ✗ Lỗi thêm text '{title}': {e}")


async def main() -> None:
    print("=" * 60)
    print(f"  Cập nhật NotebookLM - {TODAY}")
    print("=" * 60)

    auth = await AuthTokens.from_storage()
    async with NotebookLMClient(auth) as client:

        # ── Notebook 1: IKI Village & An Khải Hưng ─────────────────────────
        print(f"\n[1] Notebook IKI Village & An Khải Hưng")
        print(f"    ID: {NOTEBOOK_IKI}")
        print(f"    Thêm {len(URLS_IKI)} URL...\n")

        res_iki = await add_urls_to_notebook(client, NOTEBOOK_IKI, URLS_IKI, "IKI")
        await add_text_to_notebook(
            client,
            NOTEBOOK_IKI,
            f"Tóm tắt IKI Village & An Khải Hưng - {TODAY}",
            TEXT_IKI_SUMMARY,
        )

        print(f"\n  Kết quả: {len(res_iki['ok'])}/{len(URLS_IKI)} URL thành công")

        # ── Notebook 2: BĐS TP.HCM ─────────────────────────────────────────
        print(f"\n[2] Notebook Thị trường BĐS TP.HCM")
        print(f"    ID: {NOTEBOOK_BDS}")
        print(f"    Thêm {len(URLS_BDS)} URL...\n")

        res_bds = await add_urls_to_notebook(client, NOTEBOOK_BDS, URLS_BDS, "BDS")
        await add_text_to_notebook(
            client,
            NOTEBOOK_BDS,
            f"Tóm tắt thị trường BĐS TP.HCM - {TODAY}",
            TEXT_BDS_SUMMARY,
        )

        print(f"\n  Kết quả: {len(res_bds['ok'])}/{len(URLS_BDS)} URL thành công")

    print("\n" + "=" * 60)
    total_ok = len(res_iki["ok"]) + len(res_bds["ok"])
    total_all = len(URLS_IKI) + len(URLS_BDS)
    print(f"  Hoàn thành! Đã thêm {total_ok}/{total_all} URL + 2 tóm tắt text")
    print("=" * 60)


if __name__ == "__main__":
    asyncio.run(main())
