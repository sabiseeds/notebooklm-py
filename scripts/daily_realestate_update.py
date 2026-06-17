#!/usr/bin/env python3
"""Daily real estate news updater for NotebookLM.

Adds latest Vietnamese real estate news (IKI Village / An Khai Hung,
and TPHCM apartment market) as sources into two dedicated notebooks.

Usage:
    python scripts/daily_realestate_update.py

Authentication (one of):
    - Run 'notebooklm login' first  →  ~/.notebooklm/storage_state.json
    - Set NOTEBOOKLM_AUTH_JSON env var with inline Playwright JSON

Notebook IDs (hard-coded, change if notebooks are recreated):
    NOTEBOOK_IKI   = fedff7a0-887a-485c-bb52-7f7174c9c429
    NOTEBOOK_BDS   = c12f14d9-2ae4-41d5-bdcc-38843b4d0498
"""

import asyncio
import logging
import sys
from datetime import date

from notebooklm import NotebookLMClient

logging.basicConfig(level=logging.INFO, format="%(levelname)s %(message)s")
log = logging.getLogger(__name__)

TODAY = date.today().isoformat()

# ── Notebook IDs ────────────────────────────────────────────────────────────
NOTEBOOK_IKI = "fedff7a0-887a-485c-bb52-7f7174c9c429"  # IKI Village / An Khải Hưng
NOTEBOOK_BDS = "c12f14d9-2ae4-41d5-bdcc-38843b4d0498"  # BĐS TP Hồ Chí Minh

# ── URLs: IKI Village & An Khải Hưng ────────────────────────────────────────
IKI_URLS = [
    "https://vietnamnet.vn/khoi-cong-du-an-iki-village-tai-cua-ngo-phia-dong-tp-hcm-2507810.html",
    "https://thitruongtaichinhtiente.vn/an-khai-hung-khoi-cong-iki-village-tai-mat-tien-vanh-dai-3-82235.html",
    "https://thuonggiaonline.vn/an-khai-hung-khoi-cong-du-an-iki-village-tai-khu-dong-tp-ho-chi-minh-post569603.html",
    "https://doanhnghiepkinhtexanh.vn/an-khai-hung-khoi-cong-du-an-iki-village-bo-sung-nguon-cung-can-ho-song-xanh-tai-khu-dong-tphcm-a47167.html",
    "https://nhipcaudautu.vn/su-kien-doanh-nghiep/an-khai-hung-khoi-cong-iki-village-he-sinh-thai-an-tru-thinh-vuong-3364886/",
    "https://vnexpress.net/vanh-dai-3-tp-hcm-tao-loi-the-cho-can-ho-iki-village-5066388.html",
    "https://giadinhonline.vn/iki-village-noi-thien-nhien-cham-ngo-binh-yen-o-lai-d211809.html",
    "https://baovanhoa.vn/kinh-te/vanh-dai-3-mo-truc-ket-noi-iki-village-dinh-hinh-an-tru-thinh-vuong-222256.html",
    "https://robbreport.com.vn/an-khai-hung-khoi-cong-iki-village-he-sinh-thai-an-tru-thinh-vuong",
    "https://cafeland.vn/du-an/iki-village-du-an-can-ho-tai-tphcm-5359.html",
    "https://skyreal.com.vn/du-an/iki-village/",
    "https://ikivillage.net/",
    "https://canhoquan2.vn/iki-village/",
    "https://duanecoresidence.com/tong-quan-du-an-iki-village-nhung-yeu-to-tao-nen-gia-tri-ben-vung/",
    "https://saigonsouthresidences.com.vn/iki-village-tong-quan-du-an-can-ho-dang-chu-y/",
]

# ── Text summary: IKI Village & An Khải Hưng ────────────────────────────────
IKI_SUMMARY = f"""# Tóm tắt IKI Village & An Khải Hưng – Cập nhật {TODAY}

## Chủ đầu tư: An Khải Hưng
- Thành lập: 2017
- Trụ sở: L17-11, tầng 17, toà Vincom Center, 72 Lê Thánh Tôn, P. Bến Nghé, Q.1, TP.HCM

## Dự án IKI Village
- **Vị trí**: Đường Lò Lu mở rộng (mặt tiền Vành đai 3), phường Long Phước, TP.HCM
- **Quy mô**: 5,1 ha – 2 tòa tháp – 424 căn hộ
- **Đặc điểm nổi bật**: 100% căn hộ có sân vườn riêng 25–40 m² (tiên phong tại TPHCM)
- **Diện tích căn hộ**: Đa dạng từ 1PN đến 3PN
- **Ngày khởi công**: 17/4/2026 (đang đổ bê tông móng & mương vách)
- **Dự kiến mở bán**: Quý III/2026
- **Dự kiến bàn giao**: Quý I/2028 (nội thất hoàn thiện)
- **Pháp lý**: Thực hiện đúng quy định hiện hành, minh bạch

## Lợi thế vị trí
- Mặt tiền Vành đai 3 – kết nối trực tiếp trung tâm TP.HCM, sân bay Long Thành, vùng kinh tế phía Nam
- Hai mặt tiếp giáp sông Tắc và kênh Trâu Trảu – không khí, cảnh quan đặc biệt

## Chính sách bán hàng
- Thanh toán linh hoạt theo tiến độ xây dựng
- Hỗ trợ ngân hàng đồng hành
- Phù hợp khách hàng trẻ, gia đình và nhà đầu tư

## Định hướng sản phẩm
Hệ sinh thái "An Trú – Thịnh Vượng": kết hợp sống xanh, sức khoẻ, thiên nhiên và giá trị gia đình.
Xu hướng Bespoke living – tiêu chuẩn sống từ "chỗ để ở" sang "nơi để sống".

## Nguồn tham khảo (cập nhật {TODAY})
- vietnamnet.vn – Khởi công IKI Village tại cửa ngõ phía Đông TP.HCM
- vnexpress.net – Vành đai 3 tạo lợi thế cho IKI Village
- nhipcaudautu.vn – Hệ sinh thái An Trú – Thịnh Vượng
- skyreal.com.vn – Pháp lý, bàn giao, chính sách & ưu đãi
- cafeland.vn – Thông tin dự án tổng quan
"""

# ── URLs: BĐS TP Hồ Chí Minh ────────────────────────────────────────────────
BDS_URLS = [
    "https://vneconomy.vn/thi-truong-bat-dong-san-2026-ha-noi-on-dinh-tphcm-tang-toc.htm",
    "https://nhipsongkinhdoanh.vn/thi-truong-bat-dong-san-tp--ho-chi-minh-co-cau-phan-khuc-can-ho-thay-doi-da-dang-hon-27784.htm",
    "https://tapchikinhtetaichinh.vn/thi-truong-can-ho-chung-cu-quy-i2026-lech-cung-can-ho-hang-a-ap-dao-153950.html",
    "https://cafeland.vn/chu-de-nong/bat-dong-san-tphcm-67/",
    "https://baomoi.com/ly-do-gia-can-ho-chung-cu-o-tphcm-tang-vot-nam-2026-c54269378.epi",
    "https://tienphong.vn/ly-do-gia-can-ho-chung-cu-o-tphcm-tang-vot-nam-2026-post1813376.tpo",
    "https://cafebiz.vn/gia-chung-cu-tphcm-lai-lap-dinh-moi-176260603104114847.chn",
    "https://nld.com.vn/gia-chung-cu-tphcm-lai-lap-dinh-moi-19626060309165785.htm",
    "https://cafef.vn/tphcm-gia-can-ho-van-rat-cao-khu-vuc-trung-tam-len-toi-278-trieu-dong-m-188260424064516877.chn",
    "https://senvangdata.com.vn/tag/gia-chung-cu-tp-hcm-2026",
    "https://market.vinhomes.vn/blog/top-10-du-an-chung-cu-tp-hcm-vi-tri-vang-duoc-gioi-dau-tu-san-don-2026",
    "https://theoneland.com.vn/top-7-bat-dong-san-tphcm-tiem-nang-2026/",
    "https://market.vinhomes.vn/blog/du-an-bat-dong-san-tai-tp-hcm",
    "https://saovietcorp.vn/gia-chung-cu-bat-dong-san-du-kien-tang-manh-trong-nam-2026.html",
]

# ── Text summary: BĐS TP Hồ Chí Minh ───────────────────────────────────────
BDS_SUMMARY = f"""# Thị trường BĐS chung cư TP Hồ Chí Minh – Cập nhật {TODAY}

## Tổng quan thị trường tháng 6/2026

### Giá bán
- Giá sơ cấp trung bình: **~100 triệu đồng/m²**
- Khu vực trung tâm (Q1, Q3...): 130–278 triệu đồng/m²
- Giá thứ cấp trung bình: 3,75 tỷ/căn (dao động 2,75–11,3 tỷ)
- Biến động: +7,1% so với tháng trước; **+16,5%** so với cùng kỳ 2025
- Giá chung cư TPHCM liên tục lập đỉnh mới

### Nguồn cung
- Dự báo cả năm 2026: khoảng **17.200 căn hộ** mở bán
- Khu Đông (Thủ Đức) chiếm ~60% nguồn cung mới
- Nguồn cung Q1/2026 vùng lõi: giảm 62% so với quý trước
- Hơn 43% nguồn cung mới có giá >120 triệu/m²
- Khoảng 42% nguồn cung mới có giá <60 triệu/m²

### Giao dịch
- Tỷ lệ hấp thụ Q1/2026: 78% (~3.300 sản phẩm)
- Giao dịch giảm 74% so với quý trước; giảm 31% so với cùng kỳ 2025
- Căn hộ hạng A và hạng sang dẫn đầu giao dịch

## Nguyên nhân giá tăng
1. **Nguồn cung khan hiếm**: ít dự án mới được phê duyệt
2. **Chi phí đầu vào cao**: vật liệu xây dựng tăng 2–20%
3. **Hạ tầng hoàn thiện**: Vành đai 3 dự kiến thông xe 2026, nâng giá trị khu Đông
4. **Cầu nội địa mạnh**: nhu cầu ở thực và đầu tư đều tăng

## Xu hướng nổi bật
- Căn hộ **Bespoke**: tiện ích đa tầng, không gian xanh, sân vườn riêng
- Phân khúc cao cấp/hạng sang chiếm ưu thế trong nguồn cung mới
- Khu Đông (TP Thủ Đức) hưởng lợi lớn từ hạ tầng (Metro, Vành đai 3, cao tốc)
- Dự án tại đại đô thị với pháp lý hoàn chỉnh được ưu tiên

## Phân khúc giá căn hộ hiện tại (tháng 6/2026)
| Loại          | Diện tích   | Giá tham khảo  |
|---------------|-------------|----------------|
| 1 phòng ngủ  | 44–52 m²   | Từ 3,x tỷ     |
| 1PN+          | 49–52 m²   | 3,x – 4,x tỷ  |
| 2 phòng ngủ  | 68–72 m²   | 4,x – 6,x tỷ  |
| 3 phòng ngủ  | 89–91 m²   | 6,x – 8,x tỷ  |

## Dự báo
- Thị trường tiếp tục tăng giá do thiếu nguồn cung
- Vành đai 3 thông xe sẽ kích hoạt thêm tiềm năng khu Đông
- Năm 2026: nguồn cung căn hộ tăng gấp đôi so với 2025

## Nguồn tham khảo (cập nhật {TODAY})
- vneconomy.vn – Thị trường BĐS 2026: TPHCM bứt phá
- tapchikinhtetaichinh.vn – Căn hộ Q1/2026: lệch cung, hạng A áp đảo
- cafebiz.vn / nld.com.vn – Giá chung cư TPHCM lập đỉnh mới
- cafef.vn – Khu trung tâm lên tới 278 triệu/m²
- tienphong.vn / baomoi.com – Lý do giá tăng vọt 2026
- senvangdata.com.vn – Dữ liệu giá chung cư TPHCM 2026
"""


async def add_sources_to_notebook(
    client: NotebookLMClient,
    notebook_id: str,
    notebook_name: str,
    urls: list[str],
    summary_text: str,
    summary_title: str,
) -> dict:
    """Add URL sources and a text summary to a notebook."""
    results = {"notebook": notebook_name, "ok": [], "failed": []}

    # Add compiled text summary first (always works, no URL fetching needed)
    log.info("[%s] Adding text summary '%s'…", notebook_name, summary_title)
    try:
        src = await client.sources.add_text(
            notebook_id, title=summary_title, content=summary_text
        )
        log.info("[%s] ✓ Text summary added (id=%s)", notebook_name, src.id)
        results["ok"].append(summary_title)
    except Exception as exc:
        log.warning("[%s] ✗ Text summary failed: %s", notebook_name, exc)
        results["failed"].append(f"{summary_title}: {exc}")

    # Add URL sources one by one
    for url in urls:
        log.info("[%s] Adding URL: %s", notebook_name, url)
        try:
            src = await client.sources.add_url(notebook_id, url)
            log.info("[%s] ✓ Added (id=%s)", notebook_name, src.id)
            results["ok"].append(url)
        except Exception as exc:
            log.warning("[%s] ✗ Failed: %s — %s", notebook_name, url, exc)
            results["failed"].append(f"{url}: {exc}")

    return results


async def main() -> None:
    log.info("=== Daily Real Estate Update — %s ===", TODAY)

    try:
        client = await NotebookLMClient.from_storage()
    except FileNotFoundError:
        print(
            "\nERROR: Not logged in to NotebookLM.\n"
            "Options:\n"
            "  1. Run: notebooklm login\n"
            "  2. Set NOTEBOOKLM_AUTH_JSON env var (for CI/CD)\n",
            file=sys.stderr,
        )
        sys.exit(1)

    async with client:
        # Notebook 1 – IKI Village / An Khải Hưng
        r1 = await add_sources_to_notebook(
            client,
            notebook_id=NOTEBOOK_IKI,
            notebook_name="IKI Village & An Khải Hưng",
            urls=IKI_URLS,
            summary_text=IKI_SUMMARY,
            summary_title=f"[{TODAY}] Tóm tắt IKI Village & An Khải Hưng",
        )

        # Notebook 2 – BĐS TP Hồ Chí Minh
        r2 = await add_sources_to_notebook(
            client,
            notebook_id=NOTEBOOK_BDS,
            notebook_name="BĐS TPHCM",
            urls=BDS_URLS,
            summary_text=BDS_SUMMARY,
            summary_title=f"[{TODAY}] Thị trường chung cư TPHCM",
        )

    # Print report
    for r in (r1, r2):
        print(f"\n── {r['notebook']} ──")
        print(f"  ✓ {len(r['ok'])} sources added")
        if r["failed"]:
            print(f"  ✗ {len(r['failed'])} failed:")
            for f in r["failed"]:
                print(f"    • {f}")

    total_ok = len(r1["ok"]) + len(r2["ok"])
    total_fail = len(r1["failed"]) + len(r2["failed"])
    print(f"\nDone. Total: {total_ok} ok, {total_fail} failed.")


if __name__ == "__main__":
    asyncio.run(main())
