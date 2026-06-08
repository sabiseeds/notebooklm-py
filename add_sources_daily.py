"""
Script cập nhật thông tin hàng ngày vào 2 notebooks NotebookLM:
1. IKI Village & An Khải Hưng (fedff7a0-887a-485c-bb52-7f7174c9c429)
2. Bất động sản TP HCM (c12f14d9-2ae4-41d5-bdcc-38843b4d0498)

Cách dùng:
    python add_sources_daily.py

Xác thực:
    # Cách 1: Login lần đầu (cần chạy trên máy có browser)
    notebooklm login

    # Cách 2: Dùng NOTEBOOKLM_AUTH_JSON env var (phù hợp cho cloud/CI)
    export NOTEBOOKLM_AUTH_JSON='<nội dung storage_state.json>'
    python add_sources_daily.py
"""

import asyncio
import logging
from datetime import date

from notebooklm import NotebookLMClient

logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(message)s")
logger = logging.getLogger(__name__)

# Notebook IDs
NOTEBOOK_IKI = "fedff7a0-887a-485c-bb52-7f7174c9c429"
NOTEBOOK_BDS = "c12f14d9-2ae4-41d5-bdcc-38843b4d0498"

TODAY = date.today().strftime("%Y-%m-%d")

# ─── Notebook 1: IKI Village & An Khải Hưng ───────────────────────────────────

URLS_IKI = [
    # Báo Dân trí - Khởi công IKI Village mặt tiền Vành đai 3
    "https://dantri.com.vn/bat-dong-san/du-an-iki-village-mat-tien-vanh-dai-3-tphcm-chinh-thuc-khoi-cong-20260417214111369.htm",
    # Báo Tuổi trẻ - TP HCM có dự án đưa sân vườn xanh vào 100% căn hộ
    "https://tuoitre.vn/lan-dau-tien-tp-hcm-co-du-an-bat-dong-san-dua-san-vuon-xanh-vao-100-can-ho-20260417132829381.htm",
    # VnExpress - Vành đai 3 tạo lợi thế cho căn hộ IKI Village
    "https://vnexpress.net/vanh-dai-3-tp-hcm-tao-loi-the-cho-can-ho-iki-village-5066388.html",
    # VietnamNet - Khởi công IKI Village cửa ngõ phía Đông TP HCM
    "https://vietnamnet.vn/khoi-cong-du-an-iki-village-tai-cua-ngo-phia-dong-tp-hcm-2507810.html",
    # Nhịp cầu Đầu tư - An Khải Hưng khởi công IKI Village
    "https://nhipcaudautu.vn/su-kien-doanh-nghiep/an-khai-hung-khoi-cong-iki-village-he-sinh-thai-an-tru-thinh-vuong-3364886/",
    # Thị trường Tài chính Tiền tệ
    "https://thitruongtaichinhtiente.vn/an-khai-hung-khoi-cong-iki-village-tai-mat-tien-vanh-dai-3-82235.html",
    # Vietnam Investment Review (English)
    "https://vir.com.vn/an-khai-hung-launches-iki-village-residential-project-in-ho-chi-minh-city-150942.html",
    # VCCI News
    "https://vccinews.vn/news/63142/an-khai-hung-khoi-cong-iki-village-he-sinh-thai-an-tru-thinh-vuong.html",
    # Robb Report Vietnam
    "https://robbreport.com.vn/an-khai-hung-khoi-cong-iki-village-he-sinh-thai-an-tru-thinh-vuong",
    # Báo Văn hóa
    "https://baovanhoa.vn/kinh-te/vanh-dai-3-mo-truc-ket-noi-iki-village-dinh-hinh-an-tru-thinh-vuong-222256.html",
    # Báo Quốc tế
    "https://baoquocte.vn/chinh-thuc-khoi-cong-du-an-iki-village-383033.html",
    # Doanh nghiệp Kinh tế Xanh
    "https://doanhnghiepkinhtexanh.vn/an-khai-hung-khoi-cong-du-an-iki-village-bo-sung-nguon-cung-can-ho-song-xanh-tai-khu-dong-tphcm-a47167.html",
    # Tạp chí Du lịch TP HCM
    "https://tcdulichtphcm.vn/tin-trong-nuoc/khoi-cong-du-an-iki-village-tai-mat-tien-vanh-dai-3-c6a112273.html",
    # Thương gia Online
    "https://thuonggiaonline.vn/an-khai-hung-khoi-cong-du-an-iki-village-tai-khu-dong-tp-ho-chi-minh-post569603.html",
    # Thể thao SGGP
    "https://thethao.sggp.org.vn/an-khai-hung-khoi-cong-iki-village-he-sinh-thai-an-tru-thinh-vuong-post849090.html",
    # Laodong.vn tiếng Anh
    "https://news.laodong.vn/ldt/thi-truong/an-khai-hung-khoi-cong-iki-village-he-sinh-thai-an-tru-thinh-vuong-1687010.ldo",
    # Website chính thức An Khải Hưng
    "https://ankhaihung.vn/du-an/iki-vn/",
]

SUMMARY_IKI = f"""CẬP NHẬT HÀNG NGÀY - {TODAY}

IKI VILLAGE & AN KHẢI HƯNG - TÓM TẮT THÔNG TIN MỚI NHẤT

=== TỔNG QUAN DỰ ÁN IKI VILLAGE ===

Chủ đầu tư: Công ty Cổ phần Đầu tư An Khải Hưng (An Khai Hung Investment JSC)
Dự án: IKI VILLAGE
Địa điểm: Đường Lò Lu kéo dài, Phường Long Phước, TP Thủ Đức (Khu Đông TP.HCM)
Mặt tiền: Vành đai 3 TP.HCM

=== QUY MÔ & ĐẶC ĐIỂM ===

- Diện tích: 5,1 héc-ta
- Quy mô: 2 tòa tháp, 424 căn hộ
- Đặc điểm độc đáo: 100% căn hộ có sân vườn riêng tư - lần đầu tiên tại TP.HCM
- Hơn 90% căn hộ có view sông (mặt tiền sông Tắc và rạch Trâu Trảu)
- Hệ sinh thái sức khỏe: Trung tâm wellness, buồng oxy, liệu pháp ánh sáng, detox

=== VỊ TRÍ & HẠ TẦNG ===

- Tiếp giáp trực tiếp Vành đai 3 TP.HCM (dự kiến thông xe tháng 6/2026)
- Kết nối nhanh đến trung tâm TP.HCM, sân bay Long Thành, các khu kinh tế trọng điểm phía Nam
- Hai mặt tiền sông: Sông Tắc và Rạch Trâu Trảu

=== TIẾN ĐỘ & THỜI GIAN ===

- Ngày khởi công: 17/04/2026
- Dự kiến mở bán: Quý III/2026
- Dự kiến bàn giao: Quý I/2028 (căn hộ hoàn thiện cao cấp, kèm vườn, bếp, toilet, nội thất âm tường)

=== TRIẾT LÝ DỰ ÁN ===

"An Trú – Thịnh Vượng" - Hệ sinh thái sống kết hợp không gian xanh và chăm sóc sức khỏe toàn diện.
Xu hướng sống wellness theo tiêu chuẩn quốc tế, hướng đến cộng đồng trường thọ.

=== NGUỒN THAM KHẢO (CẬP NHẬT {TODAY}) ===

1. Báo Dân trí: https://dantri.com.vn/bat-dong-san/du-an-iki-village-mat-tien-vanh-dai-3-tphcm-chinh-thuc-khoi-cong-20260417214111369.htm
2. Báo Tuổi Trẻ: https://tuoitre.vn/lan-dau-tien-tp-hcm-co-du-an-bat-dong-san-dua-san-vuon-xanh-vao-100-can-ho-20260417132829381.htm
3. VnExpress: https://vnexpress.net/vanh-dai-3-tp-hcm-tao-loi-the-cho-can-ho-iki-village-5066388.html
4. VietnamNet: https://vietnamnet.vn/khoi-cong-du-an-iki-village-tai-cua-ngo-phia-dong-tp-hcm-2507810.html
5. Nhịp cầu Đầu tư: https://nhipcaudautu.vn/su-kien-doanh-nghiep/an-khai-hung-khoi-cong-iki-village-he-sinh-thai-an-tru-thinh-vuong-3364886/
6. Vietnam Investment Review (EN): https://vir.com.vn/an-khai-hung-launches-iki-village-residential-project-in-ho-chi-minh-city-150942.html
7. Website chính thức: https://ankhaihung.vn/du-an/iki-vn/
"""

# ─── Notebook 2: Bất động sản TP HCM ──────────────────────────────────────────

URLS_BDS = [
    # CafeF - Giá chung cư TPHCM lập đỉnh mới (tháng 6/2026)
    "https://cafef.vn/gia-chung-cu-tphcm-lai-lap-dinh-moi-18826060309464887.chn",
    # CafeF - Giá chung cư thiết lập đỉnh mới ở HN, TP.HCM và Đà Nẵng
    "https://cafef.vn/gia-chung-cu-thiet-lap-dinh-moi-o-ha-noi-tphcm-va-da-nang-thanh-khoan-cham-lai-188260412080537578.chn",
    # CafeF - Chuyên gia dự đoán giá chung cư 2026
    "https://cafef.vn/chuyen-gia-du-doan-gia-chung-cu-2026-188260128145910316.chn",
    # CafeF - BHS R&D nguồn cung chung cư 2026
    "https://cafef.vn/bhs-rd-nam-2026-nguon-cung-chung-cu-o-at-do-bo-gia-cham-dinh-roi-dung-imnha-dau-tu-nen-lam-gi-188260205094542496.chn",
    # CafeF - Thị trường chung cư HN & HCM cuối năm 2025
    "https://cafef.vn/thi-truong-chung-cu-tai-ha-noi-va-tphcm-soi-dong-cuoi-nam-xac-lap-ky-luc-moi-ve-nguon-cung-va-giao-dich-18826010714320636.chn",
    # VietnamNet - Giá căn hộ TPHCM lập đỉnh gần 200 triệu đồng/m2
    "https://vietnamnet.vn/gia-can-ho-tphcm-lap-dinh-gan-200-trieu-dong-m2-nguoi-mua-cho-doi-va-quan-sat-2522910.html",
    # Tiền Phong - Lý do giá căn hộ TPHCM tăng vọt năm 2026
    "https://tienphong.vn/ly-do-gia-can-ho-chung-cu-o-tphcm-tang-vot-nam-2026-post1813376.tpo",
    # Tiền Phong - Thị trường khi TPHCM không xây chung cư cao tầng ở trung tâm
    "https://tienphong.vn/thi-truong-ra-sao-khi-tphcm-khong-xay-chung-cu-cao-tang-o-trung-tam-post1843111.tpo",
    # Tiền Phong - 60% nguồn cung hạng A tập trung khu Đông
    "https://tienphong.vn/hon-60-nguon-cung-hang-a-tuong-lai-tap-trung-khu-dong-metro-va-do-thi-tich-hop-dang-dinh-hinh-gia-tri-bat-dong-san-moi-post1848109.tpo",
    # Tiền Phong - Địa ốc 24h: Giá căn hộ TP HCM lập đỉnh
    "https://tienphong.vn/dia-oc-24h-gia-can-ho-tp-hcm-lap-dinh-de-xuat-co-che-vuot-troi-phat-trien-nha-cho-thue-post1848720.tpo",
    # Lao Động - Dự báo bất ngờ thị trường chung cư HN và TPHCM 2026
    "https://laodong.vn/bat-dong-san/du-bao-bat-ngo-ve-thi-truong-chung-cu-ha-noi-va-tphcm-nam-2026-1637234.ldo",
    # Nhân Dân - Nguồn cung căn hộ tăng mạnh Q1/2026
    "https://nhandan.vn/quy-i2026-nguon-cung-can-ho-tang-manh-tai-ha-noi-va-thanh-pho-ho-chi-minh-post954008.html",
    # Tạp chí Kinh tế Tài chính - Thị trường căn hộ Q1/2026
    "https://tapchikinhtetaichinh.vn/thi-truong-can-ho-chung-cu-quy-i2026-lech-cung-can-ho-hang-a-ap-dao-153950.html",
    # Thời báo Tài chính - BĐS 2026 mở chu kỳ mới
    "https://thoibaotaichinhvietnam.vn/thi-truong-bat-dong-san-2026-mo-cua-chu-ky-moi-nhung-sang-loc-manh-193248.html",
    # Nhịp sống Nhà Đất - Bùng nổ nguồn cung khu Đông Bắc TPHCM
    "https://nhipsongnhadat.vn/mxh/bung-no-nguon-cung-can-ho-dong-bac-tp-hcm-tu-quy-ii-2026-gia-tren-60-trieu-m2.html",
    # 24h.com.vn - Giá chung cư TPHCM lập đỉnh
    "https://www.24h.com.vn/kinh-doanh/gia-chung-cu-tphcm-lai-lap-dinh-moi-c161a1767067.html",
    # 24h.com.vn - Giá nhà ở tăng Q1/2026
    "https://www.24h.com.vn/kinh-doanh/gia-nha-o-tang-gan-6-vat-lieu-xay-dung-tang-hon-13-ap-luc-tich-tu-trong-quy-1-2026-c161a1751169.html",
    # Tuổi Trẻ - TPHCM quyết tâm dứt điểm 28 siêu dự án BĐS
    "https://tuoitre.vn/tp-hcm-quyet-tam-dut-diem-28-sieu-du-an-bat-dong-san-kho-nhat-trong-nam-2026-20260602085339228.htm",
    # Dân Trí - TPHCM mở chiến dịch gỡ nghẽn pháp lý
    "https://dantri.com.vn/bat-dong-san/tphcm-mo-chien-dich-go-nghen-phap-ly-hang-tram-du-an-cho-hoi-sinh-20260527183904745.htm",
    # Vietnam Finance - Thị trường chung cư 2026
    "https://vietnamfinance.vn/nam-2026-thi-truong-chung-cu-se-nong-hay-lang-d139769.html",
    # Sen Vàng Data - Giá chung cư TP HCM 2026
    "https://senvangdata.com.vn/tag/gia-chung-cu-tp-hcm-2026",
]

SUMMARY_BDS = f"""CẬP NHẬT HÀNG NGÀY - {TODAY}

THỊ TRƯỜNG BẤT ĐỘNG SẢN CHUNG CƯ TP HỒ CHÍ MINH - TÓM TẮT MỚI NHẤT

=== TÌNH HÌNH GIÁ (QUÝ I-II/2026) ===

GIÁ SƠ CẤP TRUNG BÌNH:
- TP HCM: ~100 triệu đồng/m² (trung bình toàn thị trường)
- Trung tâm TP HCM: 102-150 triệu đồng/m² (cao nhất ~200 triệu đồng/m²)
- Một số dự án cao cấp: gần 7.300 USD/m² (~190 triệu đồng/m²), tăng 53% so với cùng kỳ 2025

PHÂN KHÚC GIÁ:
- Hơn 43% nguồn cung sơ cấp có giá trên 120 triệu đồng/m²
- 60%+ nguồn cung mở bán có giá dưới 60 triệu đồng/m²
- Căn hộ hạng sang/hạng A chiếm ~72% giao dịch

=== NGUỒN CUNG ===

QUÝ I/2026:
- Toàn TP HCM: ~1.900 căn hộ mới (giảm 62% so với quý trước, giảm 47% so với cùng kỳ)
- Tỷ lệ hấp thụ: 40% (giao dịch đạt 78% - hơn 3.300 sản phẩm)
- Lượng giao dịch mới: dưới 1.000 căn (giảm 74% so với quý trước, giảm 31% so với Q1/2025)

QUÝ II/2026 & DỰ BÁO CẢ NĂM:
- Khu Đông Bắc: Bùng nổ nguồn cung từ Q2/2026, giá trên 60 triệu/m²
- Khu Đông tiếp tục chiếm ~80,3% nguồn cung toàn TP HCM
- Dự kiến cả năm 2026: 27.000 - 32.000 căn hộ mới
- Riêng khu vực trung tâm: 16.000 - 17.000 căn/năm (2026-2027)

=== XU HƯỚNG THỊ TRƯỜNG ===

1. PHÂN HÓA RÕ RỆT: Căn hộ hạng A/sang áp đảo; phân khúc vừa túi tiền khan hiếm
2. KHÔNG XÂY CHUNG CƯ CAO TẦNG Ở TRUNG TÂM: TP HCM siết quy hoạch khu vực quận 1, 3
3. KHU ĐÔNG LÀ TÂM ĐIỂM: Metro, Vành đai 3, đô thị tích hợp thúc đẩy BĐS phía Đông
4. DÂN DỊ CHUYỂN RA VỆ TINH: Bình Dương, Bà Rịa-Vũng Tàu hút người mua nhờ giá dễ tiếp cận
5. PHÁP LÝ DỰ ÁN: TP HCM đang tháo gỡ 28 "siêu dự án" khó + hàng trăm dự án tồn đọng

=== CHÍNH SÁCH & PHÁP LÝ ===

- Nghị quyết 29/2026/QH16 (24/4/2026): Cơ chế đặc thù xử lý vi phạm đất đai, tháo gỡ dự án tồn đọng
- TP HCM mở chiến dịch gỡ nghẽn pháp lý (tháng 5/2026) cho hàng trăm dự án
- Khu vực trung tâm (Quận 1, 3...): Siết xây dựng chung cư cao tầng
- Yêu cầu công khai nguồn thu phần diện tích chung tại chung cư

=== CÁC KHU VỰC NỔI BẬT ===

- Phường Đa Kao, Bình Trưng, Long Bình: Neo giá cao nhất Q1/2026
- Khu Đông (TP Thủ Đức): Chiếm 80%+ nguồn cung, nhiều dự án mới
- Khu Đông Bắc: Bùng nổ từ Q2/2026 (giá 60+ triệu/m²)
- Vệ tinh (Bình Dương, BR-VT): Tăng trưởng nguồn cung, giá hợp lý

=== NGUỒN THAM KHẢO (CẬP NHẬT {TODAY}) ===

1. CafeF - Giá TPHCM lập đỉnh: https://cafef.vn/gia-chung-cu-tphcm-lai-lap-dinh-moi-18826060309464887.chn
2. CafeF - Thiết lập đỉnh mới HN/HCM/ĐN: https://cafef.vn/gia-chung-cu-thiet-lap-dinh-moi-o-ha-noi-tphcm-va-da-nang-thanh-khoan-cham-lai-188260412080537578.chn
3. VietnamNet - Căn hộ gần 200 triệu/m²: https://vietnamnet.vn/gia-can-ho-tphcm-lap-dinh-gan-200-trieu-dong-m2-nguoi-mua-cho-doi-va-quan-sat-2522910.html
4. Tiền Phong - Lý do giá tăng vọt: https://tienphong.vn/ly-do-gia-can-ho-chung-cu-o-tphcm-tang-vot-nam-2026-post1813376.tpo
5. Nhân Dân - Nguồn cung Q1/2026: https://nhandan.vn/quy-i2026-nguon-cung-can-ho-tang-manh-tai-ha-noi-va-thanh-pho-ho-chi-minh-post954008.html
6. Lao Động - Dự báo 2026: https://laodong.vn/bat-dong-san/du-bao-bat-ngo-ve-thi-truong-chung-cu-ha-noi-va-tphcm-nam-2026-1637234.ldo
7. Tuổi Trẻ - 28 siêu dự án: https://tuoitre.vn/tp-hcm-quyet-tam-dut-diem-28-sieu-du-an-bat-dong-san-kho-nhat-trong-nam-2026-20260602085339228.htm
8. Dân Trí - Gỡ nghẽn pháp lý: https://dantri.com.vn/bat-dong-san/tphcm-mo-chien-dich-go-nghen-phap-ly-hang-tram-du-an-cho-hoi-sinh-20260527183904745.htm
"""


async def add_sources_to_notebook(
    client: NotebookLMClient,
    notebook_id: str,
    urls: list[str],
    text_summary: str,
    notebook_name: str,
) -> None:
    """Thêm URLs và text summary vào một notebook."""
    logger.info("=== %s (ID: %s) ===", notebook_name, notebook_id)

    # Thêm text summary trước (không bị block bởi bot protection)
    logger.info("Thêm text summary...")
    try:
        src = await client.sources.add_text(
            notebook_id,
            title=f"Tóm tắt cập nhật {TODAY}",
            text=text_summary,
        )
        logger.info("✓ Text summary đã thêm: %s", src.id)
    except Exception as e:
        logger.error("✗ Lỗi thêm text: %s", e)

    # Thêm từng URL
    success = 0
    failed = []
    for url in urls:
        try:
            src = await client.sources.add_url(notebook_id, url, wait=False)
            logger.info("✓ URL thêm thành công: %s", url[:80])
            success += 1
        except Exception as e:
            logger.warning("✗ Lỗi URL %s: %s", url[:60], e)
            failed.append(url)

    logger.info(
        "Kết quả %s: %d/%d URLs thành công", notebook_name, success, len(urls)
    )
    if failed:
        logger.warning("URLs thất bại:\n%s", "\n".join(f"  - {u}" for u in failed))


async def main() -> None:
    logger.info("Bắt đầu cập nhật nguồn thông tin ngày %s", TODAY)

    async with await NotebookLMClient.from_storage() as client:
        # Notebook 1: IKI Village & An Khải Hưng
        await add_sources_to_notebook(
            client,
            NOTEBOOK_IKI,
            URLS_IKI,
            SUMMARY_IKI,
            "IKI Village & An Khải Hưng",
        )

        # Notebook 2: Bất động sản TP HCM
        await add_sources_to_notebook(
            client,
            NOTEBOOK_BDS,
            URLS_BDS,
            SUMMARY_BDS,
            "Bất động sản TP HCM",
        )

    logger.info("Hoàn thành cập nhật!")


if __name__ == "__main__":
    asyncio.run(main())
