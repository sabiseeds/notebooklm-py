#!/usr/bin/env python3
"""Daily update script - adds latest news about IKI Village, An Khai Hung,
and HCMC real estate market as sources to two NotebookLM notebooks.

Usage:
    python scripts/daily_update_notebooks.py

Authentication:
    Run `notebooklm login` first, OR set NOTEBOOKLM_AUTH_JSON env var with
    a Playwright storage state JSON for CI/CD use.

    Example (CI/CD):
        export NOTEBOOKLM_AUTH_JSON='{"cookies":[...],"origins":[]}'
        python scripts/daily_update_notebooks.py
"""

import asyncio
import logging
import sys
from datetime import date

from notebooklm.client import NotebookLMClient

logging.basicConfig(level=logging.INFO, format="%(levelname)s: %(message)s")
log = logging.getLogger(__name__)

# --- Notebook IDs ---
NOTEBOOK_IKI = "fedff7a0-887a-485c-bb52-7f7174c9c429"
NOTEBOOK_BDS = "c12f14d9-2ae4-41d5-bdcc-38843b4d0498"

TODAY = date.today().isoformat()

# ---------------------------------------------------------------------------
# Sources: IKI Village & An Khai Hung (Notebook 1)
# ---------------------------------------------------------------------------

IKI_URLS = [
    # Official project page
    "https://ankhaihung.vn/du-an/iki-vn/",
    # Groundbreaking ceremony news (April 17, 2026)
    "https://dantri.com.vn/bat-dong-san/du-an-iki-village-mat-tien-vanh-dai-3-tphcm-chinh-thuc-khoi-cong-20260417214111369.htm",
    "https://vnexpress.net/vanh-dai-3-tp-hcm-tao-loi-the-cho-can-ho-iki-village-5066388.html",
    "https://vietnamnet.vn/khoi-cong-du-an-iki-village-tai-cua-ngo-phia-dong-tp-hcm-2507810.html",
    "https://vir.com.vn/an-khai-hung-launches-iki-village-residential-project-in-ho-chi-minh-city-150942.html",
    "https://news.laodong.vn/ldt/thi-truong/an-khai-hung-khoi-cong-iki-village-he-sinh-thai-an-tru-thinh-vuong-1687010.ldo",
    "https://thitruongtaichinhtiente.vn/an-khai-hung-khoi-cong-iki-village-tai-mat-tien-vanh-dai-3-82235.html",
    "https://thuonggiaonline.vn/an-khai-hung-khoi-cong-du-an-iki-village-tai-khu-dong-tp-ho-chi-minh-post569603.html",
    "https://doanhnghiepkinhtexanh.vn/an-khai-hung-khoi-cong-du-an-iki-village-bo-sung-nguon-cung-can-ho-song-xanh-tai-khu-dong-tphcm-a47167.html",
    "https://nhipcaudautu.vn/su-kien-doanh-nghiep/an-khai-hung-khoi-cong-iki-village-he-sinh-thai-an-tru-thinh-vuong-3364886/",
    "https://vccinews.vn/news/63142/an-khai-hung-khoi-cong-iki-village-he-sinh-thai-%E2%80%9Can-tru-%E2%80%93-thinh-vuong%E2%80%9D.html",
    "https://cafeland.vn/du-an/iki-village-du-an-can-ho-tai-tphcm-5359.html",
    "https://robbreport.com.vn/an-khai-hung-khoi-cong-iki-village-he-sinh-thai-an-tru-thinh-vuong",
    "https://thethao.sggp.org.vn/an-khai-hung-khoi-cong-iki-village-he-sinh-thai-an-tru-thinh-vuong-post849090.html",
    "https://nudoanhnhan.net/an-khai-hung-khoi-cong-iki-village-he-sinh-thai-an-tru-thinh-vuong.html",
    "https://tcdulichtphcm.vn/tin-trong-nuoc/khoi-cong-du-an-iki-village-tai-mat-tien-vanh-dai-3-c6a112273.html",
    "https://giadinhonline.vn/iki-village-noi-thien-nhien-cham-ngo-binh-yen-o-lai-d211809.html",
    "https://www.bachy-soletanche.vn/en/strategic-partnership-signing-ceremony-for-iki-village-crafting-enduring-values/",
]

IKI_SUMMARY = f"""# Tổng hợp thông tin IKI Village & An Khải Hưng - Cập nhật {TODAY}

## Về Chủ Đầu Tư An Khải Hưng

**Công ty Cổ phần Đầu tư An Khải Hưng** (An Khai Hung Investment JSC):
- Thành lập: 2017
- Trụ sở: L17-11, Tầng 17, Tòa nhà Vincom Center, 72 Lê Thánh Tôn, Phường Bến Nghé, TP.HCM
- Người đại diện pháp lý: Ông Huỳnh Trọng Nghĩa
- Lĩnh vực: Bất động sản, quản lý quyền sử dụng đất

## Dự Án IKI Village

**Thông tin cơ bản:**
- Địa điểm: Phường Long Phước, TP. Thủ Đức, TP.HCM (khu Đông TPHCM)
- Diện tích khu đất: 5,1 ha
- Số tòa tháp: 2 tòa
- Tổng số căn hộ: 424 căn (mỗi căn có vườn xanh riêng)
- Mặt tiền: Vành đai 3 TP.HCM; hai mặt giáp sông Tắc và kênh Trâu Trâu

**Tiến độ:**
- Khởi công: 17/04/2026
- Dự kiến mở bán: Quý III/2026
- Dự kiến bàn giao: Quý I/2028 (bàn giao hoàn thiện cả vườn, bếp, phòng tắm, nội thất gắn tường cao cấp)

**Điểm nổi bật:**
- 100% căn hộ có vườn xanh riêng (trải nghiệm "biệt thự trên không")
- Hơn 90% căn hộ hướng sông
- Công viên cảnh quan ven sông rộng ~1ha (thiết kế bởi Belt Collins)
- Tiện ích: sky bridge, energy garden, knowledge forest, sunset hill, dual-view lake
- Mô hình sống wellness: tích hợp dịch vụ y tế, oxygen therapy, light therapy

**Kết nối hạ tầng:**
- Trực tiếp kết nối Vành đai 3 TP.HCM (qua nút giao Gò Công)
- Dễ dàng đi đến: trung tâm TP.HCM, sân bay Long Thành, các KCN phía Nam

**Đối tác chiến lược:**
- Bachy Soletanche Vietnam (đối tác xây dựng nền móng)

## Nguồn tin tham khảo (cập nhật {TODAY})

- Báo Dân Trí: Khởi công IKI Village mặt tiền Vành đai 3
- VnExpress: Vành đai 3 tạo lợi thế cho IKI Village
- Vietnam Investment Review (VIR): An Khai Hung launches IKI Village
- Nhịp Cầu Đầu Tư: An Khải Hưng khởi công IKI Village
- CafeLand: Tổng quan dự án IKI Village
- VietnamNet: Khởi công IKI Village cửa ngõ phía Đông TP.HCM
"""

# ---------------------------------------------------------------------------
# Sources: HCMC Real Estate Market (Notebook 2)
# ---------------------------------------------------------------------------

BDS_URLS = [
    # Analysis reports
    "https://nhandan.vn/quy-ii2026-thi-truong-bat-dong-san-se-don-lan-song-nguon-cung-moi-post955878.html",
    "https://nhandan.vn/tai-can-bang-thi-truong-can-ho-thanh-pho-ho-chi-minh-post968042.html",
    "https://baodauthau.vn/bat-dong-san-tphcm-quy-i2026-thanh-khoan-suy-yeu-thi-truong-tu-sang-loc-post196963.html",
    "https://cafef.vn/thi-truong-bat-dong-san-quy-i-2026-phuc-hoi-nguon-cung-buoc-vao-chu-ky-sang-loc-188260421080524436.chn",
    "https://thoibaotaichinhvietnam.vn/thi-truong-bat-dong-san-2026-mo-cua-chu-ky-moi-nhung-sang-loc-manh-193248.html",
    "https://thoibaotaichinhvietnam.vn/ha-tang-va-chinh-sach-dinh-hinh-chu-ky-tang-truong-moi-cua-bat-dong-san-195697.html",
    "https://ttbc-hcm.gov.vn/da-dang-phan-khuc-thi-truong-nha-o-tai-thanh-pho-ho-chi-minh-1021138.html",
    "https://tuoitrethudo.vn/du-bao-thi-truong-bat-dong-san-tp-ho-chi-minh-va-vung-can-298747.html",
    # International analysis
    "https://www.cushmanwakefield.com/en/vietnam/insights/ho-chi-minh-city-marketbeat/residential-marketbeat",
    "https://www.cushmanwakefield.com/en/vietnam/news/2026/01/q4-2025-hcmc-residential-marketbeat-report",
    "https://theinvestor.vn/hcmc-apartment-prices-skyrocket-d14631.html",
    "https://theinvestor.vn/hcmc-real-estate-market-enters-new-development-cycle-d18012.html",
    "https://en.vneconomy.vn/three-scenarios-for-the-real-estate-market-in-q22026.htm",
    "https://www.vietnam.vn/en/gia-can-ho-tphcm-lap-dinh-gan-200-trieu-dong-m2-nguoi-mua-cho-doi-va-quan-sat",
    "https://www.vietnam.vn/en/thi-truong-bat-dong-san-tp-ho-chi-minh-ky-vong-khoi-sac-giai-doan-cuoi-2025-2026",
    # Listing portals (market data)
    "https://batdongsan.com.vn/ban-can-ho-chung-cu-tp-hcm",
    "https://www.nhatot.com/mua-ban-can-ho-chung-cu-tp-ho-chi-minh",
]

BDS_SUMMARY = f"""# Tổng hợp thị trường bất động sản chung cư TP.HCM - Cập nhật {TODAY}

## Tổng Quan Thị Trường 2026

### Giá Cả (Quý I/2026)
- **Giá sơ cấp trung bình:** ~71 triệu VNĐ/m² (tăng 11% theo năm, +4,4% so với quý trước)
- **Giá cao cấp khu trung tâm:** 120–140 triệu VNĐ/m²
- **Giá đỉnh ghi nhận:** gần 200 triệu VNĐ/m² (khu trung tâm)
- **Giá USD:** ~7.300 USD/m² (tăng 19% QoQ, 53% YoY)
- **Giá thứ cấp trung bình (toàn TP):** 3,69 tỷ/căn (dao động 2,5–25,9 tỷ)
- **Giá thuê trung bình:** ~6,8 triệu VNĐ/tháng (dao động 5–20 triệu)

### Nguồn Cung
- **Quý I/2026:** ~3.840 căn hộ mở bán mới, tăng 93% so cùng kỳ 2025
- **Quý II/2026:** ~14 dự án dự kiến mở bán, nguồn cung tăng 30–40%
- **Cả năm 2026:** dự kiến tăng gấp đôi so 2025, ~60% từ khu phía Đông
- **Phân bổ địa lý:** ~98% nguồn cung mới ở vùng ven (Can Giờ, Bình Chánh, Nhà Bè, Q.12)

### Thanh Khoản & Hấp Thụ
- Quý I/2026: thanh khoản suy yếu, thị trường "tự sàng lọc"
- Tỷ lệ hấp thụ dự báo Quý II/2026: 30–40%
- Nhu cầu tìm mua BĐS TP.HCM (cũ) tăng 4%, TP.HCM mới tăng 1%

### Lãi Suất & Tín Dụng
- Lãi suất cho vay mua nhà: ~11–12%/năm (sau giai đoạn ưu đãi)
- Chính sách kiểm soát tín dụng BĐS ngân hàng thắt chặt hơn

## Phân Tích Phân Khúc

### Cao Cấp & Hạng Sang
- Tập trung khu vực trung tâm: Q.1, Q.3, Bình Thạnh
- Giá: 120–200 triệu VNĐ/m²
- Dự án tiêu biểu: Vinhomes Green Paradise Can Giờ, Sola Villas - The Global City

### Trung Cấp
- Khu vực vùng ven và đô thị vệ tinh (Bình Dương, Đồng Nai)
- Duy trì thanh khoản tốt nhờ giá dễ tiếp cận

### Nhà Ở Xã Hội
- Đang đón dòng vốn mới từ chính sách hỗ trợ
- Nhu cầu cao nhưng nguồn cung còn hạn chế

## Xu Hướng Đáng Chú Ý

1. **Dịch chuyển cầu về vùng ven:** Giá trung tâm quá cao đẩy người mua ra ngoại ô
2. **Mega-project Can Giờ:** Vinhomes quy mô 2.870ha, ~64.000 căn
3. **Hạ tầng định hình giá:** Vành đai 3, metro tạo lợi thế cho khu Đông và Nam
4. **Người mua thận trọng hơn:** Ưu tiên pháp lý minh bạch, nhu cầu ở thực
5. **Tái cân bằng chu kỳ:** Thị trường bước vào giai đoạn sàng lọc, không còn tăng nóng

## Ba Kịch Bản Quý II/2026

| Kịch bản | Nguồn cung | Giá | Lãi suất | Hấp thụ |
|----------|-----------|-----|----------|---------|
| Tích cực | +40% | +5% | 10% | 40% |
| Cơ sở | +30% | +3% | 11% | 35% |
| Thận trọng | +20% | +2% | 12% | 30% |

## Nguồn Tin (cập nhật {TODAY})

- Báo Nhân Dân: Quý II/2026 đón sóng nguồn cung mới; Tái cân bằng thị trường căn hộ TPHCM
- CafeF: Thị trường BĐS Quý I/2026 - phục hồi nguồn cung, chu kỳ sàng lọc
- Báo Đấu Thầu: Thanh khoản suy yếu Quý I/2026
- Thời báo Tài chính VN: Chu kỳ mới 2026; Hạ tầng và chính sách định hình tăng trưởng
- Cushman & Wakefield: HCMC Residential MarketBeat
- The Investor: HCMC apartment prices skyrocket; New development cycle
- VnEconomy: Three scenarios for Q2/2026 real estate market
- Vietnam.vn: Giá căn hộ TPHCM lập đỉnh gần 200 triệu đồng/m²
"""


async def add_sources_to_notebook(
    client: NotebookLMClient,
    notebook_id: str,
    notebook_name: str,
    urls: list[str],
    summary_text: str,
    summary_title: str,
) -> None:
    """Add URL sources and a text summary to a notebook."""
    log.info("=== %s (ID: %s) ===", notebook_name, notebook_id)

    # 1. Add compiled text summary first
    log.info("Adding text summary: %s", summary_title)
    try:
        src = await client.sources.add_text(notebook_id, summary_text, title=summary_title)
        log.info("  ✓ Text summary added: %s", src.id)
    except Exception as exc:
        log.warning("  ✗ Failed to add text summary: %s", exc)

    # 2. Add individual URL sources
    log.info("Adding %d URL sources...", len(urls))
    for url in urls:
        try:
            src = await client.sources.add_url(notebook_id, url)
            log.info("  ✓ %s -> %s", url[:80], src.id)
        except Exception as exc:
            log.warning("  ✗ %s : %s", url[:80], exc)


async def main() -> None:
    log.info("NotebookLM Daily Update - %s", TODAY)
    log.info("Connecting to NotebookLM...")

    try:
        async with await NotebookLMClient.from_storage() as client:
            # Notebook 1: IKI Village & An Khai Hung
            await add_sources_to_notebook(
                client,
                notebook_id=NOTEBOOK_IKI,
                notebook_name="IKI Village & An Khải Hưng",
                urls=IKI_URLS,
                summary_text=IKI_SUMMARY,
                summary_title=f"[{TODAY}] Tổng hợp IKI Village & An Khải Hưng",
            )

            # Notebook 2: HCMC Real Estate Market
            await add_sources_to_notebook(
                client,
                notebook_id=NOTEBOOK_BDS,
                notebook_name="Thị trường BĐS TP.HCM",
                urls=BDS_URLS,
                summary_text=BDS_SUMMARY,
                summary_title=f"[{TODAY}] Tổng hợp thị trường chung cư TP.HCM",
            )

    except FileNotFoundError:
        log.error(
            "Authentication not found.\n"
            "Please authenticate first:\n"
            "  Option 1 (local): notebooklm login\n"
            "  Option 2 (CI/CD): export NOTEBOOKLM_AUTH_JSON='<storage_state_json>'\n"
            "\n"
            "To get storage state JSON from a logged-in machine:\n"
            "  cat ~/.notebooklm/profiles/default/storage_state.json"
        )
        sys.exit(1)
    except Exception as exc:
        log.error("Unexpected error: %s", exc)
        raise

    log.info("Done! Sources added to both notebooks.")


if __name__ == "__main__":
    asyncio.run(main())
