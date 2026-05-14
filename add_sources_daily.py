"""
Daily news updater: adds latest info about IKI Village, An Khai Hung,
and HCMC apartment real estate market to NotebookLM notebooks.

Usage:
    python add_sources_daily.py

Authentication required first:
    notebooklm login
"""

import asyncio
import logging
from datetime import date

from notebooklm import NotebookLMClient

logging.basicConfig(level=logging.INFO, format="%(levelname)s: %(message)s")
log = logging.getLogger(__name__)

# Notebook IDs (from the provided URLs)
NOTEBOOK_IKI = "fedff7a0-887a-485c-bb52-7f7174c9c429"
NOTEBOOK_BDS = "c12f14d9-2ae4-41d5-bdcc-38843b4d0498"

TODAY = date.today().strftime("%d/%m/%Y")

# ─── Content collected on 14/05/2026 ────────────────────────────────────────

IKI_TEXT_SUMMARY = f"""
# IKI Village – An Khải Hưng: Thông tin cập nhật {TODAY}

## Tổng quan dự án
IKI Village là dự án căn hộ cao cấp do Công ty Cổ phần Đầu tư An Khải Hưng phát triển.
- Địa chỉ: Đường Lò Lu kéo dài, Phường Long Phước, TP.HCM (cửa ngõ phía Đông)
- Quy mô: 5,1 ha, 2 tòa tháp, tổng 424 căn hộ
- 100% căn hộ có vườn riêng (private garden) diện tích 25–40 m²

## Tiến độ & Mốc quan trọng
- Khởi công: 17/04/2026
- Mở bán dự kiến: Quý 3/2026
- Bàn giao dự kiến: Quý 1/2028 (hoàn thiện nội thất, bếp, vệ sinh, nội thất gắn tường cao cấp)

## Vị trí chiến lược
- Mặt tiền kép: sông Tắc và kênh Trâu Trảu
- Kết nối trực tiếp với nút giao Gò Công – Vành đai 3 TP.HCM
- Vành đai 3 dự kiến thông xe tháng 6/2026 (8 làn xe, ~100 km), kết nối Đồng Nai – TP.HCM – Tây Ninh
- Gần Sân bay Quốc tế Long Thành (đang xây dựng)
- Kết nối thuận tiện với trung tâm TP.HCM và các trung tâm kinh tế miền Nam

## Concept "Wellness Living"
- Mô hình "An Trú – Thịnh Vượng": tích hợp hệ sinh thái chăm sóc sức khỏe
- Tiện ích: liệu pháp oxy, liệu pháp ánh sáng, chương trình phục hồi cá nhân hóa
- Mặt bán thương mại tích hợp dịch vụ y tế, phục hồi, tái tạo sức khỏe

## Đối tác chiến lược
- Đối tác nền móng: Bachy Soletanche Vietnam (ký kết hợp tác chiến lược)
- Lễ ký kết đối tác chiến lược đã được tổ chức công khai vào 2026

## Chủ đầu tư: An Khải Hưng
- Tên đầy đủ: Công ty Cổ phần Đầu tư An Khải Hưng
- Thành lập: 2017
- Trụ sở: L17-11, Tầng 17, Tòa nhà Vincom Center, 72 Lê Thánh Tôn, Phường Sài Gòn, TP.HCM

## Nguồn tin & Liên kết
- VIR: https://vir.com.vn/an-khai-hung-launches-iki-village-residential-project-in-ho-chi-minh-city-150942.html
- VietnamNet: https://vietnamnet.vn/khoi-cong-du-an-iki-village-tai-cua-ngo-phia-dong-tp-hcm-2507810.html
- Nhịp Cầu Đầu Tư: https://nhipcaudautu.vn/su-kien-doanh-nghiep/an-khai-hung-khoi-cong-iki-village-he-sinh-thai-an-tru-thinh-vuong-3364886/
- VnExpress: https://vnexpress.net/vanh-dai-3-tp-hcm-tao-loi-the-cho-can-ho-iki-village-5066388.html
- Báo Quốc Tế: https://baoquocte.vn/chinh-thuc-khoi-cong-du-an-iki-village-383033.html
- Thương Gia Online: https://thuonggiaonline.vn/an-khai-hung-khoi-cong-du-an-iki-village-tai-khu-dong-tp-ho-chi-minh-post569603.html
- Robb Report VN: https://robbreport.com.vn/an-khai-hung-khoi-cong-iki-village-he-sinh-thai-an-tru-thinh-vuong
- Lao Động: https://news.laodong.vn/ldt/thi-truong/an-khai-hung-khoi-cong-iki-village-he-sinh-thai-an-tru-thinh-vuong-1687010.ldo
- Bachy Soletanche VN: https://www.bachy-soletanche.vn/en/strategic-partnership-signing-ceremony-for-iki-village-crafting-enduring-values/
- Website chính thức: https://ankhaihung.vn/du-an/iki-vn/
"""

IKI_URLS = [
    "https://vir.com.vn/an-khai-hung-launches-iki-village-residential-project-in-ho-chi-minh-city-150942.html",
    "https://vietnamnet.vn/khoi-cong-du-an-iki-village-tai-cua-ngo-phia-dong-tp-hcm-2507810.html",
    "https://vnexpress.net/vanh-dai-3-tp-hcm-tao-loi-the-cho-can-ho-iki-village-5066388.html",
    "https://baoquocte.vn/chinh-thuc-khoi-cong-du-an-iki-village-383033.html",
    "https://nhipcaudautu.vn/su-kien-doanh-nghiep/an-khai-hung-khoi-cong-iki-village-he-sinh-thai-an-tru-thinh-vuong-3364886/",
    "https://robbreport.com.vn/an-khai-hung-khoi-cong-iki-village-he-sinh-thai-an-tru-thinh-vuong",
    "https://www.bachy-soletanche.vn/en/strategic-partnership-signing-ceremony-for-iki-village-crafting-enduring-values/",
    "https://thuonggiaonline.vn/an-khai-hung-khoi-cong-du-an-iki-village-tai-khu-dong-tp-ho-chi-minh-post569603.html",
    "https://news.laodong.vn/ldt/thi-truong/an-khai-hung-khoi-cong-iki-village-he-sinh-thai-an-tru-thinh-vuong-1687010.ldo",
]

BDS_TEXT_SUMMARY = f"""
# Thị trường bất động sản chung cư TP Hồ Chí Minh: Cập nhật {TODAY}

## Tổng quan Q1/2026
- Nguồn cung sơ cấp Q1/2026: ~4.300 căn
- Chỉ 3 dự án/phân khu mở bán mới với hơn 1.500 căn (>35% tổng nguồn cung sơ cấp)
- Giá sơ cấp trung bình trung tâm TP.HCM: ~102 triệu đồng/m²
- Mức tăng giá theo quý: 1,5–2,4%

## Giá bán & Kỷ lục mới (tháng 5/2026)
- Giá trung bình: 100–120 triệu đồng/m² (sơ cấp toàn thị trường)
- Nhiều dự án trung tâm chạm ngưỡng 120–150 triệu đồng/m²
- Hơn 43% nguồn cung sơ cấp có giá >120 triệu đồng/m²
- Căn hộ 42m²: năm 2024-2025 khoảng 1,5–2 tỷ → năm 2026 tăng lên 3–3,5 tỷ đồng/căn
- Một số dự án tăng giá giai đoạn sau lên tới 50% so với giá mở bán ban đầu

## Thanh khoản
- Thanh khoản Q1/2026 giảm ~47% so với cuối 2024
- Nguyên nhân: giá đã vượt xa thu nhập trung bình của người mua ở và nhà đầu tư

## Nguồn cung dự báo Q2/2026
- TP.HCM dự kiến đón ~9.500 căn hộ mở bán mới trong Q2/2026
- Đa phần vẫn là sản phẩm cao cấp, giá trung bình 120 triệu đồng/m²
- Dự báo cả năm 2026: ~10.000 căn (tăng gấp đôi so với 2025)
- ~60% nguồn cung đến từ khu vực phía Đông thành phố

## Khu vực tập trung (Q1/2026)
- Bình Trưng, Đông Hòa, Lái Thiêu, Long Bình
- Các dự án nổi bật: Green Skyline, Bcons New Sky, Masteri Cosmo Central

## Nguyên nhân giá tăng vọt
1. Chi phí đầu vào tăng: đất, vật liệu xây dựng, nhân công
2. Lãi vay và chi phí pháp lý kéo dài
3. Thiếu hụt nguồn cung nhà ở vừa túi tiền
4. Tháo gỡ pháp lý từ các Luật mới → dự án tái khởi động

## Xu hướng năm 2026
- Thị trường tiếp tục phục hồi nhờ tháo gỡ pháp lý
- TP.HCM chiếm 50% tổng lượng tìm kiếm BĐS cả nước (đầu 2026)
- Nguồn cung mới dự kiến 27.000–32.000 căn/năm (dài hạn)
- Phân khúc giá phổ thông (dưới 50 triệu/m²) gần như biến mất

## Dự án đang mở bán / sắp mở bán (tháng 5/2026)
- Khoảng 30 dự án chung cư chuẩn bị mở bán
- Một số dự án tại vị trí đắc địa chạm mốc 200 triệu đồng/m²

## Nguồn tin & Liên kết
- Tạp chí KTTC Q1: https://tapchikinhtetaichinh.vn/thi-truong-can-ho-chung-cu-quy-i2026-lech-cung-can-ho-hang-a-ap-dao-153950.html
- Nhân Dân - nguồn cung tăng: https://nhandan.vn/quy-i2026-nguon-cung-can-ho-tang-manh-tai-ha-noi-va-thanh-pho-ho-chi-minh-post954008.html
- Nhân Dân - dự báo 2026: https://nhandan.vn/nam-2026-du-bao-nguon-cung-moi-tiep-tuc-tang-o-ha-noi-va-thanh-pho-ho-chi-minh-post936081.html
- Nhân Dân - 50% lượng tìm: https://nhandan.vn/dau-2026-nhu-cau-tim-kiem-bat-dong-san-thanh-pho-ho-chi-minh-chiem-50-ca-nuoc-post945905.html
- CafeBiz - chung cư có còn nóng: https://cafebiz.vn/nam-2026-chung-cu-co-con-nong-176260122094010469.chn
- 24HMoney - giá lập đỉnh: https://24hmoney.vn/news/thi-truong-bat-dong-san-quy-i-2026-gia-nha-lap-dinh-nhung-thanh-khoan-cham-lai-c3a2771117.html
- Tiền Phong - lý do tăng giá: https://tienphong.vn/ly-do-gia-can-ho-chung-cu-o-tphcm-tang-vot-nam-2026-post1813376.tpo
- KD&PT - kỷ lục 120 tr/m²: https://kinhdoanhvaphattrien.vn/gia-chung-cu-tphcm-lap-ky-luc-moi-khi-can-moc-trung-binh-120-trieu-dong-m2-42238.html
- CBRE - tăng giá 50%: https://cafef.vn/cbre-xuat-hien-du-an-chung-cu-tphcm-mo-ban-giai-doan-sau-tang-gia-len-toi-50-188260114074705313.chn
- Sao Viet Corp: https://saovietcorp.vn/gia-chung-cu-bat-dong-san-du-kien-tang-manh-trong-nam-2026.html
"""

BDS_URLS = [
    "https://nhandan.vn/quy-i2026-nguon-cung-can-ho-tang-manh-tai-ha-noi-va-thanh-pho-ho-chi-minh-post954008.html",
    "https://nhandan.vn/nam-2026-du-bao-nguon-cung-moi-tiep-tuc-tang-o-ha-noi-va-thanh-pho-ho-chi-minh-post936081.html",
    "https://nhandan.vn/dau-2026-nhu-cau-tim-kiem-bat-dong-san-thanh-pho-ho-chi-minh-chiem-50-ca-nuoc-post945905.html",
    "https://tapchikinhtetaichinh.vn/thi-truong-can-ho-chung-cu-quy-i2026-lech-cung-can-ho-hang-a-ap-dao-153950.html",
    "https://cafebiz.vn/nam-2026-chung-cu-co-con-nong-176260122094010469.chn",
    "https://24hmoney.vn/news/thi-truong-bat-dong-san-quy-i-2026-gia-nha-lap-dinh-nhung-thanh-khoan-cham-lai-c3a2771117.html",
    "https://tienphong.vn/ly-do-gia-can-ho-chung-cu-o-tphcm-tang-vot-nam-2026-post1813376.tpo",
    "https://kinhdoanhvaphattrien.vn/gia-chung-cu-tphcm-lap-ky-luc-moi-khi-can-moc-trung-binh-120-trieu-dong-m2-42238.html",
    "https://cafef.vn/cbre-xuat-hien-du-an-chung-cu-tphcm-mo-ban-giai-doan-sau-tang-gia-len-toi-50-188260114074705313.chn",
    "https://saovietcorp.vn/gia-chung-cu-bat-dong-san-du-kien-tang-manh-trong-nam-2026.html",
]


async def add_text_source(client: NotebookLMClient, nb_id: str, text: str, title: str) -> bool:
    try:
        src = await client.sources.add_text(nb_id, title=title, content=text)
        log.info("  ✓ Text source added: %s (id=%s)", title, src.id)
        return True
    except Exception as e:
        log.warning("  ✗ Failed to add text source '%s': %s", title, e)
        return False


async def add_url_source(client: NotebookLMClient, nb_id: str, url: str) -> bool:
    try:
        src = await client.sources.add_url(nb_id, url)
        log.info("  ✓ URL added: %s (id=%s)", url, src.id)
        return True
    except Exception as e:
        log.warning("  ✗ Failed to add URL '%s': %s", url, e)
        return False


async def main() -> None:
    async with await NotebookLMClient.from_storage() as client:

        # ── Notebook 1: IKI Village & An Khai Hung ──────────────────────────
        log.info("=== Notebook 1: IKI Village / An Khải Hưng ===")
        log.info("Notebook ID: %s", NOTEBOOK_IKI)

        await add_text_source(
            client,
            NOTEBOOK_IKI,
            IKI_TEXT_SUMMARY,
            f"IKI Village – Tóm tắt thông tin cập nhật {TODAY}",
        )

        log.info("Thêm %d URL sources cho IKI Village...", len(IKI_URLS))
        for url in IKI_URLS:
            await add_url_source(client, NOTEBOOK_IKI, url)
            await asyncio.sleep(1)  # avoid rate limiting

        # ── Notebook 2: HCMC Real Estate Market ─────────────────────────────
        log.info("=== Notebook 2: Thị trường BĐS TP.HCM ===")
        log.info("Notebook ID: %s", NOTEBOOK_BDS)

        await add_text_source(
            client,
            NOTEBOOK_BDS,
            BDS_TEXT_SUMMARY,
            f"Thị trường chung cư TP.HCM – Tóm tắt cập nhật {TODAY}",
        )

        log.info("Thêm %d URL sources cho BĐS TP.HCM...", len(BDS_URLS))
        for url in BDS_URLS:
            await add_url_source(client, NOTEBOOK_BDS, url)
            await asyncio.sleep(1)

    log.info("Hoàn thành!")


if __name__ == "__main__":
    asyncio.run(main())
