#!/usr/bin/env python3
"""
Script tự động tìm kiếm và thêm sources vào NotebookLM notebooks hàng ngày.

Notebooks:
  1. IKI Village & An Khai Hung: fedff7a0-887a-485c-bb52-7f7174c9c429
  2. Bất động sản TPHCM:         c12f14d9-2ae4-41d5-bdcc-38843b4d0498

Yêu cầu: đã chạy `notebooklm login` hoặc đặt biến NOTEBOOKLM_AUTH_JSON.

Cách dùng:
  uv run python scripts/add_daily_sources.py
"""

import asyncio
from datetime import date

from notebooklm import NotebookLMClient

NOTEBOOK_IKI = "fedff7a0-887a-485c-bb52-7f7174c9c429"
NOTEBOOK_BDS = "c12f14d9-2ae4-41d5-bdcc-38843b4d0498"

TODAY = date.today().isoformat()

# ─────────────────────────────────────────────────────────────────────────────
# Nguồn tin về IKI Village & An Khai Hung (cập nhật tháng 4/2026)
# ─────────────────────────────────────────────────────────────────────────────
IKI_URLS = [
    "https://ankhaihung.vn/du-an/iki-vn/",
    "https://vir.com.vn/an-khai-hung-launches-iki-village-residential-project-in-ho-chi-minh-city-150942.html",
    "https://vnexpress.net/vanh-dai-3-tp-hcm-tao-loi-the-cho-can-ho-iki-village-5066388.html",
    "https://cafef.vn/vanh-dai-3-mo-truc-ket-noi-iki-village-dinh-hinh-an-tru-thinh-vuong-188260424170723056.chn",
    "https://vietnamnet.vn/khoi-cong-du-an-iki-village-tai-cua-ngo-phia-dong-tp-hcm-2507810.html",
    "https://nhipcaudautu.vn/su-kien-doanh-nghiep/an-khai-hung-khoi-cong-iki-village-he-sinh-thai-an-tru-thinh-vuong-3364886/",
    "https://thuonggiaonline.vn/an-khai-hung-khoi-cong-du-an-iki-village-tai-khu-dong-tp-ho-chi-minh-post569603.html",
    "https://doanhnhansaigon.vn/iki-village-dem-toi-trai-nghiem-song-biet-thu-giua-tang-khong-335831.html",
    "https://tcdulichtphcm.vn/tin-trong-nuoc/khoi-cong-du-an-iki-village-tai-mat-tien-vanh-dai-3-c6a112273.html",
    "https://baovanhoa.vn/kinh-te/vanh-dai-3-mo-truc-ket-noi-iki-village-dinh-hinh-an-tru-thinh-vuong-222256.html",
    "https://bachy-soletanche.vn/en/strategic-partnership-signing-ceremony-for-iki-village-crafting-enduring-values/",
    "https://vccinews.vn/news/63142/an-khai-hung-khoi-cong-iki-village-he-sinh-thai-%E2%80%9Can-tru-%E2%80%93-thinh-vuong%E2%80%9D.html",
    "https://cafeland.vn/du-an/iki-village-du-an-can-ho-tai-tphcm-5359.html",
    "https://giadinhonline.vn/iki-village-noi-thien-nhien-cham-ngo-binh-yen-o-lai-d211809.html",
    "https://doanhnghiepkinhtexanh.vn/an-khai-hung-khoi-cong-du-an-iki-village-bo-sung-nguon-cung-can-ho-song-xanh-tai-khu-dong-tphcm-a47167.html",
    "https://baoquocte.vn/chinh-thuc-khoi-cong-du-an-iki-village-383033.html",
    "https://news.laodong.vn/ldt/thi-truong/an-khai-hung-khoi-cong-iki-village-he-sinh-thai-an-tru-thinh-vuong-1687010.ldo",
]

IKI_TEXT_SUMMARY = f"""=== TÓM TẮT IKI VILLAGE & AN KHAI HUNG – Cập nhật {TODAY} ===

## Tổng quan dự án IKI Village

**Chủ đầu tư:** Công ty Cổ phần Đầu tư An Khải Hưng (An Khai Hung Investment JSC)
**Địa điểm:** Phường Long Phước, TP. Thủ Đức (cửa ngõ phía Đông TP.HCM), mặt tiền Vành đai 3
**Diện tích khu đất:** 5,1 ha
**Tổng số căn hộ:** 424 căn (2 tòa tháp)
**Đặc điểm nổi bật:** 100% căn hộ có sân vườn riêng; hơn 90% tầm nhìn sông

## Mốc thời gian quan trọng

- **17/4/2026:** Lễ khởi công chính thức IKI Village
- **Quý III/2026:** Dự kiến mở bán ra thị trường
- **Quý I/2028:** Bàn giao căn hộ hoàn thiện (có sân vườn, bếp, nhà vệ sinh, nội thất cao cấp gắn tường)

## Vị trí & Kết nối hạ tầng

- Tiếp giáp trực tiếp với tuyến **Vành đai 3** – dự kiến thông xe **tháng 6/2026**
- Giao lộ Go Cong kết nối trung tâm TP.HCM, sân bay Long Thành, các khu kinh tế trọng điểm phía Nam
- Hai mặt giáp sông Tắc và rạch Trau Trảu

## Triết lý phát triển

- Định hướng **"An trú – Thịnh vượng"** (Secure Living – Prosperity)
- Lấy cảm hứng từ xu hướng sống chăm sóc sức khỏe toàn cầu (wellness living)
- Hệ sinh thái sức khỏe tổng thể: buồng oxy, liệu pháp ánh sáng, detox
- Triết lý "lấy con người làm trung tâm" – không tối đa hóa giá trị khai thác ngắn hạn

## Thiết kế & Sản phẩm

- Trải nghiệm sống "biệt thự giữa tầng không" – sân vườn xanh riêng biệt ở từng căn hộ
- Đối tác thi công: Bachy Soletanche Vietnam (ký kết hợp tác chiến lược)
- Không gian xanh: rừng cây, hồ cảnh quan, vườn trên cao

## Về An Khải Hưng

An Khải Hưng là chủ đầu tư với định hướng phát triển dự án sống xanh và chăm sóc sức khỏe toàn diện tại Việt Nam. IKI Village là dự án trọng điểm của họ tại khu Đông TP.HCM trong năm 2026.

Nguồn: Tổng hợp từ VnExpress, CafeF, Nhịp cầu Đầu tư, VietnamNet, VIR, Thuong Gia Online, Bachy Soletanche VN (tháng 4/2026)
"""


# ─────────────────────────────────────────────────────────────────────────────
# Nguồn tin về thị trường bất động sản chung cư TPHCM (2026)
# ─────────────────────────────────────────────────────────────────────────────
BDS_URLS = [
    "https://tapchikinhtetaichinh.vn/thi-truong-can-ho-chung-cu-quy-i2026-lech-cung-can-ho-hang-a-ap-dao-153950.html",
    "https://www.vietnamplus.vn/gia-ban-chung-cu-moi-tai-ha-noi-va-tphcm-trung-binh-hon-110-trieu-dongm2-post1106868.vnp",
    "https://24hmoney.vn/news/thi-truong-bat-dong-san-quy-i-2026-gia-nha-lap-dinh-nhung-thanh-khoan-cham-lai-c3a2771117.html",
    "https://vneconomy.vn/muc-do-quan-tam-khong-dong-deu-doi-voi-chung-cu-dat-nen-va-nha-rieng-trong-quy-12026.htm",
    "https://cafef.vn/bds-tphcm-va-vung-phu-can-quy-ii-2026-cung-it-gia-van-neo-cao-188260413091119135.chn",
    "https://tienphong.vn/ly-do-gia-can-ho-chung-cu-o-tphcm-tang-vot-nam-2026-post1813376.tpo",
    "https://nhadautu.vn/gia-can-ho-tphcm-tang-3-sau-moi-quy-d104210.html",
    "https://nld.com.vn/56-nguon-cung-can-ho-o-tphcm-vuot-110-trieu-dong-m-196260407135037718.htm",
    "https://tuoitre.vn/vi-sao-gia-chung-cu-tp-hcm-duy-tri-muc-cao-du-nha-dau-tu-ban-ra-nhieu-2026040114505189.htm",
    "https://plo.vn/tien-su-dung-dat-moi-de-nang-gia-can-ho-so-cap-bat-tang-post904935.html",
    "https://cafebiz.vn/nam-2026-chung-cu-co-con-nong-176260122094010469.chn",
    "https://doanhnghiephoinhap.vn/bat-dong-san-tphcm-quy-ii2026-thi-truong-nin-tho-cho-luc-cau-gia-van-chua-ha-nhiet-132477.html",
    "https://doanhnghiepcuocsong.vn/da-dang-phan-khuc-thi-truong-nha-o-tai-tp-ho-chi-minh-a256572.html",
    "https://saovietcorp.vn/gia-chung-cu-bat-dong-san-du-kien-tang-manh-trong-nam-2026.html",
    "https://cafef.vn/gia-chung-cu-tphcm-tiep-tuc-tang-bat-chap-lai-suat-cao-vi-mot-ly-do-dac-biet-188260407143006378.chn",
    "https://vir.com.vn/property-developers-diversify-funding-sources-amid-tighter-credit-151307.html",
]

BDS_TEXT_SUMMARY = f"""=== TÓM TẮT THỊ TRƯỜNG BẤT ĐỘNG SẢN CHUNG CƯ TP. HỒ CHÍ MINH – Cập nhật {TODAY} ===

## Tổng quan Quý I & II/2026

### Giá cả
- Giá sơ cấp trung bình TPHCM: **~100 triệu đồng/m²** (khoảng **3.900 USD/m²**)
- Phân khúc hạng sang/A: **120–150 triệu đồng/m²** tại khu trung tâm
- **56%** nguồn cung căn hộ TPHCM vượt mức 110 triệu đồng/m²
- Giá sơ cấp tăng trung bình **3% mỗi quý** – xu hướng tiếp tục neo cao

### Giao dịch & Thanh khoản
- Quý I/2026: giao dịch đạt ~3.300 sản phẩm (giảm ~68% so với quý trước)
- Căn hộ hạng A chiếm tỷ trọng lớn nhất trong giao dịch
- Mức độ quan tâm chung cư tăng 4–7% (tháng 3/2026 vs. tháng 12/2025)

### Nguồn cung
- 2026: dự kiến ~5.500 căn mới đưa ra thị trường TPHCM
- Phân khúc hạng A tiếp tục chiếm ưu thế; >42% mở bán mới có giá dưới 60 triệu/m²
- Dự báo đến 2028: hơn 15.000 sản phẩm (tăng trưởng vững chắc)
- ~80 dự án tồn đọng đã được giải quyết, giải phóng nguồn đất mới

## Nguyên nhân giá tăng

1. **Chi phí đầu vào cao:** giá đất, vật liệu xây dựng tăng mạnh
2. **Tiền sử dụng đất mới:** quy định mới đẩy chi phí phát triển dự án tăng cao
3. **Nguồn cung khan hiếm:** pháp lý kéo dài, vốn tín dụng thắt chặt
4. **Nhu cầu thực cao:** 67% người mua để ở, 30% đầu tư cho thuê, chỉ 4% lướt sóng

## Tình hình theo khu vực

### Khu Đông (TP. Thủ Đức)
- Chiếm ~50% nguồn cung toàn thành phố
- Dự kiến bổ sung 58.000 căn từ 80 dự án giai đoạn 2026–2028
- Giá phổ biến: **50–100 triệu đồng/m²**
- Lợi thế: Vành đai 3 thông xe tháng 6/2026, Metro, hạ tầng đồng bộ

### Khu Nam (Q.7 cũ & vùng giáp ranh)
- Giá dao động: **80–110 triệu đồng/m²** tại các dự án mới
- Cần Giờ, Cần Giuộc, Nhà Bè là các điểm nóng nhà phố/biệt thự

## Quý II/2026: "Nín thở chờ lực cầu"

- Nguồn cung tiếp tục hạn chế, giá chưa hạ nhiệt
- Sức cầu duy trì ở mức thấp do mặt bằng giá cao, tâm lý thận trọng
- Thị trường tập trung vào dự án quy mô lớn, đầu tư bài bản, uy tín

## Xu hướng & Dự báo

- Chung cư vẫn là kênh đầu tư hấp dẫn nhờ nhu cầu ở thực ổn định
- Người mua dịch chuyển ra vùng ven (Bình Dương, Long An, Đồng Nai) khi giá TPHCM quá cao
- Thị trường đang hướng tới minh bạch hơn với Luật Đất đai 2024 có hiệu lực

Nguồn: Tổng hợp từ CafeF, VietnamPlus, Tạp chí KTTC, VnEconomy, Tiền Phong, Tuổi Trẻ, Người Lao Động, NhaDauTu, Pháp Luật TP.HCM, 24HMoney, Doanh nghiệp hội nhập (tháng 4/2026)
"""


async def add_url_sources(
    client: NotebookLMClient, notebook_id: str, urls: list[str], label: str
) -> None:
    """Thêm danh sách URL làm sources vào notebook."""
    print(f"\n[{label}] Thêm {len(urls)} URL sources...")
    for i, url in enumerate(urls, 1):
        try:
            await client.sources.add_url(notebook_id, url)
            print(f"  [{i}/{len(urls)}] OK: {url[:80]}")
        except Exception as e:
            print(f"  [{i}/{len(urls)}] LỖI ({url[:60]}...): {e}")


async def add_text_source(
    client: NotebookLMClient, notebook_id: str, text: str, title: str
) -> None:
    """Thêm tóm tắt văn bản làm source vào notebook."""
    print(f"\nThêm text source: '{title}'...")
    try:
        await client.sources.add_text(notebook_id, title, text)
        print(f"  OK: '{title}'")
    except Exception as e:
        print(f"  LỖI: {e}")


async def main() -> None:
    print(f"=== Thêm sources ngày {TODAY} ===")
    print("Kết nối tới NotebookLM...")

    async with await NotebookLMClient.from_storage() as client:
        # ── Notebook 1: IKI Village & An Khai Hung ──────────────────────────
        print(f"\n{'─'*60}")
        print("NOTEBOOK 1: IKI Village & An Khai Hung")
        print(f"ID: {NOTEBOOK_IKI}")
        print(f"{'─'*60}")

        await add_url_sources(client, NOTEBOOK_IKI, IKI_URLS, "IKI Village")
        await add_text_source(
            client,
            NOTEBOOK_IKI,
            IKI_TEXT_SUMMARY,
            f"Tóm tắt IKI Village & An Khai Hung – {TODAY}",
        )

        # ── Notebook 2: Bất động sản TPHCM ──────────────────────────────────
        print(f"\n{'─'*60}")
        print("NOTEBOOK 2: Bất động sản chung cư TPHCM")
        print(f"ID: {NOTEBOOK_BDS}")
        print(f"{'─'*60}")

        await add_url_sources(client, NOTEBOOK_BDS, BDS_URLS, "BĐS TPHCM")
        await add_text_source(
            client,
            NOTEBOOK_BDS,
            BDS_TEXT_SUMMARY,
            f"Tóm tắt thị trường BĐS chung cư TPHCM – {TODAY}",
        )

    print(f"\n✓ Hoàn tất! Đã cập nhật sources cho cả 2 notebooks ngày {TODAY}.")


if __name__ == "__main__":
    asyncio.run(main())
