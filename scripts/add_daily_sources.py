#!/usr/bin/env python3
"""
Daily source updater for NotebookLM notebooks.

Usage:
    python scripts/add_daily_sources.py

Requires authentication: run `notebooklm login` first.

Notebooks:
  - IKI Village / An Khai Hung: fedff7a0-887a-485c-bb52-7f7174c9c429
  - HCMC Real Estate Market:    c12f14d9-2ae4-41d5-bdcc-38843b4d0498
"""

import asyncio
from datetime import date

from notebooklm import NotebookLMClient

NOTEBOOK_IKI = "fedff7a0-887a-485c-bb52-7f7174c9c429"
NOTEBOOK_HCMC = "c12f14d9-2ae4-41d5-bdcc-38843b4d0498"

TODAY = date.today().isoformat()

# ── IKI Village / An Khai Hung URLs (collected 2026-05-29) ──────────────────
IKI_URLS = [
    "https://news.laodong.vn/ldt/thi-truong/an-khai-hung-khoi-cong-iki-village-he-sinh-thai-an-tru-thinh-vuong-1687010.ldo",
    "https://thitruongtaichinhtiente.vn/an-khai-hung-khoi-cong-iki-village-tai-mat-tien-vanh-dai-3-82235.html",
    "https://thuonggiaonline.vn/an-khai-hung-khoi-cong-du-an-iki-village-tai-khu-dong-tp-ho-chi-minh-post569603.html",
    "https://vietnamnet.vn/khoi-cong-du-an-iki-village-tai-cua-ngo-phia-dong-tp-hcm-2507810.html",
    "https://baoquocte.vn/chinh-thuc-khoi-cong-du-an-iki-village-383033.html",
    "https://doanhnghiepkinhtexanh.vn/an-khai-hung-khoi-cong-du-an-iki-village-bo-sung-nguon-cung-can-ho-song-xanh-tai-khu-dong-tphcm-a47167.html",
    "https://nhipcaudautu.vn/su-kien-doanh-nghiep/an-khai-hung-khoi-cong-iki-village-he-sinh-thai-an-tru-thinh-vuong-3364886/",
    "https://nagecco.com/khoi-cong-du-an-iki-village-dau-an-chien-luoc-cua-nagecco.html",
    "https://www.bachy-soletanche.vn/en/strategic-partnership-signing-ceremony-for-iki-village-crafting-enduring-values/",
    "https://vir.com.vn/an-khai-hung-launches-iki-village-residential-project-in-ho-chi-minh-city-150942.html",
    "https://dantri.com.vn/bat-dong-san/du-an-iki-village-mat-tien-vanh-dai-3-tphcm-chinh-thuc-khoi-cong-20260417214111369.htm",
    "https://vnexpress.net/vanh-dai-3-tp-hcm-tao-loi-the-cho-can-ho-iki-village-5066388.html",
    "https://doanhnhansaigon.vn/iki-village-dem-toi-trai-nghiem-song-biet-thu-giua-tang-khong-335831.html",
    "https://cafeland.vn/du-an/iki-village-du-an-can-ho-tai-tphcm-5359.html",
    "https://duongquoccuongbds.com/du-an/iki-village-du-an-can-ho-tai-tphcm-5359-html/",
    "https://tcdulichtphcm.vn/tin-trong-nuoc/khoi-cong-du-an-iki-village-tai-mat-tien-vanh-dai-3-c6a112273.html",
    "https://tuoitre.vn/lan-dau-tien-tp-hcm-co-du-an-bat-dong-san-dua-san-vuon-xanh-vao-100-can-ho-20260417132829381.htm",
]

# ── HCMC Real Estate Market URLs (collected 2026-05-29) ────────────────────
HCMC_URLS = [
    "https://nhandan.vn/dau-2026-nhu-cau-tim-kiem-bat-dong-san-thanh-pho-ho-chi-minh-chiem-50-ca-nuoc-post945905.html",
    "https://nhandan.vn/du-bao-nam-2026-bat-dong-san-ha-noi-tang-truong-thanh-pho-ho-chi-minh-hoi-phuc-post927201.html",
    "https://nhandan.vn/quy-i2026-nguon-cung-can-ho-tang-manh-tai-ha-noi-va-thanh-pho-ho-chi-minh-post954008.html",
    "https://laodong.vn/bat-dong-san/du-bao-bat-ngo-ve-thi-truong-chung-cu-ha-noi-va-tphcm-nam-2026-1637234.ldo",
    "https://vietbao.vn/thi-truong-can-ho-tai-tp-ho-chi-minh-tiep-tuc-nong-len-589048.html",
    "https://tienphong.vn/ly-do-gia-can-ho-chung-cu-o-tphcm-tang-vot-nam-2026-post1813376.tpo",
    "https://nhadautu.vn/gia-can-ho-tphcm-tang-3-sau-moi-quy-d104210.html",
    "https://saovietcorp.vn/gia-chung-cu-bat-dong-san-du-kien-tang-manh-trong-nam-2026.html",
    "https://cafeland.vn/du-an/can-ho-chung-cu-tai-tp-ho-chi-minh/",
    "https://theinvestor.vn/hcmc-apartment-prices-keep-climbing-as-supply-shortfall-persists-d17469.html",
    "https://iqiglobal.com/blog/hcmc-hanoi-apartment-prices-market-update-2026/",
    "https://vietnamnet.vn/en/hcmc-high-rise-restrictions-push-30-year-old-apartment-prices-to-vnd80-mil-sqm-2519359.html",
    "https://www.cushmanwakefield.com/en/vietnam/insights/ho-chi-minh-city-marketbeat/residential-marketbeat",
    "https://www.cushmanwakefield.com/en/vietnam/news/2026/01/q4-2025-hcmc-residential-marketbeat-report",
    "https://www.cushmanwakefield.com/en/vietnam/news/2026/02/q4-2025-hcmcs-satellite-housing-markets",
    "https://vir.com.vn/ho-chi-minh-city-apartment-prices-hit-record-highs-126097.html",
    "https://www.infocanho.com/cac-du-an-can-ho-chung-cu-moi-tai-tphcm-dang-mo-ban.html",
]

# ── Text summaries ───────────────────────────────────────────────────────────
IKI_SUMMARY = f"""# Tóm tắt thông tin IKI Village & An Khải Hưng – Cập nhật {TODAY}

## Dự án IKI Village

**Chủ đầu tư:** An Khải Hưng Investment Joint Stock Company (An Khai Hung)
- Thành lập: 2017
- Trụ sở: L17-11, Tầng 17, Vincom Center, 72 Lê Thánh Tôn, Phường Bến Nghé, TP.HCM

**Vị trí:** Mặt tiền Vành đai 3, đường Lò Lu nối dài, Phường Long Phước, TP.HCM
- Giáp hai mặt sông Tắc và rạch Trâu Trảu
- Kết nối trực tiếp Vành đai 3 – trục giao thông chiến lược dẫn vào trung tâm, sân bay Long Thành và các vùng kinh tế trọng điểm phía Nam

**Quy mô:** 5.1 ha
- 2 tòa tháp với 424 căn hộ
- 100% căn hộ có sân vườn riêng (private garden)
- >90% căn hộ có view sông

**Đặc điểm nổi bật:**
- Lần đầu tiên tại TP.HCM: 100% căn hộ tích hợp sân vườn xanh riêng biệt (thay thế ban-công truyền thống)
- Theo hướng Wellness Living – xu hướng sống xanh toàn cầu
- Bàn giao: hoàn thiện kèm kitchen, toilet, nội thất gắn tường cao cấp

**Tiến độ:**
- Khởi công: 17/04/2026
- Mở bán dự kiến: Q3/2026
- Bàn giao dự kiến: Q1/2028

**Đối tác chiến lược:**
- NAGECCO (tổng thầu thi công)
- Bachy Soletanche Vietnam (đối tác chiến lược)

**Nguồn tham khảo:** VnExpress, Vietnamnet, Báo Quốc Tế, Nhịp Cầu Đầu Tư, Dân Trí, Lao Động, VIR
"""

HCMC_SUMMARY = f"""# Tóm tắt tình hình bất động sản chung cư TP Hồ Chí Minh – Cập nhật {TODAY}

## Nguồn cung – Q1/2026

- Nguồn cung mới sơ cấp TP.HCM: ~4.300 căn (giảm mạnh so với các kỳ trước)
- Số lượng mở bán mới trong core HCMC: ~400 căn, giảm 73% so với Q4/2025
- ~98% nguồn cung mới nằm ngoài nội thành (khu Nam – dự án Can Giờ; khu Đông)

## Giá cả

- Giá trung bình sơ cấp: gần 7.300 USD/m² (~182 triệu VND/m²) – mức cao nhất lịch sử
- Tăng ~19% so với Q4/2025, tăng ~53% so với Q1/2025
- Phân khúc cao cấp/hạng sang chiếm ưu thế (>43% nguồn cung có giá >120 triệu VND/m²)
- Giá trung bình tại khu trung tâm: ~102 triệu VND/m²
- Căn hộ 42m²: từ 1,5–2 tỷ (2024) lên 3–3,5 tỷ VND (2026)

## Hấp thụ & Nhu cầu

- Tỷ lệ hấp thụ Q1/2026: ~25% (chỉ ~240 căn được giao dịch)
- TP.HCM chiếm 50% tổng lượng quan tâm BĐS cả nước (đầu 2026)
- Loại hình chung cư tăng trưởng quan tâm: +52%
- Phân khúc vừa túi tiền (affordable) có tỷ lệ hấp thụ cao hơn mặt bằng ~10 điểm %

## Nguyên nhân giá tăng

- Khan hiếm nguồn cung do vướng pháp lý
- Chi phí đất đai, vật liệu, lãi vay tăng cao
- Quy hoạch hạn chế công trình cao tầng tại nội thành
- Nhu cầu ở thực duy trì ổn định từ người mua nhà thật

## Dự báo 2026

- BĐS TP.HCM dự báo "hồi phục" trong 2026 sau giai đoạn trầm lắng
- Một số dự án lớn dự kiến hoàn thiện: Sunshine Sky City (796 căn), Green Tower (1.296 căn), Maison Grand (1.248 căn)
- Giá căn hộ dự kiến tăng ~3%/quý
- Thị trường nhà ở vệ tinh (Bình Dương, Đồng Nai) tiếp tục thu hút quan tâm

## Nguồn tham khảo

Nhân Dân, Lao Động, Vietbao, Tiền Phong, Nhà Đầu Tư, Cafeland,
The Investor, IQI Global, VIR, Cushman & Wakefield Vietnam
"""


async def add_sources(client: NotebookLMClient, notebook_id: str, urls: list[str], summary: str, summary_title: str) -> None:
    print(f"\n{'='*60}")
    print(f"Notebook: {notebook_id}")
    print(f"{'='*60}")

    # Add text summary first
    print(f"\n[+] Adding text summary: {summary_title}")
    try:
        source = await client.sources.add_text(notebook_id, summary, title=summary_title)
        print(f"    ✓ Added text source: {source.source_id}")
    except Exception as e:
        print(f"    ✗ Failed to add text: {e}")

    # Add URLs one by one
    for url in urls:
        print(f"\n[+] Adding URL: {url[:80]}...")
        try:
            source = await client.sources.add_url(notebook_id, url)
            print(f"    ✓ Source ID: {source.source_id}")
        except Exception as e:
            print(f"    ✗ Failed: {e}")


async def main() -> None:
    print(f"NotebookLM Daily Source Updater – {TODAY}")
    print("="*60)

    async with await NotebookLMClient.from_storage() as client:
        # Notebook 1: IKI Village / An Khai Hung
        await add_sources(
            client,
            NOTEBOOK_IKI,
            IKI_URLS,
            IKI_SUMMARY,
            f"[{TODAY}] Tóm tắt IKI Village & An Khải Hưng",
        )

        # Notebook 2: HCMC Real Estate
        await add_sources(
            client,
            NOTEBOOK_HCMC,
            HCMC_URLS,
            HCMC_SUMMARY,
            f"[{TODAY}] Tóm tắt thị trường BĐS chung cư TP.HCM",
        )

    print("\n✓ Done!")


if __name__ == "__main__":
    asyncio.run(main())
