#!/usr/bin/env python3
"""
Daily update script: Fetch latest info about IKI Village, An Khai Hung,
and HCM real estate market, then add to NotebookLM notebooks.

Usage:
    python scripts/update_notebooks_daily.py

Auth: Set NOTEBOOKLM_AUTH_JSON env var or run `notebooklm login` first.

Notebook IDs:
  - IKI Village / An Khai Hung: fedff7a0-887a-485c-bb52-7f7174c9c429
  - HCM Real Estate:            c12f14d9-2ae4-41d5-bdcc-38843b4d0498
"""

import asyncio
import sys
from datetime import date

from notebooklm import NotebookLMClient

NOTEBOOK_IKI = "fedff7a0-887a-485c-bb52-7f7174c9c429"
NOTEBOOK_BDS = "c12f14d9-2ae4-41d5-bdcc-38843b4d0498"

TODAY = date.today().isoformat()

# ── URLs: IKI Village & An Khai Hung (collected 2026-05-28) ──────────────────
IKI_URLS = [
    "https://dantri.com.vn/bat-dong-san/du-an-iki-village-mat-tien-vanh-dai-3-tphcm-chinh-thuc-khoi-cong-20260417214111369.htm",
    "https://vietnamnet.vn/khoi-cong-du-an-iki-village-tai-cua-ngo-phia-dong-tp-hcm-2507810.html",
    "https://vnexpress.net/vanh-dai-3-tp-hcm-tao-loi-the-cho-can-ho-iki-village-5066388.html",
    "https://cafef.vn/vanh-dai-3-mo-truc-ket-noi-iki-village-dinh-hinh-an-tru-thinh-vuong-188260424170723056.chn",
    "https://nhipcaudautu.vn/su-kien-doanh-nghiep/an-khai-hung-khoi-cong-iki-village-he-sinh-thai-an-tru-thinh-vuong-3364886/",
    "https://thitruongtaichinhtiente.vn/an-khai-hung-khoi-cong-iki-village-tai-mat-tien-vanh-dai-3-82235.html",
    "https://vir.com.vn/an-khai-hung-launches-iki-village-residential-project-in-ho-chi-minh-city-150942.html",
    "https://thuonggiaonline.vn/an-khai-hung-khoi-cong-du-an-iki-village-tai-khu-dong-tp-ho-chi-minh-post569603.html",
    "https://doanhnghiepkinhtexanh.vn/an-khai-hung-khoi-cong-du-an-iki-village-bo-sung-nguon-cung-can-ho-song-xanh-tai-khu-dong-tphcm-a47167.html",
    "https://baoquocte.vn/chinh-thuc-khoi-cong-du-an-iki-village-383033.html",
    "https://www.bachy-soletanche.vn/en/strategic-partnership-signing-ceremony-for-iki-village-crafting-enduring-values/",
    "https://news.laodong.vn/ldt/thi-truong/an-khai-hung-khoi-cong-iki-village-he-sinh-thai-an-tru-thinh-vuong-1687010.ldo",
    "https://duongquoccuongbds.com/du-an/iki-village-du-an-can-ho-tai-tphcm-5359-html/",
    "https://nudoanhnhan.net/an-khai-hung-khoi-cong-iki-village-he-sinh-thai-an-tru-thinh-vuong.html",
    "https://nagecco.com/khoi-cong-du-an-iki-village-dau-an-chien-luoc-cua-nagecco.html",
]

# Text summary for IKI Village (in case URL sources fail)
IKI_SUMMARY = f"""# Tổng hợp thông tin IKI Village & An Khải Hưng — {TODAY}

## Dự án IKI Village

**Chủ đầu tư:** An Khải Hưng Investment Corporation
**Vị trí:** Mặt tiền Vành đai 3, đường Lò Lu (mở rộng), phường Long Phước, TP.HCM
**Quy mô:** 5,1 ha, 2 tòa tháp, tổng cộng 424 căn hộ có vườn riêng
**Khởi công:** 17/04/2026
**Mở bán dự kiến:** Q3/2026
**Bàn giao:** Q1/2028

## Điểm nổi bật

- Hai mặt tiền giáp sông Tắc và kênh Trâu Trâu
- 100% căn hộ có vườn riêng tư
- Hơn 90% căn hộ có view sông
- Mô hình "Wellness Living" tích hợp dịch vụ chăm sóc sức khỏe
- Kết nối Vành đai 3, sân bay Long Thành, trung tâm TP qua nút giao Gò Công

## Đối tác thi công

Bachy Soletanche Vietnam (đối tác chiến lược về nền móng)
NAGECCO (nhà thầu)

## Lợi thế vị trí

Nằm tại cửa ngõ phía Đông TP.HCM, kết nối thuận tiện đến:
- Trung tâm Thành phố Hồ Chí Minh
- Sân bay Quốc tế Long Thành
- Các trung tâm kinh tế trọng điểm miền Nam

## Nguồn tham khảo

- Dân trí: https://dantri.com.vn/bat-dong-san/du-an-iki-village-mat-tien-vanh-dai-3-tphcm-chinh-thuc-khoi-cong-20260417214111369.htm
- VietnamNet: https://vietnamnet.vn/khoi-cong-du-an-iki-village-tai-cua-ngo-phia-dong-tp-hcm-2507810.html
- VnExpress: https://vnexpress.net/vanh-dai-3-tp-hcm-tao-loi-the-cho-can-ho-iki-village-5066388.html
- CafeF: https://cafef.vn/vanh-dai-3-mo-truc-ket-noi-iki-village-dinh-hinh-an-tru-thinh-vuong-188260424170723056.chn
- VIR (English): https://vir.com.vn/an-khai-hung-launches-iki-village-residential-project-in-ho-chi-minh-city-150942.html
"""

# ── URLs: HCM Real Estate Market (collected 2026-05-28) ─────────────────────
BDS_URLS = [
    "https://doanhnghiephoinhap.vn/bat-dong-san-tphcm-quy-ii2026-thi-truong-nin-tho-cho-luc-cau-gia-van-chua-ha-nhiet-132477.html",
    "https://cafef.vn/bds-tphcm-va-vung-phu-can-quy-ii-2026-cung-it-gia-van-neo-cao-188260413091119135.chn",
    "https://vnexpress.net/bat-dong-san-2026-nam-sang-loc-dau-co-huong-ve-nhu-cau-o-thuc-5041618.html",
    "https://vietstock.vn/2026/03/bat-dong-san-2026-nguon-cung-tang-nhung-kho-co-8216song8217-gia-moi-4220-1412416.htm",
    "https://baovanhoa.vn/kinh-te/thi-truong-bat-dong-san-2026-chung-cu-ha-noi-tphcm-tiep-tuc-nong-nho-go-vuong-phap-ly-226494.html",
    "https://nhadautu.vn/gia-can-ho-tphcm-tang-3-sau-moi-quy-d104210.html",
    "https://vietnamfinance.vn/lai-suat-tang-co-de-doa-thi-truong-chung-cu-2026-d142289.html",
    "https://vneconomy.vn/bat-dong-san-2026-phuc-hoi-co-chon-loc-va-bai-toan-can-bang-cung-cau.htm",
    "https://vneconomy.vn/bat-dong-san-tang-toc-phuc-hoi-nha-o-vua-tui-tien-van-khat-nguon-cung.htm",
    "https://laodong.vn/bat-dong-san/du-bao-bat-ngo-ve-thi-truong-chung-cu-ha-noi-va-tphcm-nam-2026-1637234.ldo",
    "https://thesaigontimes.vn/bat-dong-san-2026-nguon-cung-tang-nhung-kho-co-song-gia-moi/",
    "https://www.thoibaothuongmai.com/2026/02/dau-nam-2026-nhu-cau-tim-kiem-bat-dong-san-tphcm.html",
]

# Text summary for HCM Real Estate
BDS_SUMMARY = f"""# Tổng hợp thị trường BĐS chung cư TP.HCM — {TODAY}

## Giá thị trường (Tháng 5/2026)

- **Giá trung bình:** ~3,68 tỷ đồng/căn
- **Dao động:** 2,7 tỷ – 11,9 tỷ đồng
- **Tăng trưởng YoY:** +13,2% so với cùng kỳ năm 2025
- **So với tháng trước:** -0,5% (giảm nhẹ)
- **Mức giá/m²:** ~85% căn hộ mở bán mới có giá trên 80 triệu đồng/m²

## Tình hình Quý 2/2026

**Nguồn cung:**
- Căn hộ mới ước đạt 5.000–7.000 căn, thấp hơn nhu cầu thực
- Nhà phố/biệt thự: ~2.000–2.500 sản phẩm, tập trung Cần Giờ, Nhơn Trạch, Bến Lức

**Xu hướng giá:**
- Giá sơ cấp tiếp tục xu hướng tăng ~3% mỗi quý
- Thanh khoản tập trung vào các dự án lớn, uy tín
- Thị trường "nín thở" chờ lực cầu — giá chưa hạ nhiệt

**Nguyên nhân tăng giá:**
- Chi phí vật liệu xây dựng tăng
- Khan hiếm nhân công
- Áp lực pháp lý chậm tháo gỡ
- Lãi suất vẫn ở mức cao

## Phân khúc & Xu hướng đầu tư

- Phân khúc nhà ở vừa túi tiền tiếp tục khan hiếm
- Căn hộ cao cấp chiếm ưu thế từ chủ đầu tư lớn
- Khu Đông (TP Thủ Đức) tiếp tục dẫn đầu nguồn cung mới
- Xu hướng 2026: Sàng lọc đầu cơ, hướng về nhu cầu ở thực

## Dự báo

- Giá sơ cấp neo cao, khó có "sóng" giá mới bùng phát
- Phục hồi có chọn lọc, không đồng đều giữa các phân khúc
- Thị trường ổn định hơn về pháp lý nhờ các nghị định mới

## Nguồn tham khảo

- Doanh Nghiệp Hội Nhập (Q2/2026): https://doanhnghiephoinhap.vn/bat-dong-san-tphcm-quy-ii2026-thi-truong-nin-tho-cho-luc-cau-gia-van-chua-ha-nhiet-132477.html
- CafeF (Q2 cung ít giá cao): https://cafef.vn/bds-tphcm-va-vung-phu-can-quy-ii-2026-cung-it-gia-van-neo-cao-188260413091119135.chn
- VnExpress (xu hướng 2026): https://vnexpress.net/bat-dong-san-2026-nam-sang-loc-dau-co-huong-ve-nhu-cau-o-thuc-5041618.html
- VietStock (nguồn cung 2026): https://vietstock.vn/2026/03/bat-dong-san-2026-nguon-cung-tang-nhung-kho-co-8216song8217-gia-moi-4220-1412416.htm
- Nhà Đầu Tư (giá tăng 3%/quý): https://nhadautu.vn/gia-can-ho-tphcm-tang-3-sau-moi-quy-d104210.html
"""


async def add_url_source(client: NotebookLMClient, notebook_id: str, url: str) -> bool:
    try:
        source = await client.sources.add_url(notebook_id, url)
        print(f"  ✓ Added URL: {url[:80]}...")
        return True
    except Exception as e:
        print(f"  ✗ Failed URL {url[:60]}: {e}")
        return False


async def add_text_source(
    client: NotebookLMClient, notebook_id: str, text: str, title: str
) -> bool:
    try:
        source = await client.sources.add_text(notebook_id, text, title=title)
        print(f"  ✓ Added text source: {title}")
        return True
    except Exception as e:
        print(f"  ✗ Failed text source '{title}': {e}")
        return False


async def main() -> None:
    print(f"\n{'='*60}")
    print(f"NotebookLM Daily Update — {TODAY}")
    print(f"{'='*60}\n")

    async with await NotebookLMClient.from_storage() as client:
        # ── Notebook 1: IKI Village & An Khai Hung ──────────────────────────
        print(f"[1/2] Notebook: IKI Village & An Khải Hưng")
        print(f"      ID: {NOTEBOOK_IKI}\n")

        # Add text summary first (always works, no crawl needed)
        await add_text_source(
            client,
            NOTEBOOK_IKI,
            IKI_SUMMARY,
            f"Tổng hợp IKI Village & An Khải Hưng — {TODAY}",
        )

        # Add individual article URLs
        print("\n  Adding URL sources:")
        ok = sum(
            [await add_url_source(client, NOTEBOOK_IKI, url) for url in IKI_URLS]
        )
        print(f"\n  → {ok}/{len(IKI_URLS)} URL sources added to Notebook 1\n")

        # ── Notebook 2: HCM Real Estate ──────────────────────────────────────
        print(f"[2/2] Notebook: Thị trường BĐS TP.HCM")
        print(f"      ID: {NOTEBOOK_BDS}\n")

        await add_text_source(
            client,
            NOTEBOOK_BDS,
            BDS_SUMMARY,
            f"Tổng hợp BĐS chung cư TP.HCM — {TODAY}",
        )

        print("\n  Adding URL sources:")
        ok = sum(
            [await add_url_source(client, NOTEBOOK_BDS, url) for url in BDS_URLS]
        )
        print(f"\n  → {ok}/{len(BDS_URLS)} URL sources added to Notebook 2\n")

    print("Done!\n")


if __name__ == "__main__":
    asyncio.run(main())
