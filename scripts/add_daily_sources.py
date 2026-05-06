"""
Script thêm nguồn tin tức hàng ngày vào NotebookLM.

Notebook 1: IKI Village & An Khải Hưng
  ID: fedff7a0-887a-485c-bb52-7f7174c9c429

Notebook 2: Bất động sản TP HCM
  ID: c12f14d9-2ae4-41d5-bdcc-38843b4d0498

Cập nhật ngày: 2026-05-06
"""

import asyncio
import sys

sys.path.insert(0, "src")
from notebooklm import NotebookLMClient

NOTEBOOK_IKI = "fedff7a0-887a-485c-bb52-7f7174c9c429"
NOTEBOOK_BDS = "c12f14d9-2ae4-41d5-bdcc-38843b4d0498"

# --- Nguồn cho Notebook 1: IKI Village & An Khải Hưng ---
SOURCES_IKI = [
    # Khởi công & tổng quan dự án
    "https://thuonggiaonline.vn/an-khai-hung-khoi-cong-du-an-iki-village-tai-khu-dong-tp-ho-chi-minh-post569603.html",
    "https://nhipcaudautu.vn/su-kien-doanh-nghiep/an-khai-hung-khoi-cong-iki-village-he-sinh-thai-an-tru-thinh-vuong-3364886/",
    "https://vietnamnet.vn/khoi-cong-du-an-iki-village-tai-cua-ngo-phia-dong-tp-hcm-2507810.html",
    "https://doanhnghiepkinhtexanh.vn/an-khai-hung-khoi-cong-du-an-iki-village-bo-sung-nguon-cung-can-ho-song-xanh-tai-khu-dong-tphcm-a47167.html",
    # Vành đai 3 & vị trí chiến lược
    "https://vnexpress.net/vanh-dai-3-tp-hcm-tao-loi-the-cho-can-ho-iki-village-5066388.html",
    "https://cafef.vn/vanh-dai-3-mo-truc-ket-noi-iki-village-dinh-hinh-an-tru-thinh-vuong-188260424170723056.chn",
    "https://baovanhoa.vn/kinh-te/vanh-dai-3-mo-truc-ket-noi-iki-village-dinh-hinh-an-tru-thinh-vuong-222256.html",
    # Dự án & thương hiệu An Khải Hưng
    "https://ankhaihung.vn/du-an/iki-vn/",
    "https://cafeland.vn/du-an/iki-village-du-an-can-ho-tai-tphcm-5359.html",
    "https://tcdulichtphcm.vn/tin-trong-nuoc/khoi-cong-du-an-iki-village-tai-mat-tien-vanh-dai-3-c6a112273.html",
    # Thiết kế & trải nghiệm sống
    "https://doanhnhansaigon.vn/iki-village-dem-toi-trai-nghiem-song-biet-thu-giua-tang-khong-335831.html",
    "https://giadinhonline.vn/iki-village-noi-thien-nhien-cham-ngo-binh-yen-o-lai-d211809.html",
    "https://nudoanhnhan.net/an-khai-hung-khoi-cong-iki-village-he-sinh-thai-an-tru-thinh-vuong.html",
    # Báo tiếng Anh
    "https://vir.com.vn/an-khai-hung-launches-iki-village-residential-project-in-ho-chi-minh-city-150942.html",
    # Thông tin tổng hợp
    "https://saigonsouthresidences.com.vn/iki-village-tong-quan-du-an-can-ho-dang-chu-y/",
    "https://canhoquan2.vn/iki-village/",
]

# --- Nguồn cho Notebook 2: Bất động sản TP HCM ---
SOURCES_BDS = [
    # Tổng quan thị trường 2026
    "https://tapchikinhtetaichinh.vn/thi-truong-can-ho-chung-cu-quy-i2026-lech-cung-can-ho-hang-a-ap-dao-153950.html",
    "https://thuongtruong.com.vn/news/thi-truong-bat-dong-san-quy-i2026-gia-can-ho-lap-dinh-thanh-khoan-suy-giam-162690.html",
    "https://sukien.batdongsan.com.vn/khac/toan-canh-thi-truong-bat-dong-san-quy-1-2026-ev10255",
    # Giá căn hộ
    "https://cafef.vn/tphcm-gia-can-ho-van-rat-cao-khu-vuc-trung-tam-len-toi-278-trieu-dong-m-188260424064516877.chn",
    "https://thanhnien.vn/gia-can-ho-tai-trung-tam-tphcm-len-den-binh-quan-102-trieu-dong-m2-185260503165834308.htm",
    "https://voz.vn/t/gia-can-ho-tai-tp-hcm-trung-binh-112-trieu-dong-m2-thiet-lap-mat-bang-moi.1235431/",
    # Chính sách pháp lý
    "https://vtv.vn/thao-go-diem-nghen-phap-ly-ky-vong-khoi-thong-hang-nghin-du-an-bat-dong-san-100260504143059386.htm",
    "https://cafef.vn/tu-nam-2026-loat-chinh-sach-moi-ve-dat-dai-va-xay-dung-co-thay-doi-lon-nguoi-dan-can-nam-ro-188260223082315119.chn",
    "https://baodautu.vn/se-sua-luat-nha-o-va-luat-kinh-doanh-bat-dong-san-trong-nam-2026-tphcm-chot-bang-gia-dat-d472958.html",
    # Nguồn cung & dự báo
    "https://nhandan.vn/quy-i2026-nguon-cung-can-ho-tang-manh-tai-ha-noi-va-thanh-pho-ho-chi-minh-post954008.html",
    "https://nhandan.vn/nam-2026-du-bao-nguon-cung-moi-tiep-tuc-tang-o-ha-noi-va-thanh-pho-ho-chi-minh-post936081.html",
    "https://www.vietnamplus.vn/thi-truong-bat-dong-san-doi-mat-bai-toan-can-bang-do-nguon-cung-tang-manh-post1097054.vnp",
    # Khu Đông TP HCM
    "https://diendandothi.kinhtedothi.vn/khu-dong-tphcm-xuat-hien-nhieu-tiem-nang-ve-thi-truong-bat-dong-san-1868.html",
    # Xu hướng & phân tích
    "https://nhadautu.vn/nam-2026-thi-truong-chuyen-dich-theo-gia-tri-thuc-d104103.html",
    "https://vneconomy.vn/bat-dong-san-2026-phuc-hoi-co-chon-loc-va-bai-toan-can-bang-cung-cau.htm",
    "https://www.xaluannews.com/modules.php?name=News&file=article&sid=3742592",
    # Tín dụng & đầu tư
    "https://vnexpress.net/nam-2026-kho-luot-song-nha-dat-5004390.html",
    "https://www.doanhnhanthuonghieu.vn/2026/02/dau-nam-2026-nhu-cau-tim-kiem-bat-dong-san.html",
    # Báo cáo thị trường
    "https://www.cushmanwakefield.com/vi-vn/vietnam/insights/ho-chi-minh-city-marketbeat",
    "https://vietrealty.pro/tong-hop-thi-truong-bat-dong-san-dau-nam-2026/",
    # Tiếng Anh
    "https://theinvestor.vn/hcmc-calls-for-investment-in-dozens-of-mega-projects-for-2026-2030-d18874.html",
    "https://en.sggp.org.vn/ho-chi-minh-city-targets-61200-property-titles-in-2026-to-clear-project-backlog-post125956.html",
]


async def add_sources_to_notebook(client, notebook_id: str, urls: list[str], label: str):
    print(f"\n{'='*60}")
    print(f"Thêm nguồn vào: {label}")
    print(f"Notebook ID: {notebook_id}")
    print(f"Số nguồn: {len(urls)}")
    print("=" * 60)

    success = 0
    failed = 0
    for i, url in enumerate(urls, 1):
        try:
            print(f"[{i:02d}/{len(urls)}] Đang thêm: {url[:80]}...")
            await client.sources.add_url(notebook_id, url)
            print(f"       ✓ Thành công")
            success += 1
            await asyncio.sleep(2)  # tránh rate limiting
        except Exception as e:
            print(f"       ✗ Lỗi: {e}")
            failed += 1

    print(f"\nKết quả: {success} thành công, {failed} thất bại")
    return success, failed


async def main():
    print("NotebookLM Daily Source Updater - 2026-05-06")
    print("Kết nối với NotebookLM...")

    async with await NotebookLMClient.from_storage() as client:
        # Notebook 1: IKI Village & An Khải Hưng
        s1, f1 = await add_sources_to_notebook(
            client,
            NOTEBOOK_IKI,
            SOURCES_IKI,
            "IKI Village & An Khải Hưng",
        )

        # Notebook 2: BĐS TP HCM
        s2, f2 = await add_sources_to_notebook(
            client,
            NOTEBOOK_BDS,
            SOURCES_BDS,
            "Bất động sản TP HCM",
        )

    print(f"\n{'='*60}")
    print("TỔNG KẾT")
    print(f"  Notebook 1 (IKI Village): {s1} thành công, {f1} thất bại")
    print(f"  Notebook 2 (BĐS HCM):     {s2} thành công, {f2} thất bại")
    print("=" * 60)


if __name__ == "__main__":
    asyncio.run(main())
