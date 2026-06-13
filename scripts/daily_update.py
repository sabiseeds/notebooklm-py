"""Daily update script: add latest news sources to NotebookLM notebooks.

Notebooks:
  1. IKI Village / An Khai Hung: fedff7a0-887a-485c-bb52-7f7174c9c429
  2. BĐS TP.HCM: c12f14d9-2ae4-41d5-bdcc-38843b4d0498

Usage:
    python scripts/daily_update.py

Authentication:
    Requires NOTEBOOKLM_AUTH_JSON env var OR storage_state.json at
    ~/.notebooklm/profiles/default/storage_state.json

    To export auth from local machine:
        cat ~/.notebooklm/profiles/default/storage_state.json
    Then set in remote:
        export NOTEBOOKLM_AUTH_JSON='<paste json here>'
"""

import asyncio
import datetime
import json
import logging
import os
import sys
from pathlib import Path

# Ensure the notebooklm package is importable
sys.path.insert(0, str(Path(__file__).parent.parent / "src"))

from notebooklm import NotebookLMClient

logging.basicConfig(level=logging.INFO, format="%(levelname)s: %(message)s")
logger = logging.getLogger(__name__)

# ─── Notebook IDs ────────────────────────────────────────────────────────────
NB_IKI = "fedff7a0-887a-485c-bb52-7f7174c9c429"   # IKI Village / An Khai Hung
NB_BDS = "c12f14d9-2ae4-41d5-bdcc-38843b4d0498"   # BĐS TP.HCM

# ─── Sources for Notebook 1: IKI Village & An Khai Hung ─────────────────────
IKI_URLS = [
    "https://thuonggiaonline.vn/an-khai-hung-khoi-cong-du-an-iki-village-tai-khu-dong-tp-ho-chi-minh-post569603.html",
    "https://vir.com.vn/an-khai-hung-launches-iki-village-residential-project-in-ho-chi-minh-city-150942.html",
    "https://cafeland.vn/du-an/iki-village-du-an-can-ho-tai-tphcm-5359.html",
    "https://nhipcaudautu.vn/su-kien-doanh-nghiep/an-khai-hung-khoi-cong-iki-village-he-sinh-thai-an-tru-thinh-vuong-3364886/",
    "https://thitruongtaichinhtiente.vn/an-khai-hung-khoi-cong-iki-village-tai-mat-tien-vanh-dai-3-82235.html",
    "https://tcdulichtphcm.vn/tin-trong-nuoc/khoi-cong-du-an-iki-village-tai-mat-tien-vanh-dai-3-c6a112273.html",
    "https://vietnamnet.vn/khoi-cong-du-an-iki-village-tai-cua-ngo-phia-dong-tp-hcm-2507810.html",
    "https://baoquocte.vn/chinh-thuc-khoi-cong-du-an-iki-village-383033.html",
    "https://baovanhoa.vn/kinh-te/vanh-dai-3-mo-truc-ket-noi-iki-village-dinh-hinh-an-tru-thinh-vuong-222256.html",
    "https://robbreport.com.vn/an-khai-hung-khoi-cong-iki-village-he-sinh-thai-an-tru-thinh-vuong",
    "https://nudoanhnhan.net/an-khai-hung-khoi-cong-iki-village-he-sinh-thai-an-tru-thinh-vuong.html",
]

IKI_TEXT_SUMMARY = """\
# Tổng hợp thông tin IKI Village & An Khải Hưng – Tháng 6/2026

**Nguồn:** Tổng hợp từ Thương gia Online, VIR, CafeLand, Nhịp cầu Đầu tư, VietnamNet, Báo Quốc tế, Báo Văn Hóa, Robb Report.
**Ngày cập nhật:** {date}

## Dự án IKI Village
- **Chủ đầu tư:** An Khải Hưng
- **Vị trí:** Mặt tiền đường Lò Lu kéo dài, phường Long Phước, TP. Hồ Chí Minh; giáp Vành đai 3; cửa ngõ phía Đông TP.HCM
- **Quy mô:** ~5,1 ha; 2 tòa tháp; tổng 424 căn hộ
- **Đặc điểm nổi bật:** 100% căn hộ có vườn riêng; trung tâm wellness tích hợp (buồng oxy, liệu pháp ánh sáng); 3 mặt giáp sông
- **Khởi công:** 17/4/2026; đang thi công cọc bê tông & tường vây
- **Mở bán dự kiến:** Quý 3/2026
- **Bàn giao:** Quý 1/2028 (hoàn thiện đầy đủ nội thất)
- **Tầm nhìn:** "An trú – Thịnh vượng" – ưu tiên chất lượng sống, thiết kế lấy con người làm trung tâm

## An Khải Hưng
- Là chủ đầu tư IKI Village, dự án căn hộ vườn tiên phong tại khu Đông TP.HCM
- Định hướng phát triển bất động sản tích hợp hệ sinh thái chăm sóc sức khỏe
""".format(date=datetime.date.today().isoformat())

# ─── Sources for Notebook 2: BĐS TP.HCM ─────────────────────────────────────
BDS_URLS = [
    "https://vneconomy.vn/thi-truong-bat-dong-san-2026-ha-noi-on-dinh-tphcm-tang-toc.htm",
    "https://thoibaotaichinhvietnam.vn/thi-truong-bat-dong-san-2026-mo-cua-chu-ky-moi-nhung-sang-loc-manh-193248.html",
    "https://nhipsongkinhdoanh.vn/thi-truong-bat-dong-san-tp--ho-chi-minh-co-cau-phan-khuc-can-ho-thay-doi-da-dang-hon-27784.htm",
    "https://tapchikinhtetaichinh.vn/thi-truong-can-ho-chung-cu-quy-i2026-lech-cung-can-ho-hang-a-ap-dao-153950.html",
    "https://nhandan.vn/tai-can-bang-thi-truong-can-ho-thanh-pho-ho-chi-minh-post968042.html",
    "https://nhandan.vn/quy-ii2026-thi-truong-bat-dong-san-se-don-lan-song-nguon-cung-moi-post955878.html",
    "https://cafef.vn/tphcm-siet-xay-moi-chung-cu-cao-tang-o-trung-tam-giai-doan-toi-se-khong-con-la-cuoc-choi-mua-o-dau-cung-tang-188260513105916994.chn",
    "https://cafef.vn/tphcm-gia-can-ho-van-rat-cao-khu-vuc-trung-tam-len-toi-278-trieu-dong-m-188260424064516877.chn",
    "https://nhipsongnhadat.vn/mxh/bung-no-nguon-cung-can-ho-dong-bac-tp-hcm-tu-quy-ii-2026-gia-tren-60-trieu-m2.html",
    "https://cafef.vn/gia-chung-cu-tphcm-tiep-tuc-tang-bat-chap-lai-suat-cao-vi-mot-ly-do-dac-biet-188260407143006378.chn",
]

BDS_TEXT_SUMMARY = """\
# Tổng hợp thị trường bất động sản chung cư TP. Hồ Chí Minh – Tháng 6/2026

**Nguồn:** Tổng hợp từ VnEconomy, Thời báo Tài chính Việt Nam, Nhịp sống Kinh doanh, Tạp chí KTTC, Nhân Dân, CafEF, Nhịp sống Nhà đất.
**Ngày cập nhật:** {date}

## Tổng quan thị trường

- TP.HCM đang trong giai đoạn **điều chỉnh**, giá sơ cấp cao nhưng có xu hướng chững lại
- Nguồn cung Q2/2026 dự kiến **~14 dự án** mở bán, khoảng **17.200 căn hộ** từ các đại đô thị
- **Nguồn cung Q1/2026** chỉ ~1.900 căn, tỷ lệ hấp thụ giảm xuống **40%**
- 60% nguồn cung mới tập trung tại **khu Đông** (Thủ Đức, Long An, Bình Dương)

## Giá cả & Phân khúc

- Giá sơ cấp trung bình Q1/2026: khoảng **69 triệu đồng/m²**
- Khu vực trung tâm: có dự án đạt **278 triệu đồng/m²**
- Khu Đông Bắc từ Q2/2026: **trên 60 triệu đồng/m²**
- Hơn 42% nguồn cung mới có giá **dưới 60 triệu đồng/m²**
- Tăng giá nhẹ: khoảng **1,5–2,4%/quý** – thị trường đang giữ giá ổn định

## Xu hướng & Rủi ro

- TP.HCM **siết** xây dựng chung cư cao tầng mới ở trung tâm → nguồn cung lõi tiếp tục khan hiếm
- Lãi suất vay mua nhà Q1/2026 có xu hướng **tăng** → tạo áp lực với người mua dùng đòn bẩy tài chính
- Thiếu hụt sản phẩm **bình dân/trung cấp** làm giảm tâm lý người mua so với năm 2025
- Căn hộ hạng A áp đảo (~60% nguồn cung mới) → "lệch cung" rõ rệt
- Chu kỳ mới 2026 mở cửa nhưng có **sàng lọc mạnh**: chỉ dự án pháp lý tốt, vị trí đắc địa mới hút khách
""".format(date=datetime.date.today().isoformat())


async def add_sources_to_notebook(
    client: NotebookLMClient,
    notebook_id: str,
    notebook_name: str,
    urls: list[str],
    text_title: str,
    text_content: str,
) -> None:
    logger.info("=== Notebook: %s (%s) ===", notebook_name, notebook_id)

    # 1. Add text summary first (always works even if URLs are blocked)
    logger.info("Adding text summary: %s", text_title)
    try:
        src = await client.sources.add_text(notebook_id, text_title, text_content, wait=True)
        logger.info("  ✓ Text summary added: %s", src.id)
    except Exception as e:
        logger.warning("  ✗ Failed to add text summary: %s", e)

    # 2. Add URLs one by one (skip on error)
    for url in urls:
        logger.info("Adding URL: %s", url[:80])
        try:
            src = await client.sources.add_url(notebook_id, url, wait=False)
            logger.info("  ✓ URL added: %s", src.id)
        except Exception as e:
            logger.warning("  ✗ Failed to add URL %s: %s", url[:60], e)
        # Small delay to avoid rate limiting
        await asyncio.sleep(2)


async def main() -> None:
    logger.info("Starting daily update – %s", datetime.date.today())

    async with await NotebookLMClient.from_storage() as client:
        # Notebook 1: IKI Village & An Khai Hung
        await add_sources_to_notebook(
            client,
            NB_IKI,
            "IKI Village / An Khai Hung",
            IKI_URLS,
            f"[{datetime.date.today()}] Tổng hợp IKI Village & An Khải Hưng",
            IKI_TEXT_SUMMARY,
        )

        await asyncio.sleep(3)

        # Notebook 2: BĐS TP.HCM
        await add_sources_to_notebook(
            client,
            NB_BDS,
            "BĐS TP.HCM",
            BDS_URLS,
            f"[{datetime.date.today()}] Tổng hợp thị trường BĐS chung cư TP.HCM",
            BDS_TEXT_SUMMARY,
        )

    logger.info("Daily update complete.")


if __name__ == "__main__":
    asyncio.run(main())
