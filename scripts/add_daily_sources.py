#!/usr/bin/env python3
"""
Script tự động thêm tin tức mới nhất vào 2 notebooks NotebookLM.
Chạy hàng ngày để cập nhật thông tin mới nhất.

Ngày: 2026-06-09

Notebooks:
  1. IKI Village & An Khai Hung: fedff7a0-887a-485c-bb52-7f7174c9c429
  2. BDS TP.HCM: c12f14d9-2ae4-41d5-bdcc-38843b4d0498

Cách chạy:
  python scripts/add_daily_sources.py

Yêu cầu auth:
  notebooklm login   # Lần đầu
  # hoặc
  export NOTEBOOKLM_AUTH_JSON='<nội dung storage_state.json>'
"""

import asyncio
import sys
import os
from datetime import date

# Thêm src vào path nếu chạy từ repo
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'src'))

from notebooklm import NotebookLMClient

TODAY = date.today().isoformat()

# ─── Notebook IDs ───────────────────────────────────────────────
NB_IKI = "fedff7a0-887a-485c-bb52-7f7174c9c429"
NB_BDS = "c12f14d9-2ae4-41d5-bdcc-38843b4d0498"

# ─── URLs & nội dung về IKI Village / An Khai Hung ──────────────
IKI_URLS = [
    # VnExpress - Vành đai 3 tạo lợi thế cho IKI Village
    "https://vnexpress.net/vanh-dai-3-tp-hcm-tao-loi-the-cho-can-ho-iki-village-5066388.html",
    # Dantri - IKI Village khởi công tháng 4/2026
    "https://dantri.com.vn/bat-dong-san/du-an-iki-village-mat-tien-vanh-dai-3-tphcm-chinh-thuc-khoi-cong-20260417214111369.htm",
    # VietnamNet - Khởi công IKI Village cửa ngõ phía Đông
    "https://vietnamnet.vn/khoi-cong-du-an-iki-village-tai-cua-ngo-phia-dong-tp-hcm-2507810.html",
    # Nhịp cầu đầu tư - An Khải Hưng khởi công IKI Village
    "https://nhipcaudautu.vn/su-kien-doanh-nghiep/an-khai-hung-khoi-cong-iki-village-he-sinh-thai-an-tru-thinh-vuong-3364886/",
    # Thương gia Online
    "https://thuonggiaonline.vn/an-khai-hung-khoi-cong-du-an-iki-village-tai-khu-dong-tp-ho-chi-minh-post569603.html",
    # Thị trường tài chính tiền tệ
    "https://thitruongtaichinhtiente.vn/an-khai-hung-khoi-cong-iki-village-tai-mat-tien-vanh-dai-3-82235.html",
    # VIR (tiếng Anh)
    "https://vir.com.vn/an-khai-hung-launches-iki-village-residential-project-in-ho-chi-minh-city-150942.html",
    # Báo Văn Hóa - Vành đai 3 mở trục kết nối IKI Village
    "https://baovanhoa.vn/kinh-te/vanh-dai-3-mo-truc-ket-noi-iki-village-dinh-hinh-an-tru-thinh-vuong-222256.html",
    # Doanh nghiệp kinh tế xanh
    "https://doanhnghiepkinhtexanh.vn/an-khai-hung-khoi-cong-du-an-iki-village-bo-sung-nguon-cung-can-ho-song-xanh-tai-khu-dong-tphcm-a47167.html",
    # Du lịch TPHCM
    "https://tcdulichtphcm.vn/tin-trong-nuoc/khoi-cong-du-an-iki-village-tai-mat-tien-vanh-dai-3-c6a112273.html",
]

# Tóm tắt nội dung về IKI Village (dạng text source - dùng khi URL bị block)
IKI_TEXT_SUMMARY = f"""=== CẬP NHẬT IKI VILLAGE & AN KHẢI HƯNG - {TODAY} ===

## Thông tin dự án IKI Village

**Chủ đầu tư:** An Khải Hưng Investment (hoạt động từ 2017)
**Địa điểm:** Đường Lò Lu nối dài, Phường Long Phước, TP.HCM (Khu Đông)
**Quy mô:** 5,1 hecta, 2 tòa tháp, 424 căn hộ
**Đặc điểm:** 100% căn hộ có vườn riêng (private gardens)

## Tiến độ & Lịch trình

- **17/4/2026:** Chính thức khởi công dự án
- **Q3/2026:** Dự kiến mở bán ra thị trường
- **Q1/2028:** Dự kiến bàn giao căn hộ hoàn thiện (bao gồm bếp, WC, nội thất cao cấp)

## Vị trí chiến lược

IKI Village nằm tại mặt tiền Vành đai 3 - trục giao thông chiến lược kết nối:
- TP.HCM trung tâm
- Sân bay quốc tế Long Thành
- Các khu kinh tế trọng điểm phía Nam (Đồng Nai - TP.HCM - Tây Ninh/Long An)

Vành đai 3 dài hơn 100km, 8 làn xe, dự kiến thông xe vào tháng 6/2026.
Dự án tiếp giáp 2 mặt nước: Sông Tắc và kênh Trâu Trảu.
Kết nối qua nút giao Gò Công lên Vành đai 3.

## Hệ sinh thái & Tiện ích

Triết lý "An Trú - Thịnh Vượng":
- Khu vực chăm sóc sức khỏe toàn diện (wellness center)
- Buồng oxy, liệu pháp ánh sáng, chương trình detox cá nhân hóa
- Thiết kế tích hợp vườn trong từng căn hộ

## CSR

An Khải Hưng đóng góp 1 tỷ VND cho Quỹ Living Heritage Foundation - bảo tồn và lan truyền giá trị sống của người Việt tiêu biểu.

## Nguồn thông tin

- VnExpress: https://vnexpress.net/vanh-dai-3-tp-hcm-tao-loi-the-cho-can-ho-iki-village-5066388.html
- Dantri: https://dantri.com.vn/bat-dong-san/du-an-iki-village-mat-tien-vanh-dai-3-tphcm-chinh-thuc-khoi-cong-20260417214111369.htm
- VietnamNet: https://vietnamnet.vn/khoi-cong-du-an-iki-village-tai-cua-ngo-phia-dong-tp-hcm-2507810.html
- VIR (EN): https://vir.com.vn/an-khai-hung-launches-iki-village-residential-project-in-ho-chi-minh-city-150942.html
"""

# ─── URLs về BDS TP.HCM ─────────────────────────────────────────
BDS_URLS = [
    # 24HMoney - Giá nhà lập đỉnh Q1/2026
    "https://24hmoney.vn/news/thi-truong-bat-dong-san-quy-i-2026-gia-nha-lap-dinh-nhung-thanh-khoan-cham-lai-c3a2771117.html",
    # Savills - BDS TP.HCM Q1/2026
    "https://vn.savills.com.vn/blog/article/235337/vietnam-viet/thi-truong-bds-tp-hcm-q1-2026-suc-chong-chiu-vi-mo-va-cuoc-sang-loc-thanh-khoan-gan-lien-voi-nhu-cau-thuc.aspx",
    # Báo Tin Tức - BDS TP.HCM Bài 1: Đại tái cấu trúc
    "https://baomoi.com/buc-tranh-bat-dong-san-tp-ho-chi-minh-bai-1-cuoc-dai-tai-cau-truc-dia-oc-phia-nam-c55343185.epi",
    # Báo Tin Tức - BDS TP.HCM Bài 2: Dòng vốn ngoại
    "https://baomoi.com/buc-tranh-bat-dong-san-tp-ho-chi-minh-bai-2-dong-von-ngoai-do-ve-dia-oc-phia-nam-c55343435.epi",
    # Báo Tin Tức - BDS TP.HCM Bài 3: Nhà ở xã hội
    "https://baomoi.com/buc-tranh-bat-dong-san-tp-ho-chi-minh-bai-3-nha-o-xa-hoi-va-khu-cong-nghiep-don-dong-von-moi-c55343434.epi",
    # Báo Tin Tức - BDS TP.HCM Bài cuối: Hạ tầng
    "https://baotintuc.vn/bat-dong-san/buc-tranh-bat-dong-san-tp-ho-chi-minh-bai-cuoi-ha-tang-dan-duong-cho-chu-ky-moi-20260605135811921.htm",
    # Báo Đấu Thầu - Thanh khoản suy yếu Q1/2026
    "https://baodauthau.vn/bat-dong-san-tphcm-quy-i2026-thanh-khoan-suy-yeu-thi-truong-tu-sang-loc-post196963.html",
    # Tiền Phong - Lý do giá căn hộ tăng vọt
    "https://tienphong.vn/ly-do-gia-can-ho-chung-cu-o-tphcm-tang-vot-nam-2026-post1813376.tpo",
    # Nhịp sống nhà đất - Nguồn cung khu Đông Bắc
    "https://nhipsongnhadat.vn/mxh/bung-no-nguon-cung-can-ho-dong-bac-tp-hcm-tu-quy-ii-2026-gia-tren-60-trieu-m2.html",
    # VietnamBiz - Ba nghịch lý thị trường địa ốc
    "https://vietnambiz.vn/ba-nghich-ly-thach-thuc-thi-truong-dia-oc-2026-20262236484684.htm",
    # CafeLand - Triển vọng thị trường nhà ở TP.HCM 2026
    "https://cafeland.vn/tin-tuc/he-lo-trien-vong-thi-truong-nha-o-tphcm-nam-2026-khi-cac-dai-du-an-nhap-cuoc-147565.html",
    # CafeLand - Giá căn hộ lập mặt bằng mới
    "https://cafeland.vn/tin-tuc/gia-can-ho-tphcm-lap-mat-bang-moi-nguoi-mua-nha-roi-vao-the-mac-ket-149568.html",
    # Báo Văn Hóa - BDS 2026 tiếp tục nóng nhờ gỡ pháp lý
    "https://baovanhoa.vn/kinh-te/thi-truong-bat-dong-san-2026-chung-cu-ha-noi-tphcm-tiep-tuc-nong-nho-go-vuong-phap-ly-226494.html",
    # CBRE - Dự án tăng giá 50%
    "https://cafef.vn/cbre-xuat-hien-du-an-chung-cu-tphcm-mo-ban-giai-doan-sau-tang-gia-len-toi-50-188260114074705313.chn",
    # VietnamBiz - Nguồn cung dự báo tăng tiến sát 100k sản phẩm
    "https://vietnambiz.vn/nguon-cung-can-ho-duoc-du-bao-tang-manh-tro-lai-tien-sat-moc-100000-san-pham-202642015231381.htm",
]

# Tóm tắt nội dung BDS TP.HCM (text source)
BDS_TEXT_SUMMARY = f"""=== CẬP NHẬT THỊ TRƯỜNG BDS CHUNG CƯ TP.HCM - {TODAY} ===

## Giá Căn Hộ Chung Cư TP.HCM 2026

### Mặt bằng giá hiện tại:
- Giá sơ cấp trung bình: ~100 triệu đồng/m²
- Phân khúc trung tâm: 120–150 triệu đồng/m²
- Hơn 43% nguồn cung mới có giá trên 120 triệu đồng/m²
- Giá sơ cấp trung bình theo USD: ~7.800 USD/m²
- So sánh: Căn hộ 42m² năm 2024–2025 giá 1,5–2 tỷ → năm 2026 tăng lên 3–3,5 tỷ đồng
- Khu Đông Bắc TP.HCM: giá trên 60 triệu/m² (The Emerald Boulevard: 62,6 triệu/m² chưa VAT)

### Nguyên nhân tăng giá:
- Giá đất đầu vào tăng vọt
- Chi phí vật liệu xây dựng tăng (đặc biệt từ Q2/2026)
- Lãi vay, nhân công, pháp lý kéo dài
- Số dự án CBRE ghi nhận tăng giá bán giai đoạn sau lên tới 50%

## Nguồn Cung & Thanh Khoản

### Quý I/2026 (theo Savills & Báo Đấu Thầu):
- Tỷ lệ hấp thụ: 3–40% tùy phân khúc (thấp hơn đáng kể giai đoạn sôi động)
- Căn hộ vừa túi tiền: tỷ lệ hấp thụ cao hơn TB thị trường ~10 điểm %
- Căn hộ dịch vụ: công suất thuê 84%, giá thuê tiếp tục tăng
- Thị trường tự "sàng lọc": thanh khoản chậm nhưng không sụt giảm

### Quý II/2026 (theo Batdongsan.com.vn):
- Không còn suy giảm nhưng chưa bùng nổ - đang "chuyển trạng thái"
- Khu Đông Bắc TP.HCM là tâm điểm nguồn cung mới
- ~60% nguồn cung từ khu vực phía Đông thành phố

### Dự báo cả năm 2026:
- Nguồn cung TP.HCM (cũ) dự kiến tăng gấp đôi so với 2025
- Toàn vùng phía Nam (TP.HCM + Bình Dương + Đồng Nai + Long An + BRVT): >50.000 sản phẩm mới
  - 65% căn hộ, 35% nhà phố
- Nguồn cung tiến sát mốc 100.000 sản phẩm toàn quốc

## Áp Lực Tài Chính Thị Trường

- 2026 là "đỉnh lũ" trái phiếu doanh nghiệp đáo hạn
- Tổng TPDN phi ngân hàng đáo hạn 2026: ~78.000 tỷ đồng (gần gấp đôi 2025)
- Đây là thách thức lớn cho nhiều chủ đầu tư BDS

## Dòng Vốn Ngoại

- 5 tháng đầu 2026: Dòng vốn ngoại vào TP.HCM đạt gần 4 tỷ USD (+20% so cùng kỳ)
- Nhiều dự án lớn của tập đoàn nước ngoài nhập cuộc thị trường

## Các Dự Án Nổi Bật Q2/2026 Khu Đông TP.HCM

- Swiss-Belresidence Upper East (360 căn, Thủ Đức)
- Eco Smart City - Lotte (12.500 căn, Thủ Đức)
- Vinhomes Lotus Migga (3.800 căn)
- Masteri Thanh Da (Quận 1)
- The Emerald Boulevard (khu Đông Bắc, 62,6 triệu/m²)
- IKI Village - An Khải Hưng (424 căn, mặt tiền Vành đai 3, Long Phước)

## Ba Nghịch Lý Thách Thức Thị Trường 2026 (theo VietnamBiz)

1. Nguồn cung nhiều nhưng thanh khoản chậm
2. Giá tăng nhưng nhu cầu thực hạn chế bởi thu nhập
3. Pháp lý được gỡ nhưng thủ tục vẫn còn phức tạp

## Nhà Ở Xã Hội

- Một dự án NOXH tại TP.HCM có "tỷ lệ chọi" kỷ lục: 12.000 người đăng ký cho 750 căn
- Phản ánh nhu cầu nhà giá rẻ cực kỳ cao

## Nguồn thông tin

- Savills VN Q1/2026: https://vn.savills.com.vn/blog/article/235337/...
- 24HMoney: https://24hmoney.vn/news/thi-truong-bat-dong-san-quy-i-2026...
- Báo Tin Tức TTXVN (series 4 bài): https://baotintuc.vn/bat-dong-san/...
- CafeLand: https://cafeland.vn/tin-tuc/he-lo-trien-vong-thi-truong-nha-o-tphcm...
- VietnamBiz: https://vietnambiz.vn/ba-nghich-ly-thach-thuc-thi-truong-dia-oc-2026...
- Tiền Phong: https://tienphong.vn/ly-do-gia-can-ho-chung-cu-o-tphcm-tang-vot...
"""


async def add_sources_to_notebook(client: NotebookLMClient, notebook_id: str,
                                   urls: list[str], text_content: str,
                                   notebook_name: str):
    """Thêm URLs và text content vào notebook."""
    print(f"\n{'='*60}")
    print(f"📓 Notebook: {notebook_name}")
    print(f"   ID: {notebook_id}")
    print(f"{'='*60}")

    # Thêm text summary trước (luôn thành công)
    print(f"\n📝 Thêm tóm tắt dạng text...")
    try:
        title = f"Tóm tắt cập nhật {TODAY}"
        source = await client.sources.add_text(notebook_id, text_content, title=title)
        print(f"   ✅ Text source: {source.id} - '{source.title}'")
    except Exception as e:
        print(f"   ❌ Lỗi thêm text: {e}")

    # Thêm từng URL
    print(f"\n🔗 Thêm {len(urls)} URL sources...")
    success = 0
    failed = []
    for url in urls:
        try:
            source = await client.sources.add_url(notebook_id, url)
            print(f"   ✅ {source.id[:8]}... - {source.title or url[:60]}")
            success += 1
            # Chờ chút để tránh rate limit
            await asyncio.sleep(1)
        except Exception as e:
            short_url = url[:60] + "..." if len(url) > 60 else url
            print(f"   ❌ {short_url}")
            print(f"      Lỗi: {e}")
            failed.append(url)

    print(f"\n📊 Kết quả: {success}/{len(urls)} URL thêm thành công")
    if failed:
        print(f"   {len(failed)} URL thất bại:")
        for u in failed:
            print(f"   - {u[:80]}")

    return success, failed


async def main():
    print("🚀 NotebookLM Daily Source Updater")
    print(f"📅 Ngày: {TODAY}")
    print()

    # Kiểm tra auth
    from notebooklm.auth import AuthTokens
    try:
        auth = await AuthTokens.from_storage()
        print(f"✅ Đã xác thực")
    except Exception as e:
        print(f"❌ Lỗi xác thực: {e}")
        print()
        print("🔑 Cách khắc phục:")
        print("   1. Chạy: notebooklm login")
        print("   2. Hoặc: export NOTEBOOKLM_AUTH_JSON='<nội dung storage_state.json>'")
        sys.exit(1)

    async with await NotebookLMClient.from_storage() as client:
        # Notebook 1: IKI Village & An Khai Hung
        await add_sources_to_notebook(
            client,
            NB_IKI,
            IKI_URLS,
            IKI_TEXT_SUMMARY,
            "IKI Village & An Khai Hung"
        )

        print()
        await asyncio.sleep(2)

        # Notebook 2: BDS TP.HCM
        await add_sources_to_notebook(
            client,
            NB_BDS,
            BDS_URLS,
            BDS_TEXT_SUMMARY,
            "Thị trường BDS Chung Cư TP.HCM"
        )

    print("\n✅ Hoàn tất!")


if __name__ == "__main__":
    asyncio.run(main())
