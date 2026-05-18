#!/usr/bin/env python3
"""
Thêm nguồn tin tức mới nhất vào các NotebookLM notebooks.

Cần biến môi trường:
  NOTEBOOKLM_AUTH_JSON  - Nội dung JSON của storage_state.json (từ `notebooklm login`)

Chạy:
  export NOTEBOOKLM_AUTH_JSON='{ "cookies": [...], ... }'
  python scripts/add_daily_sources.py
"""

import asyncio
import os
import sys
from datetime import date

# Notebook IDs
NOTEBOOK_IKI = "fedff7a0-887a-485c-bb52-7f7174c9c429"
NOTEBOOK_BDS = "c12f14d9-2ae4-41d5-bdcc-38843b4d0498"

TODAY = date.today().isoformat()

# ─── Notebook 1: IKI Village & An Khải Hưng ──────────────────────────────────
IKI_URLS = [
    "https://dantri.com.vn/bat-dong-san/du-an-iki-village-mat-tien-vanh-dai-3-tphcm-chinh-thuc-khoi-cong-20260417214111369.htm",
    "https://tuoitre.vn/lan-dau-tien-tp-hcm-co-du-an-bat-dong-san-dua-san-vuon-xanh-vao-100-can-ho-20260417132829381.htm",
    "https://vietnamnet.vn/khoi-cong-du-an-iki-village-tai-cua-ngo-phia-dong-tp-hcm-2507810.html",
    "https://vnexpress.net/vanh-dai-3-tp-hcm-tao-loi-the-cho-can-ho-iki-village-5066388.html",
    "https://cafef.vn/vanh-dai-3-mo-truc-ket-noi-iki-village-dinh-hinh-an-tru-thinh-vuong-188260424170723056.chn",
    "https://nhipcaudautu.vn/su-kien-doanh-nghiep/an-khai-hung-khoi-cong-iki-village-he-sinh-thai-an-tru-thinh-vuong-3364886/",
    "https://thitruongtaichinhtiente.vn/an-khai-hung-khoi-cong-iki-village-tai-mat-tien-vanh-dai-3-82235.html",
    "https://doanhnghiepkinhtexanh.vn/an-khai-hung-khoi-cong-du-an-iki-village-bo-sung-nguon-cung-can-ho-song-xanh-tai-khu-dong-tphcm-a47167.html",
    "https://vir.com.vn/an-khai-hung-launches-iki-village-residential-project-in-ho-chi-minh-city-150942.html",
    "https://baoquocte.vn/chinh-thuc-khoi-cong-du-an-iki-village-383033.html",
    "https://thuonggiaonline.vn/an-khai-hung-khoi-cong-du-an-iki-village-tai-khu-dong-tp-ho-chi-minh-post569603.html",
    "https://giadinhonline.vn/iki-village-noi-thien-nhien-cham-ngo-binh-yen-o-lai-d211809.html",
    "https://news.laodong.vn/ldt/thi-truong/an-khai-hung-khoi-cong-iki-village-he-sinh-thai-an-tru-thinh-vuong-1687010.ldo",
    "https://cafeland.vn/du-an/iki-village-du-an-can-ho-tai-tphcm-5359.html",
    "https://skyreal.com.vn/du-an/iki-village/",
    "https://nagecco.com/khoi-cong-du-an-iki-village-dau-an-chien-luoc-cua-nagecco.html",
    "https://robbreport.com.vn/an-khai-hung-khoi-cong-iki-village-he-sinh-thai-an-tru-thinh-vuong",
    "https://tcdulichtphcm.vn/tin-trong-nuoc/khoi-cong-du-an-iki-village-tai-mat-tien-vanh-dai-3-c6a112273.html",
    "https://nudoanhnhan.net/an-khai-hung-khoi-cong-iki-village-he-sinh-thai-an-tru-thinh-vuong.html",
]

# ─── Notebook 2: Thị trường BĐS TP.HCM ──────────────────────────────────────
BDS_URLS = [
    "https://nhandan.vn/quy-i2026-nguon-cung-can-ho-tang-manh-tai-ha-noi-va-thanh-pho-ho-chi-minh-post954008.html",
    "https://nhandan.vn/dau-2026-nhu-cau-tim-kiem-bat-dong-san-thanh-pho-ho-chi-minh-chiem-50-ca-nuoc-post945905.html",
    "https://tienphong.vn/ly-do-gia-can-ho-chung-cu-o-tphcm-tang-vot-nam-2026-post1813376.tpo",
    "https://cafef.vn/tphcm-gia-can-ho-van-rat-cao-khu-vuc-trung-tam-len-toi-278-trieu-dong-m-188260424064516877.chn",
    "https://www.vietnamplus.vn/gia-ban-chung-cu-moi-tai-ha-noi-va-tphcm-trung-binh-hon-110-trieu-dongm2-post1106868.vnp",
    "https://nhadautu.vn/gia-can-ho-tphcm-tang-3-sau-moi-quy-d104210.html",
    "https://vnexpress.net/chung-cu-tp-hcm-tiep-tuc-tang-gia-5058472.html",
    "https://cafef.vn/cbre-xuat-hien-du-an-chung-cu-tphcm-mo-ban-giai-doan-sau-tang-gia-len-toi-50-188260114074705313.chn",
    "https://plo.vn/tien-su-dung-dat-moi-de-nang-gia-can-ho-so-cap-bat-tang-post904935.html",
    "https://theinvestor.vn/hcmc-apartment-prices-keep-climbing-as-supply-shortfall-persists-d17469.html",
    "https://vir.com.vn/vietnam-real-estate-market-2026-weathering-headwinds-embracing-a-new-cycle-152047.html",
    "https://www.globalpropertyguide.com/asia/vietnam/price-history",
    "https://vietnamnet.vn/en/vietnam-s-housing-market-hit-by-price-and-policy-pressures-2420795.html",
    "https://saovietcorp.vn/gia-chung-cu-bat-dong-san-du-kien-tang-manh-trong-nam-2026.html",
    "https://vietnamfinance.vn/nam-2026-thi-truong-chung-cu-se-nong-hay-lang-d139769.html",
]


async def add_urls_to_notebook(client, notebook_id: str, urls: list[str], label: str) -> None:
    """Thêm danh sách URL vào một notebook, bỏ qua lỗi từng URL."""
    print(f"\n📚 [{label}] Thêm {len(urls)} nguồn vào notebook {notebook_id[:8]}...")
    ok, fail = 0, 0
    for url in urls:
        try:
            src = await client.sources.add_url(notebook_id, url)
            print(f"  ✅ {url[:80]}")
            ok += 1
        except Exception as e:
            print(f"  ❌ {url[:80]}\n     → {e}")
            fail += 1
        await asyncio.sleep(1)  # tránh rate limit

    print(f"\n  Kết quả [{label}]: {ok} thành công, {fail} lỗi")


async def main() -> None:
    if not os.environ.get("NOTEBOOKLM_AUTH_JSON"):
        print(
            "❌ Thiếu biến môi trường NOTEBOOKLM_AUTH_JSON.\n"
            "\n"
            "Cách lấy:\n"
            "  1. Trên máy local, chạy:  notebooklm login\n"
            "  2. Lấy nội dung file:     cat ~/.notebooklm/profiles/default/storage_state.json\n"
            "  3. Xuất biến:             export NOTEBOOKLM_AUTH_JSON='<nội dung JSON>'\n"
            "  4. Chạy lại script này.\n",
            file=sys.stderr,
        )
        sys.exit(1)

    try:
        from notebooklm import NotebookLMClient
    except ImportError:
        print("❌ notebooklm chưa được cài. Chạy: uv pip install -e '.[all]'", file=sys.stderr)
        sys.exit(1)

    print(f"🚀 Cập nhật nguồn ngày {TODAY}")

    async with await NotebookLMClient.from_storage() as client:
        await add_urls_to_notebook(client, NOTEBOOK_IKI, IKI_URLS, "IKI Village / An Khải Hưng")
        await add_urls_to_notebook(client, NOTEBOOK_BDS, BDS_URLS, "BĐS TP.HCM")

    print("\n✅ Hoàn thành!")


if __name__ == "__main__":
    asyncio.run(main())
