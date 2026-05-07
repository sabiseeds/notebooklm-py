"""
Script thêm nguồn tin tức mới nhất vào hai NotebookLM notebooks.

Notebook 1 - IKI Village & An Khải Hưng:
  fedff7a0-887a-485c-bb52-7f7174c9c429

Notebook 2 - Bất động sản TP.HCM:
  c12f14d9-2ae4-41d5-bdcc-38843b4d0498

Chạy: python3 add_sources_daily.py
Yêu cầu: đã đăng nhập bằng `notebooklm login`
"""

import asyncio
import sys

from notebooklm.client import NotebookLMClient

# ── Notebook IDs ───────────────────────────────────────────────────────────────
NOTEBOOK_IKI = "fedff7a0-887a-485c-bb52-7f7174c9c429"
NOTEBOOK_BDS = "c12f14d9-2ae4-41d5-bdcc-38843b4d0498"

# ── Nguồn cho Notebook 1: IKI Village & An Khải Hưng ─────────────────────────
SOURCES_IKI = [
    # Trang chủ dự án
    "https://ankhaihung.vn/du-an/iki-vn/",
    # VnExpress – Vành đai 3 tạo lợi thế
    "https://vnexpress.net/vanh-dai-3-tp-hcm-tao-loi-the-cho-can-ho-iki-village-5066388.html",
    # VietnamNet – Khởi công
    "https://vietnamnet.vn/khoi-cong-du-an-iki-village-tai-cua-ngo-phia-dong-tp-hcm-2507810.html",
    # Thương gia Online – Khởi công khu Đông
    "https://thuonggiaonline.vn/an-khai-hung-khoi-cong-du-an-iki-village-tai-khu-dong-tp-ho-chi-minh-post569603.html",
    # Nhịp cầu Đầu tư – Hệ sinh thái An Trú
    "https://nhipcaudautu.vn/su-kien-doanh-nghiep/an-khai-hung-khoi-cong-iki-village-he-sinh-thai-an-tru-thinh-vuong-3364886/",
    # VIR (Vietnam Investment Review) – English
    "https://vir.com.vn/an-khai-hung-launches-iki-village-residential-project-in-ho-chi-minh-city-150942.html",
    # Doanh nghiệp Kinh tế Xanh – Nguồn cung căn hộ sống xanh
    "https://doanhnghiepkinhtexanh.vn/an-khai-hung-khoi-cong-du-an-iki-village-bo-sung-nguon-cung-can-ho-song-xanh-tai-khu-dong-tphcm-a47167.html",
    # Bảo Văn Hóa – Vành đai 3 mở trục kết nối
    "https://baovanhoa.vn/kinh-te/vanh-dai-3-mo-truc-ket-noi-iki-village-dinh-hinh-an-tru-thinh-vuong-222256.html",
    # CafeLand – Tổng quan dự án
    "https://cafeland.vn/du-an/iki-village-du-an-can-ho-tai-tphcm-5359.html",
    # Robb Report VN – Hệ sinh thái an trú
    "https://robbreport.com.vn/an-khai-hung-khoi-cong-iki-village-he-sinh-thai-an-tru-thinh-vuong",
    # Skyreal – Pháp lý, bàn giao, ưu đãi
    "https://skyreal.com.vn/du-an/iki-village/",
    # Nữ Doanh nhân – An Trú Thịnh Vượng
    "https://nudoanhnhan.net/an-khai-hung-khoi-cong-iki-village-he-sinh-thai-an-tru-thinh-vuong.html",
]

# Nội dung tóm tắt text cho Notebook 1
SUMMARY_IKI = """# Tóm tắt IKI Village & An Khải Hưng – Cập nhật tháng 5/2026

## Về chủ đầu tư An Khải Hưng
An Khải Hưng (CTCP Đầu tư An Khải Hưng) là chủ đầu tư dự án IKI Village tại khu Đông TP.HCM.

## Thông tin dự án IKI Village
- **Vị trí**: Mặt tiền Vành đai 3, phường Long Phước, TP.HCM
- **Quy mô**: 5,1 ha, 2 tòa tháp, tổng cộng 424 căn hộ
- **Điểm nổi bật**: 100% căn hộ có vườn riêng (25–40 m²) – tiên phong tại TP.HCM
- **Tầm nhìn**: Hơn 90% căn hộ hướng sông
- **Hai mặt tiền sông**: Sông Tắc và kênh Trâu Trâu
- **Kết nối**: Trực tiếp Vành đai 3 → trung tâm TP.HCM, sân bay Long Thành, các khu kinh tế phía Nam

## Timeline
- **Khởi công**: 17/4/2026
- **Dự kiến mở bán**: Q3/2026
- **Bàn giao**: Q1/2028 (hoàn thiện full nội thất cao cấp)

## Tiện ích đặc trưng
- Wellness center tích hợp: buồng oxy, liệu pháp ánh sáng, detox
- Hệ sinh thái "An Trú – Thịnh Vượng"
- Sống xanh theo xu hướng Wellness Living toàn cầu

## Phân tích vị thế
Vành đai 3 TP.HCM dự kiến thông xe sẽ tạo cú hích lớn cho giá trị bất động sản
khu Long Phước. IKI Village hưởng lợi trực tiếp nhờ mặt tiền đường huyết mạch này.

*Cập nhật: 07/05/2026*
"""

# ── Nguồn cho Notebook 2: Bất động sản TP.HCM ────────────────────────────────
SOURCES_BDS = [
    # Tạp chí Kinh tế Tài chính – Q1/2026 lệch cung
    "https://tapchikinhtetaichinh.vn/thi-truong-can-ho-chung-cu-quy-i2026-lech-cung-can-ho-hang-a-ap-dao-153950.html",
    # Nhân Dân – Q1/2026 nguồn cung tăng mạnh
    "https://nhandan.vn/quy-i2026-nguon-cung-can-ho-tang-manh-tai-ha-noi-va-thanh-pho-ho-chi-minh-post954008.html",
    # Nhân Dân – Dự báo 2026 nguồn cung mới
    "https://nhandan.vn/nam-2026-du-bao-nguon-cung-moi-tiep-tuc-tang-o-ha-noi-va-thanh-pho-ho-chi-minh-post936081.html",
    # Tiền Phong – Lý do giá căn hộ tăng vọt
    "https://tienphong.vn/ly-do-gia-can-ho-chung-cu-o-tphcm-tang-vot-nam-2026-post1813376.tpo",
    # CafeF – Giá cao khu trung tâm 278 triệu/m²
    "https://cafef.vn/tphcm-gia-can-ho-van-rat-cao-khu-vuc-trung-tam-len-toi-278-trieu-dong-m-188260424064516877.chn",
    # VnEconomy – 102 triệu/m² phục hồi tích cực
    "https://vneconomy.vn/tphcm-gia-can-ho-tai-trung-tam-dat-102-trieum2-nhieu-tin-hieu-phuc-hoi-tich-cuc.htm",
    # Pháp Luật TP.HCM – Tiền sử dụng đất Nghị định 50
    "https://plo.vn/tien-su-dung-dat-moi-de-nang-gia-can-ho-so-cap-bat-tang-post904935.html",
    # Saigon Biz – Điểm sáng chu kỳ tái định hình
    "https://saigonbiz.com/vn/thi-truong-can-ho-tp-hcm-diem-sang-trong-chu-ky-tai-dinh-hinh/",
    # Toàn cảnh BĐS – Nguồn cung dịch về đô thị vệ tinh
    "https://toancanhbatdongsan.com.vn/nguon-cung-can-ho-tphcm-dich-chuyen-ve-cac-do-thi-ve-tinh-a3995",
    # Dân Việt – Phân hóa trung tâm vs vùng ven
    "https://thegioitiepthi.danviet.vn/thi-truong-can-ho-tphcm-co-su-phan-hoa-manh-giua-trung-tam-va-vung-ven-d1423743.html",
    # Sao Viet Corp – Giá chung cư dự kiến tăng mạnh 2026
    "https://saovietcorp.vn/gia-chung-cu-bat-dong-san-du-kien-tang-manh-trong-nam-2026.html",
    # Doanh nhân Thương hiệu – Nhu cầu tìm kiếm đầu 2026
    "https://www.doanhnhanthuonghieu.vn/2026/02/dau-nam-2026-nhu-cau-tim-kiem-bat-dong-san.html",
    # Báo mới – Nguồn cung bùng nổ đầu 2026
    "https://baomoi.com/bat-dong-san-tp-hcm-dau-2026-nguon-cung-bung-no-c54975876.epi",
    # ANTV – Không ngừng thiết lập mặt bằng giá mới
    "https://antv.gov.vn/kinh-te-5/can-ho-tp-hcm-khong-ngung-thiet-lap-mat-bang-gia-moi-ky-vong-phuc-hoi-tu-cac-chinh-sach-vi-mo-5112981D7.html",
    # Infocanho – Các dự án đang mở bán 2026
    "https://www.infocanho.com/cac-du-an-can-ho-chung-cu-moi-tai-tphcm-dang-mo-ban.html",
]

# Nội dung tóm tắt text cho Notebook 2
SUMMARY_BDS = """# Tóm tắt Thị trường Bất động sản Chung cư TP.HCM – Cập nhật tháng 5/2026

## Nguồn cung Q1/2026
- ~3.700 căn hộ mở bán mới, tăng 86% so với cùng kỳ
- Lượng tiêu thụ đạt ~4.800 căn, tăng 70% theo năm
- Khu Đông chiếm 85% nguồn cung sơ cấp
- Dự báo cả năm 2026: 27.000–32.000 căn hộ mới

## Giá bán
- Căn hộ cao cấp khu trung tâm: 102–278 triệu đồng/m²
- Giá sơ cấp tăng 3% sau mỗi đợt mở bán
- Giá căn hộ hạng A chạm ngưỡng 109 triệu đồng/m²
- Giá trung bình toàn TP.HCM: ~3,6 tỷ/căn

## Nguyên nhân tăng giá
1. **Nghị định 50/2026** (hiệu lực 31/1/2026): Tiền sử dụng đất tính sát giá thị trường
2. **Vật liệu xây dựng** tăng 2–20% (vật liệu xanh tăng 12–20%, cát tăng 5–15%)
3. **Nguồn cung khan hiếm** phân khúc vừa túi tiền
4. **Chi phí đầu vào cao**: Quỹ đất, thủ tục pháp lý, lãi vay

## Phân hóa thị trường
- **Trung tâm vs vùng ven**: Lệch pha rõ rệt về giá và thanh khoản
- **Căn hộ hạng A/sang** chiếm tỷ trọng giao dịch lớn nhất
- **Nhà thấp tầng** bùng nổ trong khi chung cư khan hiếm nguồn cung
- Nguồn cung dịch dần về các đô thị vệ tinh (Bình Dương, Đồng Nai)

## Tín hiệu tích cực
- Nhu cầu tìm kiếm BĐS TP.HCM đầu 2026 chiếm 50% cả nước
- Thị trường hướng tới minh bạch hơn
- Kỳ vọng phục hồi từ các chính sách vĩ mô hỗ trợ

*Cập nhật: 07/05/2026*
"""


async def add_sources_to_notebook(
    client: NotebookLMClient, notebook_id: str, urls: list[str], summary: str, label: str
) -> None:
    print(f"\n{'='*60}")
    print(f"  Notebook: {label}")
    print(f"  ID: {notebook_id}")
    print(f"{'='*60}")

    # 1. Thêm text summary trước
    import datetime
    print(f"\n[TEXT] Thêm tóm tắt nội dung...")
    try:
        source = await client.sources.add_text(
            notebook_id,
            f"Tóm tắt tổng hợp – {label} ({datetime.date.today()})",
            summary,
        )
        print(f"  ✓ Đã thêm text summary: {source.id[:12]}...")
    except Exception as e:
        print(f"  ✗ Lỗi thêm text: {e}")

    await asyncio.sleep(2)

    # 2. Thêm từng URL
    ok = 0
    fail = 0
    for i, url in enumerate(urls, 1):
        print(f"\n[URL {i:02d}/{len(urls)}] {url[:80]}...")
        try:
            source = await client.sources.add_url(notebook_id, url)
            print(f"  ✓ Thêm thành công: {source.id[:12]}...")
            ok += 1
        except Exception as e:
            print(f"  ✗ Lỗi: {e}")
            fail += 1
        # Tránh rate limiting
        await asyncio.sleep(3)

    print(f"\n  Kết quả: {ok} thành công, {fail} thất bại")


async def main() -> None:
    print("NotebookLM Source Updater – 07/05/2026")
    print("Đang kết nối...")

    try:
        async with await NotebookLMClient.from_storage() as client:
            # Notebook 1: IKI Village & An Khải Hưng
            await add_sources_to_notebook(
                client,
                NOTEBOOK_IKI,
                SOURCES_IKI,
                SUMMARY_IKI,
                "IKI Village & An Khải Hưng",
            )

            # Chờ giữa hai notebooks
            print("\nChờ 5 giây trước notebook tiếp theo...")
            await asyncio.sleep(5)

            # Notebook 2: Bất động sản TP.HCM
            await add_sources_to_notebook(
                client,
                NOTEBOOK_BDS,
                SOURCES_BDS,
                SUMMARY_BDS,
                "Bất động sản TP.HCM",
            )

        print("\n✓ Hoàn thành!")

    except FileNotFoundError:
        print("\n✗ Chưa đăng nhập. Chạy lệnh sau rồi thử lại:")
        print("    notebooklm login")
        sys.exit(1)
    except Exception as e:
        print(f"\n✗ Lỗi: {e}")
        raise


if __name__ == "__main__":
    asyncio.run(main())
