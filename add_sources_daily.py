"""
Script tự động thêm nguồn tin tức mới nhất vào 2 NotebookLM notebooks.

Cách dùng:
    1. Đăng nhập: notebooklm login
    2. Chạy: python add_sources_daily.py

Ngày cập nhật: 2026-05-08
"""

import asyncio
import sys
from datetime import date

from notebooklm.client import NotebookLMClient

# Notebook IDs từ URL notebooklm.google.com/notebook/<ID>
NOTEBOOK_IKI = "fedff7a0-887a-485c-bb52-7f7174c9c429"
NOTEBOOK_BDS = "c12f14d9-2ae4-41d5-bdcc-38843b4d0498"

TODAY = date.today().isoformat()

# --- Nguồn cho Notebook 1: IKI Village & An Khải Hưng ---
IKI_URLS = [
    "https://dantri.com.vn/bat-dong-san/du-an-iki-village-mat-tien-vanh-dai-3-tphcm-chinh-thuc-khoi-cong-20260417214111369.htm",
    "https://vnexpress.net/vanh-dai-3-tp-hcm-tao-loi-the-cho-can-ho-iki-village-5066388.html",
    "https://nhipcaudautu.vn/su-kien-doanh-nghiep/an-khai-hung-khoi-cong-iki-village-he-sinh-thai-an-tru-thinh-vuong-3364886/",
    "https://vietnamnet.vn/khoi-cong-du-an-iki-village-tai-cua-ngo-phia-dong-tp-hcm-2507810.html",
    "https://thuonggiaonline.vn/an-khai-hung-khoi-cong-du-an-iki-village-tai-khu-dong-tp-ho-chi-minh-post569603.html",
    "https://taichinh.kinhtechungkhoan.vn/dau-tu-an-khai-hung-chi-hon-100-ty-dong-xoa-no-trai-phieu-202889.html",
    "https://baovanhoa.vn/kinh-te/vanh-dai-3-mo-truc-ket-noi-iki-village-dinh-hinh-an-tru-thinh-vuong-222256.html",
    "https://ankhaihung.vn/du-an/iki-vn/",
]

# Tóm tắt văn bản về IKI Village & An Khải Hưng (cập nhật 2026-05-08)
IKI_TEXT_SUMMARY = f"""# Cập nhật IKI Village & An Khải Hưng - {TODAY}

## Tổng Quan Dự Án IKI Village

IKI Village là dự án căn hộ cao cấp do Công ty Cổ phần Đầu tư An Khải Hưng phát triển.
Dự án tọa lạc tại đường Lò Lu nối dài, phường Long Phước, TP.HCM, mặt tiền Vành đai 3.

### Quy mô:
- Diện tích đất: 5,1 ha
- 2 tòa tháp + 22 căn biệt thự song lập
- Tổng cộng 424 căn hộ (bộ sưu tập giới hạn)
- Đặc điểm nổi bật: 100% căn hộ có sân vườn riêng tư

### Vị trí:
- Hai mặt giáp sông Tắc và rạch Trau Trảu
- Kết nối trực tiếp Vành đai 3 (nút giao Gò Công)
- Gần sân bay Long Thành và trung tâm TP.HCM

### Tiến độ:
- Khởi công: ngày 17/4/2026
- Dự kiến ra mắt thị trường: Quý III/2026
- Dự kiến bàn giao: Quý I/2028 (bàn giao hoàn thiện kèm sân vườn, bếp, phòng tắm, nội thất gắn tường)

### Các đơn vị tư vấn:
- Belt Collins (thiết kế cảnh quan)
- MIA Architects (thiết kế Sales Gallery)
- Nagecco (thiết kế tổng thể)
- Bachy Soletanche (thi công cọc)
- Core Asia (quản lý dự án)
- CBRE (vận hành)

## Về An Khải Hưng

- Tên đầy đủ: Công ty Cổ phần Đầu tư An Khải Hưng
- Lĩnh vực: Phát triển bất động sản cao cấp
- Triết lý: "An trú – Thịnh vượng"

### Tình hình tài chính:
- Trước đây chậm thanh toán trái phiếu AKHCH2123001 (phát hành 180 tỷ đồng)
- Đã chi hơn 100 tỷ đồng để xoá nợ trái phiếu (hoàn tất)
- Tổng thanh toán: 91,79 tỷ đồng gốc + 6,9 tỷ đồng lãi

### Hoạt động xã hội:
- Tại lễ khởi công IKI Village (17/4/2026), trao tặng 1 tỷ đồng cho Living Heritage Foundation

## Nguồn tham khảo (cập nhật {TODAY}):
- https://dantri.com.vn/bat-dong-san/du-an-iki-village-mat-tien-vanh-dai-3-tphcm-chinh-thuc-khoi-cong-20260417214111369.htm
- https://vnexpress.net/vanh-dai-3-tp-hcm-tao-loi-the-cho-can-ho-iki-village-5066388.html
- https://nhipcaudautu.vn/su-kien-doanh-nghiep/an-khai-hung-khoi-cong-iki-village-he-sinh-thai-an-tru-thinh-vuong-3364886/
- https://vietnamnet.vn/khoi-cong-du-an-iki-village-tai-cua-ngo-phia-dong-tp-hcm-2507810.html
"""

# --- Nguồn cho Notebook 2: Bất động sản TP HCM ---
BDS_URLS = [
    "https://tapchikinhtetaichinh.vn/thi-truong-can-ho-chung-cu-quy-i2026-lech-cung-can-ho-hang-a-ap-dao-153950.html",
    "https://nhandan.vn/quy-i2026-nguon-cung-can-ho-tang-manh-tai-ha-noi-va-thanh-pho-ho-chi-minh-post954008.html",
    "https://doanhnghiephoinhap.vn/bat-dong-san-tphcm-quy-ii2026-thi-truong-nin-tho-cho-luc-cau-gia-van-chua-ha-nhiet-132477.html",
    "https://tienphong.vn/ly-do-gia-can-ho-chung-cu-o-tphcm-tang-vot-nam-2026-post1813376.tpo",
    "https://vnexpress.net/gia-can-ho-tp-hcm-trung-binh-112-trieu-dong-moi-m2-5069668.html",
    "https://nhipsongnhadat.vn/mxh/bung-no-nguon-cung-can-ho-dong-bac-tp-hcm-tu-quy-ii-2026-gia-tren-60-trieu-m2.html",
    "https://tienphong.vn/chenh-lech-gia-30-50-giua-trung-tam-va-khu-dong-bac-tphcm-co-hoi-cho-can-ho-duoi-3-ty-gan-ha-tang-trong-diem-post1836242.tpo",
    "https://antv.gov.vn/kinh-te-5/can-ho-tp-hcm-khong-ngung-thiet-lap-mat-bang-gia-moi-ky-vong-phuc-hoi-tu-cac-chinh-sach-vi-mo-5112981D7.html",
]

# Tóm tắt văn bản về thị trường bất động sản TP HCM
BDS_TEXT_SUMMARY = f"""# Cập nhật Thị Trường Bất Động Sản TP Hồ Chí Minh - {TODAY}

## Tình Hình Chung Quý I & II/2026

### Mức giá căn hộ TP HCM (tháng 5/2026):
- Giá trung bình toàn thành phố: ~112 triệu đồng/m²
- Khu vực trung tâm: 120-150 triệu đồng/m²
- Khu Đông Bắc (mở bán mới): 60-70 triệu đồng/m²
- Giá bán trung bình chung: 3,6 tỷ/căn (dao động 2,75 tỷ - 12 tỷ)

### Diễn biến quý I/2026:
- Giao dịch đạt 78% (hơn 3.300 sản phẩm), giảm ~68% so với quý trước
- Căn hộ hạng sang và hạng A chiếm tỷ trọng giao dịch lớn nhất
- Nguồn cung mới: ước 5.000–7.000 căn, thấp hơn nhu cầu
- Lệch cung: căn hộ hạng A áp đảo, thiếu nhà ở vừa túi tiền

### Quý II/2026 dự kiến:
- Khoảng 9.500 căn hộ mở bán mới, đa phần cao cấp
- Giá bán trung bình tiếp tục tăng (~120 triệu đồng/m²)
- Khu Đông Bắc TP.HCM bùng nổ nguồn cung
- Thị trường "nín thở" chờ lực cầu

## Xu Hướng Giá & Thanh Khoản

### Nguyên nhân giá tăng:
- Hạ tầng Vành đai 3 sắp hoàn thiện tạo kỳ vọng
- Chi phí đất tăng cao, khan hiếm quỹ đất sạch tại trung tâm
- Lạm phát vật liệu xây dựng
- Chính sách pháp lý siết chặt giúp thanh lọc thị trường

### Thách thức:
- Lãi suất vay mua nhà vẫn neo cao → người mua dè dặt
- Sức cầu sơ cấp giảm ~36% theo quý
- Chênh lệch giá trung tâm vs khu xa: 30-50%

### Cơ hội:
- Căn hộ dưới 3 tỷ tại khu Đông Bắc gần hạ tầng trọng điểm
- Dòng tiền tập trung vào dự án: pháp lý hoàn chỉnh + hạ tầng đồng bộ + tiến độ rõ ràng + chủ đầu tư uy tín

## Dự Báo Cả Năm 2026

- Tổng nguồn cung TP.HCM: 27.000–32.000 căn hộ/năm
- Phân hóa rõ nét: dự án tốt bán được, dự án kém thanh khoản giảm giá
- Chủ đầu tư xoay trục sang phân khúc vừa túi tiền (2-4 tỷ)
- Tín dụng thắt chặt ảnh hưởng cả bên mua lẫn chủ đầu tư

## Khu Vực Nổi Bật

### Khu Đông Bắc (TP. Thủ Đức):
- Giá từ 60 triệu/m² trở lên (quý II/2026)
- Nhiều dự án lớn mở bán: The Emerald Boulevard (62,6 triệu/m²)
- IKI Village (An Khải Hưng): dự kiến Q3/2026

## Nguồn tham khảo (cập nhật {TODAY}):
- https://tapchikinhtetaichinh.vn/thi-truong-can-ho-chung-cu-quy-i2026-lech-cung-can-ho-hang-a-ap-dao-153950.html
- https://doanhnghiephoinhap.vn/bat-dong-san-tphcm-quy-ii2026-thi-truong-nin-tho-cho-luc-cau-gia-van-chua-ha-nhiet-132477.html
- https://vnexpress.net/gia-can-ho-tp-hcm-trung-binh-112-trieu-dong-moi-m2-5069668.html
- https://nhipsongnhadat.vn/mxh/bung-no-nguon-cung-can-ho-dong-bac-tp-hcm-tu-quy-ii-2026-gia-tren-60-trieu-m2.html
"""


async def add_sources_to_notebook(
    client: NotebookLMClient,
    notebook_id: str,
    notebook_name: str,
    urls: list[str],
    text_summary: str,
    text_title: str,
) -> None:
    print(f"\n{'='*60}")
    print(f"Notebook: {notebook_name}")
    print(f"{'='*60}")

    # Thêm tóm tắt văn bản trước
    print(f"\n[1] Thêm tóm tắt văn bản: {text_title}")
    try:
        src = await client.sources.add_text(
            notebook_id,
            text_summary,
            title=text_title,
        )
        print(f"    ✓ Đã thêm tóm tắt: {src.title} (ID: {src.id})")
    except Exception as e:
        print(f"    ✗ Lỗi khi thêm tóm tắt: {e}")

    # Thêm từng URL
    print(f"\n[2] Thêm {len(urls)} URL nguồn...")
    for i, url in enumerate(urls, 1):
        short_url = url[:70] + "..." if len(url) > 70 else url
        print(f"    [{i}/{len(urls)}] {short_url}")
        try:
            src = await client.sources.add_url(notebook_id, url)
            print(f"         ✓ OK - {src.title or 'Đang xử lý...'}")
        except Exception as e:
            print(f"         ✗ Lỗi: {e}")
        # Tránh rate limiting
        await asyncio.sleep(2)

    print(f"\n✓ Hoàn thành notebook: {notebook_name}")


async def main() -> None:
    print(f"Cập nhật NotebookLM - {TODAY}")
    print("=" * 60)

    try:
        async with await NotebookLMClient.from_storage() as client:
            # Notebook 1: IKI Village & An Khải Hưng
            await add_sources_to_notebook(
                client,
                notebook_id=NOTEBOOK_IKI,
                notebook_name="IKI Village & An Khải Hưng",
                urls=IKI_URLS,
                text_summary=IKI_TEXT_SUMMARY,
                text_title=f"Tóm tắt IKI Village & An Khải Hưng - {TODAY}",
            )

            # Notebook 2: Bất động sản TP HCM
            await add_sources_to_notebook(
                client,
                notebook_id=NOTEBOOK_BDS,
                notebook_name="Thị trường BĐS TP HCM",
                urls=BDS_URLS,
                text_summary=BDS_TEXT_SUMMARY,
                text_title=f"Tóm tắt BĐS TP HCM - {TODAY}",
            )

        print("\n" + "=" * 60)
        print("✓ Hoàn thành cập nhật tất cả notebooks!")

    except Exception as e:
        print(f"\n✗ Lỗi: {e}")
        print("\nHướng dẫn:")
        print("  1. Đảm bảo đã đăng nhập: notebooklm login")
        print("  2. Chạy lại: python add_sources_daily.py")
        sys.exit(1)


if __name__ == "__main__":
    asyncio.run(main())
