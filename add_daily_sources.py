"""
Daily source updater for NotebookLM notebooks.

Adds the latest news about IKI Village, An Khai Hung, and HCMC real estate
to the specified notebooks. Run daily to keep notebooks up-to-date.

Usage:
    python add_daily_sources.py

Authentication:
    Option 1 (file-based): Run `notebooklm login` first to save credentials.
    Option 2 (env var):    export NOTEBOOKLM_AUTH_JSON='{"cookies":[...]}'
        - Get cookies from your browser using "Cookie-Editor" extension
        - Export as JSON and set the env var with Playwright storage state format
"""

import asyncio
import logging
import sys
from datetime import date

from notebooklm import NotebookLMClient

logging.basicConfig(level=logging.INFO, format="%(levelname)s: %(message)s")
logger = logging.getLogger(__name__)

# ── Notebook IDs ──────────────────────────────────────────────────────────────
NOTEBOOK_IKI = "fedff7a0-887a-485c-bb52-7f7174c9c429"   # IKI Village & An Khai Hung
NOTEBOOK_BDS = "c12f14d9-2ae4-41d5-bdcc-38843b4d0498"   # HCMC Real Estate

TODAY = date.today().strftime("%d/%m/%Y")

# ── Sources for Notebook 1: IKI Village & An Khai Hung ───────────────────────
IKI_URLS = [
    "https://vir.com.vn/an-khai-hung-launches-iki-village-residential-project-in-ho-chi-minh-city-150942.html",
    "https://vietnamnet.vn/khoi-cong-du-an-iki-village-tai-cua-ngo-phia-dong-tp-hcm-2507810.html",
    "https://vnexpress.net/vanh-dai-3-tp-hcm-tao-loi-the-cho-can-ho-iki-village-5066388.html",
    "https://thitruongtaichinhtiente.vn/an-khai-hung-khoi-cong-iki-village-tai-mat-tien-vanh-dai-3-82235.html",
    "https://dantri.com.vn/bat-dong-san/du-an-iki-village-mat-tien-vanh-dai-3-tphcm-chinh-thuc-khoi-cong-20260417214111369.htm",
    "https://nhipcaudautu.vn/su-kien-doanh-nghiep/an-khai-hung-khoi-cong-iki-village-he-sinh-thai-an-tru-thinh-vuong-3364886/",
    "https://baovanhoa.vn/kinh-te/vanh-dai-3-mo-truc-ket-noi-iki-village-dinh-hinh-an-tru-thinh-vuong-222256.html",
    "https://vccinews.vn/news/63142/an-khai-hung-khoi-cong-iki-village-he-sinh-thai-%E2%80%9Can-tru-%E2%80%93-thinh-vuong%E2%80%9D.html",
    "https://doanhnghiepkinhtexanh.vn/an-khai-hung-khoi-cong-du-an-iki-village-bo-sung-nguon-cung-can-ho-song-xanh-tai-khu-dong-tphcm-a47167.html",
    "https://nudoanhnhan.net/an-khai-hung-khoi-cong-iki-village-he-sinh-thai-an-tru-thinh-vuong.html",
    "https://news.laodong.vn/ldt/thi-truong/an-khai-hung-khoi-cong-iki-village-he-sinh-thai-an-tru-thinh-vuong-1687010.ldo",
    "https://tcdulichtphcm.vn/tin-trong-nuoc/khoi-cong-du-an-iki-village-tai-mat-tien-vanh-dai-3-c6a112273.html",
    "https://www.bachy-soletanche.vn/en/strategic-partnership-signing-ceremony-for-iki-village-crafting-enduring-values/",
]

IKI_TEXT_SUMMARY = f"""# Tóm tắt thông tin IKI Village & An Khải Hưng - Cập nhật {TODAY}

## Chủ đầu tư: Công ty Cổ phần Đầu tư An Khải Hưng
- Thành lập: 2017
- Trụ sở: L17-11, Tầng 17, Tòa nhà Vincom Center, 72 Lê Thánh Tôn, P. Bến Nghé, TP.HCM
- Người đại diện: Ông Huỳnh Trọng Nghĩa
- Website: ankhaihung.vn

## Dự án IKI Village - Tổng quan
- Địa điểm: Mặt tiền Đường Lò Lu kéo dài, Phường Long Phước, TP.HCM
- Quy mô: 5,1 ha, 2 tòa tháp, 424 căn hộ
- Đặc điểm nổi bật: 100% căn hộ có vườn riêng diện tích 25-40 m²
- Hơn 90% căn hộ có view sông, không gian thoáng đãng
- Khởi công: 17/04/2026
- Mở bán dự kiến: Q3/2026
- Bàn giao: Q1/2028 (bàn giao hoàn thiện: sân vườn, bếp, WC, nội thất gắn tường cao cấp)

## Vị trí & Kết nối giao thông
- Hai mặt giáp sông Tắc và rạch Trau Trảu
- Trực tiếp kết nối Vành đai 3 qua nút giao Gò Công
- Vành đai 3 dự kiến thông xe tháng 6/2026
- Kết nối trung tâm TP.HCM, sân bay Long Thành, các khu kinh tế phía Nam

## Mô hình "Wellness Living" - Hệ sinh thái An Trú – Thịnh Vượng
- Trung tâm chăm sóc sức khỏe toàn diện tại tầng đế thương mại
- Dịch vụ: phòng ngừa, phục hồi, tái tạo sức khỏe
- Công nghệ cao: buồng oxy, liệu pháp ánh sáng, giải độc cơ thể
- Chương trình chăm sóc cá nhân hóa
- Căn hộ đa tầng, thông gió và chiếu sáng tự nhiên

## Đối tác chiến lược
- Bachy Soletanche Vietnam: đối tác thi công móng và cọc nhồi

## Nguồn thông tin
Cập nhật từ: VnExpress, VietnamNet, Dantri, VIR, Laodong, NhipCauDauTu, BaoVanHoa,
VCCINews, ThoiTruongTaiChinhTienTe, DoanHNghiepKinhTeXanh, NuDoanhNhan,
TcDuLichTPHCM, BachySoletanche Vietnam.
"""

# ── Sources for Notebook 2: HCMC Real Estate Market ──────────────────────────
BDS_URLS = [
    "https://vn.savills.com.vn/blog/article/235337/vietnam-viet/thi-truong-bds-tp-hcm-q1-2026-suc-chong-chiu-vi-mo-va-cuoc-sang-loc-thanh-khoan-gan-lien-voi-nhu-cau-thuc.aspx",
    "https://24hmoney.vn/news/thi-truong-bat-dong-san-quy-i-2026-gia-nha-lap-dinh-nhung-thanh-khoan-cham-lai-c3a2771117.html",
    "https://baodauthau.vn/bat-dong-san-tphcm-quy-i2026-thanh-khoan-suy-yeu-thi-truong-tu-sang-loc-post196963.html",
    "https://thoibaotaichinhvietnam.vn/thi-truong-bat-dong-san-tp-ho-chi-minh-buoc-vao-giai-doan-sang-loc-196056.html",
    "https://vov.vn/kinh-te/thi-truong-bds-quy-i2026-gia-chung-cu-van-cao-du-thanh-khoan-sut-giam-post1286708.vov",
    "https://nhipsongnhadat.vn/mxh/bung-no-nguon-cung-can-ho-dong-bac-tp-hcm-tu-quy-ii-2026-gia-tren-60-trieu-m2.html",
    "https://doanhnghiephoinhap.vn/bat-dong-san-tphcm-quy-ii2026-thi-truong-nin-tho-cho-luc-cau-gia-van-chua-ha-nhiet-132477.html",
    "https://cafef.vn/cbre-xuat-hien-du-an-chung-cu-tphcm-mo-ban-giai-doan-sau-tang-gia-len-toi-50-188260114074705313.chn",
    "https://vietnamfinance.vn/thi-truong-chung-cu-quy-ii-cung-tang-gia-co-xu-huong-di-ngang-d144779.html",
    "https://toancanhbatdongsan.com.vn/nguon-cung-can-ho-tphcm-dich-chuyen-ve-cac-do-thi-ve-tinh-a3995",
]

BDS_TEXT_SUMMARY = f"""# Báo cáo thị trường BĐS chung cư TP Hồ Chí Minh - Cập nhật {TODAY}

## Tổng quan Q1/2026

### Giá cả
- Giá sơ cấp trung bình toàn TP.HCM (sau sáp nhập): 71 triệu đồng/m² (+11% YoY, +4,4% QoQ)
- Tổng nguồn cung lũy kế: vượt 354.000 căn (khu vực TP.HCM cũ)
- Tỷ lệ tồn kho: 2,6%
- Hơn 42% nguồn cung mới mở bán có giá dưới 60 triệu đồng/m²
- Giá sơ cấp trung bình phân khúc cao cấp: ~7.800 USD/m²

### Thanh khoản
- Thanh khoản Q1/2026 giảm ~40% so với cùng kỳ
- Phân khúc vừa túi tiền: tỷ lệ hấp thụ cao hơn trung bình thị trường ~10 điểm %
- Phân khúc căn hộ dịch vụ: công suất thuê đạt 84%, giá thuê tăng
- Thị trường "thử lửa": sàng lọc rõ rệt giữa các phân khúc

### Nguồn cung
- Khu vực Đông Bắc TP.HCM: tâm điểm nguồn cung mới
- Dự án The Emerald Boulevard: giá từ 62,6 triệu/m² (chưa VAT)
- Nguồn cung mới ước Q2/2026: 5.000–7.000 căn

## Tình hình Q2/2026

- Thị trường không suy giảm nhưng chưa bùng nổ, đang "chuyển trạng thái"
- Cung tăng tại Đông Bắc TP.HCM và các khu đô thị vệ tinh (Cần Giờ)
- Giá có xu hướng đi ngang ở một số phân khúc
- Thanh khoản dần hồi phục nhưng ở mức thấp
- Một số dự án tăng giá lên tới 50% ở các giai đoạn mở bán sau (CBRE ghi nhận)

## Dự báo cả năm 2026 (JLL, CBRE)
- JLL: ~7.500–8.000 căn hộ phân khúc cao và ~4.500 căn nhà liền thổ
- Nhu cầu ở thực tiếp tục là trụ đỡ chính
- Các sản phẩm pháp lý minh bạch, vận hành tốt duy trì sức hút
- Phân khúc đầu cơ, đòn bẩy cao đang bị sàng lọc

## Xu hướng nổi bật
1. Phân hóa ngày càng rõ nét giữa sản phẩm ở thực và đầu cơ
2. Nguồn cung dịch chuyển về các đô thị vệ tinh và khu vực ven Ring Road 3
3. Phân khúc "wellness living" và "green living" ngày càng được chú trọng
4. Căn hộ có vườn, không gian xanh tạo lợi thế cạnh tranh

## Nguồn dữ liệu
Savills Vietnam, CBRE Vietnam, JLL Vietnam, 24HMoney, BaoDauThau,
ThoiTruongTaiChinhTienTe, VOV, NhipSongNhaDat, DoanHNghiepHoiNhap,
CafeF, VietnamFinance, ToanCanhBatDongSan.
"""


async def add_sources_to_notebook(
    client: NotebookLMClient,
    notebook_id: str,
    urls: list[str],
    text_title: str,
    text_content: str,
    notebook_name: str,
) -> None:
    """Add URLs and text summary as sources to a notebook."""
    logger.info("Processing notebook: %s (%s)", notebook_name, notebook_id)

    # Add text summary first
    logger.info("  Adding text summary: %s", text_title)
    try:
        source = await client.sources.add_text(
            notebook_id, title=text_title, content=text_content
        )
        logger.info("  ✓ Text summary added: %s", source.id)
    except Exception as e:
        logger.error("  ✗ Failed to add text summary: %s", e)

    # Add URL sources
    failed = []
    for i, url in enumerate(urls, 1):
        short_url = url[:80] + "..." if len(url) > 80 else url
        logger.info("  Adding URL %d/%d: %s", i, len(urls), short_url)
        try:
            source = await client.sources.add_url(notebook_id, url)
            logger.info("  ✓ Added: %s", source.id)
        except Exception as e:
            logger.warning("  ✗ Failed to add %s: %s", short_url, e)
            failed.append(url)

    if failed:
        logger.warning("  %d URLs failed for %s:", len(failed), notebook_name)
        for url in failed:
            logger.warning("    - %s", url)
    else:
        logger.info("  All URLs added successfully for %s", notebook_name)


async def main() -> None:
    logger.info("Starting daily source update — %s", TODAY)
    logger.info("=" * 60)

    try:
        async with await NotebookLMClient.from_storage() as client:
            # Notebook 1: IKI Village & An Khai Hung
            await add_sources_to_notebook(
                client,
                notebook_id=NOTEBOOK_IKI,
                urls=IKI_URLS,
                text_title=f"Tóm tắt IKI Village & An Khải Hưng - {TODAY}",
                text_content=IKI_TEXT_SUMMARY,
                notebook_name="IKI Village & An Khai Hung",
            )

            logger.info("")

            # Notebook 2: HCMC Real Estate
            await add_sources_to_notebook(
                client,
                notebook_id=NOTEBOOK_BDS,
                urls=BDS_URLS,
                text_title=f"Báo cáo thị trường BĐS TP.HCM - {TODAY}",
                text_content=BDS_TEXT_SUMMARY,
                notebook_name="Thị trường BĐS TP.HCM",
            )

    except Exception as e:
        logger.error("Authentication error: %s", e)
        logger.error("")
        logger.error("To authenticate, use one of these methods:")
        logger.error("  1. Run: notebooklm login")
        logger.error("     Then run this script again.")
        logger.error("")
        logger.error("  2. Export your Google cookies as Playwright storage state JSON:")
        logger.error("     - Install 'Cookie-Editor' browser extension")
        logger.error("     - Go to google.com while logged in")
        logger.error("     - Export cookies in JSON format")
        logger.error("     - Format as: {\"cookies\": [...], \"origins\": []}")
        logger.error("     - Run: export NOTEBOOKLM_AUTH_JSON='<json_content>'")
        logger.error("     Then run this script again.")
        sys.exit(1)

    logger.info("")
    logger.info("=" * 60)
    logger.info("Daily source update completed successfully!")


if __name__ == "__main__":
    asyncio.run(main())
