#!/usr/bin/env python3
"""
Daily update script: Adds latest news sources to NotebookLM notebooks.

Notebook 1 (IKI Village / An Khải Hưng):
  https://notebooklm.google.com/notebook/fedff7a0-887a-485c-bb52-7f7174c9c429

Notebook 2 (BĐS TP.HCM):
  https://notebooklm.google.com/notebook/c12f14d9-2ae4-41d5-bdcc-38843b4d0498

Usage:
  source .venv/bin/activate
  python add_sources_daily.py
"""

import asyncio
import sys
from datetime import date

from notebooklm import NotebookLMClient

NOTEBOOK_IKI = "fedff7a0-887a-485c-bb52-7f7174c9c429"
NOTEBOOK_BDS = "c12f14d9-2ae4-41d5-bdcc-38843b4d0498"

# --- IKI Village / An Khải Hưng URLs (June 2026) ---
IKI_URLS = [
    "https://dantri.com.vn/bat-dong-san/du-an-iki-village-mat-tien-vanh-dai-3-tphcm-chinh-thuc-khoi-cong-20260417214111369.htm",
    "https://vietnamnet.vn/khoi-cong-du-an-iki-village-tai-cua-ngo-phia-dong-tp-hcm-2507810.html",
    "https://vir.com.vn/an-khai-hung-launches-iki-village-residential-project-in-ho-chi-minh-city-150942.html",
    "https://nhipcaudautu.vn/su-kien-doanh-nghiep/an-khai-hung-khoi-cong-iki-village-he-sinh-thai-an-tru-thinh-vuong-3364886/",
    "https://thitruongtaichinhtiente.vn/an-khai-hung-khoi-cong-iki-village-tai-mat-tien-vanh-dai-3-82235.html",
    "https://thuonggiaonline.vn/an-khai-hung-khoi-cong-du-an-iki-village-tai-khu-dong-tp-ho-chi-minh-post569603.html",
    "https://baovanhoa.vn/kinh-te/vanh-dai-3-mo-truc-ket-noi-iki-village-dinh-hinh-an-tru-thinh-vuong-222256.html",
    "https://doanhnghiepkinhtexanh.vn/an-khai-hung-khoi-cong-du-an-iki-village-bo-sung-nguon-cung-can-ho-song-xanh-tai-khu-dong-tphcm-a47167.html",
    "https://robbreport.com.vn/an-khai-hung-khoi-cong-iki-village-he-sinh-thai-an-tru-thinh-vuong",
    "https://vccinews.vn/news/63142/an-khai-hung-khoi-cong-iki-village-he-sinh-thai-%E2%80%9Can-tru-%E2%80%93-thinh-vuong%E2%80%9D.html",
    "https://nudoanhnhan.net/an-khai-hung-khoi-cong-iki-village-he-sinh-thai-an-tru-thinh-vuong.html",
    "https://vnexpress.net/vanh-dai-3-tp-hcm-tao-loi-the-cho-can-ho-iki-village-5066388.html",
    "https://cafeland.vn/du-an/iki-village-du-an-can-ho-tai-tphcm-5359.html",
    "https://skyreal.com.vn/du-an/iki-village/",
    "https://duongquoccuongbds.com/du-an/iki-village-du-an-can-ho-tai-tphcm-5359-html/",
    "https://ankhaihung.vn/du-an/iki-vn/",
]

# --- BĐS TP.HCM URLs (June 2026) ---
BDS_URLS = [
    "https://doanhnghiephoinhap.vn/bat-dong-san-tphcm-quy-ii2026-thi-truong-nin-tho-cho-luc-cau-gia-van-chua-ha-nhiet-132477.html",
    "https://vietnamnet.vn/gia-can-ho-tphcm-lap-dinh-gan-200-trieu-dong-m2-nguoi-mua-cho-doi-va-quan-sat-2522910.html",
    "https://tienphong.vn/ly-do-gia-can-ho-chung-cu-o-tphcm-tang-vot-nam-2026-post1813376.tpo",
    "https://laodong.vn/bat-dong-san/du-bao-bat-ngo-ve-thi-truong-chung-cu-ha-noi-va-tphcm-nam-2026-1637234.ldo",
    "https://nhipsongnhadat.vn/mxh/bung-no-nguon-cung-can-ho-dong-bac-tp-hcm-tu-quy-ii-2026-gia-tren-60-trieu-m2.html",
    "https://vietbao.vn/nghich-ly-bat-dong-san-tp-hcm-gia-can-ho-trung-tam-dat-do-vung-ven-kho-hut-nguoi-mua-594334.html",
    "https://baodauthau.vn/dia-oc-tphcm-2026-chu-ky-moi-tren-nen-gia-cao-va-cu-hich-can-bien-post191888.html",
    "https://doanhnghiephoinhap.vn/thi-truong-can-ho-tpho-chi-minh-tai-can-bang-xu-huong-dich-chuyen-manh-ra-vung-ven-138580.html",
    "https://congluan.vn/nam-2026-se-bung-no-nguon-cung-can-ho-gia-co-ha-nhiet-khong-10327804.html",
    "https://cafef.vn/chuyen-gia-du-doan-gia-chung-cu-2026-188260128145910316.chn",
    "https://vietstock.vn/2026/03/can-ho-vung-giap-ranh-tp-hcm-dua-tang-gia-4220-1412574.htm",
    "https://saovietcorp.vn/gia-chung-cu-bat-dong-san-du-kien-tang-manh-trong-nam-2026.html",
    "https://www.24h.com.vn/kinh-doanh/gia-chung-cu-tphcm-lai-lap-dinh-moi-c161a1767067.html",
    "https://vnexpress.net/gia-nha-tp-hcm-2026-toi-mua-chung-cu-thay-vi-nha-trong-hem-5082268.html",
    "https://vietnamfinance.vn/lai-suat-tang-co-de-doa-thi-truong-chung-cu-2026-d142289.html",
]

# --- Text summary to add as a text source ---
IKI_SUMMARY = f"""# Cập nhật IKI Village & An Khải Hưng – {date.today().isoformat()}

## Khởi công
- Lễ khởi công diễn ra ngày 17/4/2026 tại phường Long Phước, TP.HCM
- Vị trí: mặt tiền Vành đai 3, khu cửa ngõ phía Đông TP.HCM
- Quy mô: 5,1 ha, 2 tòa tháp, 424 căn hộ có sân vườn riêng tư 100%

## Đặc điểm nổi bật
- Hướng nhìn sông: >90% căn hộ mở ra tầm nhìn sông Tắc và kênh Trâu Trâu
- Định vị: hệ sinh thái "An Trú – Thịnh Vượng", xu hướng Wellness Living
- Đối tác thi công: Bachy Soletanche (cọc), Nagecco (thiết kế tổng thể),
  Belt Collins (cảnh quan), CBRE (vận hành), Core Asia (quản lý dự án)

## Tiến độ & thương mại
- Dự kiến ra mắt thị trường: Q3/2026
- Dự kiến bàn giao: Q1/2028 (hoàn thiện + nội thất liền tường)
- Kết nối hạ tầng: Vành đai 3 dự kiến thông xe tháng 6/2026; nối sân bay
  Long Thành, trung tâm TP.HCM, các khu kinh tế trọng điểm phía Nam

## Về chủ đầu tư An Khải Hưng
- Website: ankhaihung.vn
- Phân khúc: căn hộ xanh, sức khoẻ, cao cấp khu Đông TP.HCM

Nguồn: DanTri, VietnamNet, VIR, NhipCauDauTu, ThiTruongTaiChinhTienTe,
ThươngGia, BaoVanHoa, DoanhNghiepKinhTeXanh, RobbReport.vn, VCCINews (tháng 6/2026)
"""

BDS_SUMMARY = f"""# Cập nhật thị trường BĐS chung cư TP.HCM – {date.today().isoformat()}

## Giá sơ cấp lập đỉnh
- Giá căn hộ sơ cấp trung bình: ~7.300 USD/m² (~190 triệu VNĐ/m²)
- Tăng ~19% so với quý trước, tăng ~53% so với cùng kỳ 2025
- Khu trung tâm: một số dự án chạm 120–150 triệu VNĐ/m²

## Thanh khoản suy yếu
- Giao dịch mới Q1/2026: <1.000 căn ≈ 25% nguồn cung tung ra
- Giảm 74% so với quý trước; giảm 31% so với cùng kỳ 2025
- Nguyên nhân: tín dụng thắt chặt, lãi suất tăng, giá vượt khả năng chi trả

## Nguồn cung
- Khu Đông chiếm ~80% tổng nguồn cung mở bán mới
- Đông Bắc TP.HCM bùng nổ từ Q2/2026, giá 60+ triệu VNĐ/m²
- Vùng ven (giáp ranh) tăng mạnh nhờ hạ tầng + giá cạnh tranh

## Xu hướng
- Người mua thực "chờ đợi và quan sát" chính sách tiền tệ
- Áp lực giá đang đẩy cầu ra ngoài lõi trung tâm
- Chuyên gia nhận định chu kỳ mới đang hình thành trên nền giá cao

## Thống kê thị trường (T6/2026)
- Tổng căn hộ cần bán TP.HCM: ~7.412 căn/ngày
- Giá giao dịch: 2,7 tỷ – 11,9 tỷ VNĐ/căn (TB: ~3,68 tỷ)
- Thủ Đức tăng 6,1% MoM, 25,2% YoY

Nguồn: VietnamNet, TienPhong, DoanhNghiepHoiNhap, LaoDong, NhipSongNhaDat,
VietBao, BaoDauThau, CongLuan, CafeF, VietStock, SaoVietCorp (tháng 6/2026)
"""


async def add_url_with_retry(client, notebook_id: str, url: str, max_retries: int = 2):
    """Add a URL source, skipping if it fails (may already exist or be inaccessible)."""
    for attempt in range(max_retries):
        try:
            source = await client.sources.add_url(notebook_id, url)
            print(f"  ✓ Added URL: {url[:80]}")
            return source
        except Exception as e:
            err = str(e)
            if "already exists" in err.lower() or "duplicate" in err.lower():
                print(f"  ~ Skipped (already exists): {url[:80]}")
                return None
            if attempt < max_retries - 1:
                await asyncio.sleep(2)
            else:
                print(f"  ✗ Failed: {url[:80]}\n    Error: {err[:100]}")
                return None


async def main():
    today = date.today().isoformat()

    async with await NotebookLMClient.from_storage() as client:
        # ── Notebook 1: IKI Village / An Khải Hưng ──────────────────────────
        print(f"\n=== Notebook 1: IKI Village / An Khải Hưng [{today}] ===")
        print("Adding text summary...")
        try:
            await client.sources.add_text(
                NOTEBOOK_IKI,
                IKI_SUMMARY,
                title=f"Tóm tắt IKI Village & An Khải Hưng – {today}",
            )
            print("  ✓ Text summary added")
        except Exception as e:
            print(f"  ✗ Text summary failed: {e}")

        print(f"Adding {len(IKI_URLS)} URLs...")
        for url in IKI_URLS:
            await add_url_with_retry(client, NOTEBOOK_IKI, url)
            await asyncio.sleep(1)  # rate-limit courtesy

        # ── Notebook 2: BĐS TP.HCM ──────────────────────────────────────────
        print(f"\n=== Notebook 2: BĐS chung cư TP.HCM [{today}] ===")
        print("Adding text summary...")
        try:
            await client.sources.add_text(
                NOTEBOOK_BDS,
                BDS_SUMMARY,
                title=f"Cập nhật thị trường BĐS TP.HCM – {today}",
            )
            print("  ✓ Text summary added")
        except Exception as e:
            print(f"  ✗ Text summary failed: {e}")

        print(f"Adding {len(BDS_URLS)} URLs...")
        for url in BDS_URLS:
            await add_url_with_retry(client, NOTEBOOK_BDS, url)
            await asyncio.sleep(1)

    print("\n✅ Done!")


if __name__ == "__main__":
    asyncio.run(main())
