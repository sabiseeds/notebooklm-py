"""Script cập nhật thông tin hàng ngày vào 2 NotebookLM notebooks.

Notebook 1: IKI Village & An Khai Hung
  ID: fedff7a0-887a-485c-bb52-7f7174c9c429

Notebook 2: Thị trường BĐS TP HCM
  ID: c12f14d9-2ae4-41d5-bdcc-38843b4d0498

Yêu cầu: Đã đăng nhập bằng lệnh `notebooklm login`
"""

import asyncio
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent / "src"))

from notebooklm.auth import AuthTokens
from notebooklm.client import NotebookLMClient

# ─── Notebook IDs ────────────────────────────────────────────────────────────
NOTEBOOK_IKI = "fedff7a0-887a-485c-bb52-7f7174c9c429"
NOTEBOOK_BDS = "c12f14d9-2ae4-41d5-bdcc-38843b4d0498"

# ─── Nội dung tổng hợp tìm kiếm ngày 26/05/2026 ─────────────────────────────

IKI_VILLAGE_URLS = [
    "https://vietnamnet.vn/khoi-cong-du-an-iki-village-tai-cua-ngo-phia-dong-tp-hcm-2507810.html",
    "https://nhipcaudautu.vn/su-kien-doanh-nghiep/an-khai-hung-khoi-cong-iki-village-he-sinh-thai-an-tru-thinh-vuong-3364886/",
    "https://vnexpress.net/vanh-dai-3-tp-hcm-tao-loi-the-cho-can-ho-iki-village-5066388.html",
    "https://thitruongtaichinhtiente.vn/an-khai-hung-khoi-cong-iki-village-tai-mat-tien-vanh-dai-3-82235.html",
    "https://thuonggiaonline.vn/an-khai-hung-khoi-cong-du-an-iki-village-tai-khu-dong-tp-ho-chi-minh-post569603.html",
    "https://vir.com.vn/an-khai-hung-launches-iki-village-residential-project-in-ho-chi-minh-city-150942.html",
    "https://cafeland.vn/du-an/iki-village-du-an-can-ho-tai-tphcm-5359.html",
    "https://doanhnghiepkinhtexanh.vn/an-khai-hung-khoi-cong-du-an-iki-village-bo-sung-nguon-cung-can-ho-song-xanh-tai-khu-dong-tphcm-a47167.html",
    "https://baovanhoa.vn/kinh-te/vanh-dai-3-mo-truc-ket-noi-iki-village-dinh-hinh-an-tru-thinh-vuong-222256.html",
    "https://giadinhonline.vn/iki-village-noi-thien-nhien-cham-ngo-binh-yen-o-lai-d211809.html",
]

IKI_VILLAGE_TEXT = """
# Tóm tắt thông tin IKI Village & An Khải Hưng - Cập nhật 26/05/2026

## Dự án IKI Village

### Thông tin cơ bản
- **Chủ đầu tư**: Công ty Cổ phần Đầu tư An Khải Hưng (An Khải Hưng Investment JSC)
- **Vị trí**: Phường Long Phước, TP Thủ Đức, TP.HCM (mặt tiền Vành đai 3)
- **Quy mô**: 5,1 ha, 2 tòa tháp, 424 căn hộ
- **Tình trạng**: Khởi công ngày 17/04/2026

### Lịch trình dự kiến
- Mở bán: Quý III/2026
- Bàn giao: Quý I/2028

### Vị trí & Kết nối
- Hai mặt sông: sông Tắc và kênh Trâu Trảu
- Cạnh nút giao Gò Công (4 tầng) trên Vành đai 3, cách dưới 1km
- Kết nối nhanh đến trung tâm TP.HCM, sân bay Long Thành, các KCN phía Nam
- Hơn 90% căn hộ có view sông

### Đặc điểm nổi bật
- 100% căn hộ có vườn riêng tư (Private Garden)
- Sinh thái "An Trú - Thịnh Vượng"
- Hệ sinh thái chăm sóc sức khỏe: liệu pháp oxy, liệu pháp ánh sáng, chăm sóc cá nhân hóa
- Bàn giao hoàn thiện: vườn + bếp + phòng vệ sinh + nội thất cao cấp gắn tường

### Sự kiện nổi bật
- Tại lễ khởi công, An Khải Hưng tặng 1 tỷ đồng cho Quỹ Di sản Sống

## Về An Khải Hưng

- **Thành lập**: 08/12/2017
- **Website**: khaihungcorp.com
- **Lĩnh vực**: Đầu tư và phát triển bất động sản
- **Tầm nhìn**: Trở thành một trong những nhà đầu tư và phát triển BĐS hàng đầu Việt Nam

## Nguồn tham khảo
- VietnamNet: https://vietnamnet.vn/khoi-cong-du-an-iki-village-tai-cua-ngo-phia-dong-tp-hcm-2507810.html
- Nhịp Cầu Đầu Tư: https://nhipcaudautu.vn/su-kien-doanh-nghiep/an-khai-hung-khoi-cong-iki-village-he-sinh-thai-an-tru-thinh-vuong-3364886/
- VnExpress: https://vnexpress.net/vanh-dai-3-tp-hcm-tao-loi-the-cho-can-ho-iki-village-5066388.html
- Vietnam Investment Review: https://vir.com.vn/an-khai-hung-launches-iki-village-residential-project-in-ho-chi-minh-city-150942.html
"""

BDS_HCMC_URLS = [
    "https://24hmoney.vn/news/thi-truong-bat-dong-san-quy-i-2026-gia-nha-lap-dinh-nhung-thanh-khoan-cham-lai-c3a2771117.html",
    "https://nhipsongnhadat.vn/mxh/bung-no-nguon-cung-can-ho-dong-bac-tp-hcm-tu-quy-ii-2026-gia-tren-60-trieu-m2.html",
    "https://nhandan.vn/dau-2026-nhu-cau-tim-kiem-bat-dong-san-thanh-pho-ho-chi-minh-chiem-50-ca-nuoc-post945905.html",
    "https://thoibaotaichinhvietnam.vn/thi-truong-bat-dong-san-2026-mo-cua-chu-ky-moi-nhung-sang-loc-manh-193248.html",
    "https://laodong.vn/bat-dong-san/chung-cu-tphcm-vao-chu-ky-tang-gia-moi-du-kien-tang-1015nam-1641321.ldo",
    "https://tienphong.vn/ly-do-gia-can-ho-chung-cu-o-tphcm-tang-vot-nam-2026-post1813376.tpo",
    "https://diendandothi.kinhtedothi.vn/du-bao-bat-ngo-ve-gia-chung-cu-ha-noi-va-tp-ho-chi-minh-trong-nam-2026-9387.html",
    "https://vnexpress.net/chung-cu-tp-hcm-tiep-tuc-tang-gia-5058472.html",
    "https://saovietcorp.vn/gia-chung-cu-bat-dong-san-du-kien-tang-manh-trong-nam-2026.html",
]

BDS_HCMC_TEXT = """
# Tóm tắt thị trường bất động sản chung cư TP.HCM - Cập nhật 26/05/2026

## Tổng quan thị trường Quý I/2026

### Giá cả
- Giá sơ cấp trung bình: ~100 triệu đồng/m² (tương đương 3.900–7.800 USD/m²)
- Khu vực trung tâm: 120–150 triệu đồng/m²
- Căn hộ phổ thông (42m²): 3–3,5 tỷ đồng/căn (tăng mạnh so với 1,5–2 tỷ năm 2024–2025)
- Giá mua bán bình quân: 3,68 tỷ/căn (dao động 2,7–11,9 tỷ)
- Khu Đông Bắc TP.HCM: trên 60 triệu đồng/m² từ Quý II/2026

### Nguồn cung
- Quý I/2026: ~1.900 căn hộ mới
- Tỷ lệ hấp thụ: giảm xuống ~40%
- Bùng nổ nguồn cung ở khu Đông Bắc từ Quý II/2026
- Tăng cung tại Cần Giờ và các khu đại đô thị

### Nhu cầu
- TP.HCM chiếm 50% tổng lượng tìm kiếm BĐS toàn quốc (đầu 2026)
- Nhu cầu thuê chuyển dịch từ "giá rẻ" sang "chất lượng sống"
- Tăng trưởng nhu cầu tìm kiếm BĐS: +10% trong 2 tháng đầu 2026

## Nguyên nhân tăng giá

1. Giá đất đầu vào tăng cao
2. Chi phí vật liệu xây dựng tăng
3. Chi phí lãi vay, nhân công tăng
4. Thủ tục pháp lý kéo dài
5. Quỹ đất nội thành ngày càng khan hiếm

## Xu hướng thị trường 2026

### Tích cực
- TP.HCM bước vào chu kỳ tăng tốc mới
- Pháp lý BĐS ngày càng minh bạch hơn
- Vành đai 3 và các hạ tầng giao thông thúc đẩy thị trường vùng ven

### Thận trọng
- Dù giá "lập đỉnh" nhưng thanh khoản chưa đột biến
- Chu kỳ mới kèm "sàng lọc mạnh" nhà đầu tư và sản phẩm

## Khu vực nổi bật

- **Đông Bắc TP.HCM (Thủ Đức)**: Tâm điểm nguồn cung mới Q2/2026, giá 60+ triệu/m²
- **Cần Giờ**: Đang phát triển các khu đại đô thị
- **Quận 2, 9 (cũ)**: Hưởng lợi từ Vành đai 3

## Nguồn tham khảo
- 24hMoney: https://24hmoney.vn/news/thi-truong-bat-dong-san-quy-i-2026-gia-nha-lap-dinh-nhung-thanh-khoan-cham-lai-c3a2771117.html
- Nhân Dân: https://nhandan.vn/dau-2026-nhu-cau-tim-kiem-bat-dong-san-thanh-pho-ho-chi-minh-chiem-50-ca-nuoc-post945905.html
- Thời Báo Tài Chính: https://thoibaotaichinhvietnam.vn/thi-truong-bat-dong-san-2026-mo-cua-chu-ky-moi-nhung-sang-loc-manh-193248.html
- Tiền Phong: https://tienphong.vn/ly-do-gia-can-ho-chung-cu-o-tphcm-tang-vot-nam-2026-post1813376.tpo
- Lao Động: https://laodong.vn/bat-dong-san/chung-cu-tphcm-vao-chu-ky-tang-gia-moi-du-kien-tang-1015nam-1641321.ldo
"""


async def add_sources_to_notebook(
    client: NotebookLMClient,
    notebook_id: str,
    urls: list[str],
    text_summary: str,
    text_title: str,
    notebook_name: str,
) -> None:
    print(f"\n{'='*60}")
    print(f"  Notebook: {notebook_name}")
    print(f"  ID: {notebook_id}")
    print(f"{'='*60}")

    # Add text summary first
    print(f"\n[1] Thêm tóm tắt văn bản: {text_title!r}...")
    try:
        src = await client.sources.add_text(notebook_id, text_title, text_summary)
        print(f"    ✓ Đã thêm text source: {src.id}")
    except Exception as e:
        print(f"    ✗ Lỗi thêm text: {e}")

    # Add URLs
    print(f"\n[2] Thêm {len(urls)} URL sources...")
    for i, url in enumerate(urls, 1):
        try:
            src = await client.sources.add_url(notebook_id, url)
            title = src.title or url[:60]
            print(f"    {i:2d}. ✓ {title[:55]}")
        except Exception as e:
            print(f"    {i:2d}. ✗ {url[:55]}")
            print(f"         Lỗi: {e}")
        # Tránh rate limiting
        await asyncio.sleep(2)


async def main() -> None:
    print("NotebookLM Daily Updater - 26/05/2026")
    print("Đang tải thông tin xác thực...")

    try:
        auth = await AuthTokens.from_storage()
    except Exception as e:
        print(f"\n✗ Không thể tải xác thực: {e}")
        print("\nVui lòng chạy: notebooklm login")
        sys.exit(1)

    async with NotebookLMClient(auth) as client:
        # Notebook 1: IKI Village & An Khai Hung
        await add_sources_to_notebook(
            client,
            notebook_id=NOTEBOOK_IKI,
            urls=IKI_VILLAGE_URLS,
            text_summary=IKI_VILLAGE_TEXT,
            text_title="Tóm tắt IKI Village & An Khải Hưng - 26/05/2026",
            notebook_name="IKI Village & An Khải Hưng",
        )

        # Notebook 2: HCMC Real Estate
        await add_sources_to_notebook(
            client,
            notebook_id=NOTEBOOK_BDS,
            urls=BDS_HCMC_URLS,
            text_summary=BDS_HCMC_TEXT,
            text_title="Thị trường BĐS chung cư TP.HCM - 26/05/2026",
            notebook_name="Bất động sản TP.HCM",
        )

    print("\n✓ Hoàn thành cập nhật!")


if __name__ == "__main__":
    asyncio.run(main())
