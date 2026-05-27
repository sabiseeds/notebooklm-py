"""
add_text_sources.py
Thêm tổng hợp tin tức dạng text vào 2 notebooks NotebookLM
Chạy: python scripts/add_text_sources.py
Yêu cầu: đã login (notebooklm login) hoặc set NOTEBOOKLM_AUTH_JSON
"""

import asyncio
import sys
from datetime import date

sys.path.insert(0, "src")
from notebooklm import NotebookLMClient

NOTEBOOK_IKI = "fedff7a0-887a-485c-bb52-7f7174c9c429"
NOTEBOOK_BDS = "c12f14d9-2ae4-41d5-bdcc-38843b4d0498"
TODAY = date.today().isoformat()

IKI_TEXT = f"""# Cập nhật IKI Village & An Khải Hưng - {TODAY}

## Tổng quan dự án IKI Village

**Chủ đầu tư:** An Khải Hưng Investment
**Địa điểm:** Phường Long Phước, TP. Thủ Đức, TP.HCM (mặt tiền Vành đai 3, đường Lò Lu kéo dài)
**Quy mô:** 5,1 ha, 2 tòa tháp, 424 căn hộ
**Khởi công:** 17/04/2026
**Dự kiến mở bán:** Quý III/2026
**Bàn giao:** Quý I/2028 (hoàn thiện, có vườn riêng, bếp, WC, nội thất tích hợp)

## Đặc điểm nổi bật

- 100% căn hộ có vườn riêng (private garden)
- Hai mặt giáp sông Tắc và kênh Trau Trảu
- Kết nối trực tiếp Vành đai 3 qua nút Gò Công
- Hệ sinh thái wellness: oxygen chamber, light therapy, detox
- Triết lý sống: "An Trú - Thịnh Vượng"

## Vị trí & Hạ tầng

- Giáp Vành đai 3 TP.HCM đang hoàn thiện
- Gần sân bay Long Thành và các khu kinh tế trọng điểm phía Nam
- Kết nối nhanh về trung tâm TP.HCM

## Về An Khải Hưng

- Chủ đầu tư uy tín khu vực Đông TP.HCM
- Cam kết bàn giao nhà hoàn thiện, có sân vườn
- Lễ khởi công 17/4/2026 có đóng góp 1 tỷ đồng cho Quỹ Living Heritage

## Nguồn tham khảo (cập nhật {TODAY})

1. Dân Trí: https://dantri.com.vn/bat-dong-san/du-an-iki-village-mat-tien-vanh-dai-3-tphcm-chinh-thuc-khoi-cong-20260417214111369.htm
2. VnExpress: https://vnexpress.net/vanh-dai-3-tp-hcm-tao-loi-the-cho-can-ho-iki-village-5066388.html
3. VietnamNet: https://vietnamnet.vn/khoi-cong-du-an-iki-village-tai-cua-ngo-phia-dong-tp-hcm-2507810.html
4. Nhịp Cầu Đầu Tư: https://nhipcaudautu.vn/su-kien-doanh-nghiep/an-khai-hung-khoi-cong-iki-village-he-sinh-thai-an-tru-thinh-vuong-3364886/
5. Thị Trường Tài Chính: https://thitruongtaichinhtiente.vn/an-khai-hung-khoi-cong-iki-village-tai-mat-tien-vanh-dai-3-82235.html
6. Thương Gia Online: https://thuonggiaonline.vn/an-khai-hung-khoi-cong-du-an-iki-village-tai-khu-dong-tp-ho-chi-minh-post569603.html
7. Báo Văn Hóa: https://baovanhoa.vn/kinh-te/vanh-dai-3-mo-truc-ket-noi-iki-village-dinh-hinh-an-tru-thinh-vuong-222256.html
8. Doanh Nghiệp Kinh Tế Xanh: https://doanhnghiepkinhtexanh.vn/an-khai-hung-khoi-cong-du-an-iki-village-bo-sung-nguon-cung-can-ho-song-xanh-tai-khu-dong-tphcm-a47167.html
9. Vietnam Investment Review (EN): https://vir.com.vn/an-khai-hung-launches-iki-village-residential-project-in-ho-chi-minh-city-150942.html
10. CafeLand: https://cafeland.vn/du-an/iki-village-du-an-can-ho-tai-tphcm-5359.html
11. Website chính thức An Khải Hưng: https://ankhaihung.vn/du-an/iki-vn/
"""

BDS_TEXT = f"""# Thị trường bất động sản chung cư TP.HCM - Cập nhật {TODAY}

## Tình hình chung Quý II/2026

Thị trường BĐS TP.HCM bước vào quý II/2026 trong trạng thái "chuyển phase":
- Không còn suy giảm nhưng chưa bùng nổ
- Dòng tiền "kén" dự án - chỉ chảy vào dự án pháp lý sạch, hạ tầng tốt
- Người mua có tâm lý "phòng thủ", chờ đợi thêm

## Giá cả & Nguồn cung

**Giá sơ cấp (chủ đầu tư):**
- Trung bình toàn TP.HCM: ~100 triệu đồng/m²
- Khu trung tâm: 120-150 triệu đồng/m²
- Khu Đông Bắc TP.HCM từ Q2/2026: >60 triệu đồng/m²
- Hơn 43% nguồn cung mới có giá trên 120 triệu đồng/m²
- Giá tăng ~3% sau mỗi quý

**Nguồn cung Quý I/2026:**
- Căn hộ sơ cấp: khoảng 1.900 căn
- Tỷ lệ hấp thụ: ~40% (giảm so với trước)

**Quý II/2026:**
- Dự báo bùng nổ nguồn cung khu Đông Bắc
- Nhà phố/biệt thự: 2.000-2.500 sản phẩm, tập trung ở Cần Giờ, Cần Giuộc, Đức Hòa, Bến Lức, Nhơn Trạch

## Nguyên nhân giá tăng

1. Giá đất đầu vào tăng mạnh
2. Vật liệu xây dựng tăng từ Q2/2026 (các dự án đẩy mạnh thi công)
3. Chi phí nhân công, lãi vay, pháp lý kéo dài
4. Lãi suất vẫn cao, chính sách tín dụng chưa nới lỏng

## Tín hiệu tích cực

- Đầu 2026: TP.HCM chiếm 50% nhu cầu tìm kiếm BĐS cả nước
- Chính phủ tháo gỡ điểm nghẽn pháp lý, các Luật mới có hiệu lực
- Hạ tầng giao thông liên tục hoàn thiện (Vành đai 3, metro...)
- Sau sáp nhập địa giới, khu Đông Bắc TP.HCM có lợi thế mới

## Kịch bản được dự báo nhiều nhất (Trung tính)

- Tăng trưởng có kiểm soát
- Nguồn cung tăng 30-40%
- Giá bán nhích nhẹ 2-5%
- Thanh khoản duy trì mức trung bình

## Thách thức

- Lãi suất neo cao
- Tín dụng chưa nới lỏng
- Người mua thực chưa đủ khả năng tài chính
- Phân hóa sâu giữa dự án tốt và kém

## Nguồn tham khảo (cập nhật {TODAY})

1. Doanh Nghiệp Hội Nhập (Q2/2026): https://doanhnghiephoinhap.vn/bat-dong-san-tphcm-quy-ii2026-thi-truong-nin-tho-cho-luc-cau-gia-van-chua-ha-nhiet-132477.html
2. Nhịp Sống Nhà Đất - Đông Bắc Q2/2026: https://nhipsongnhadat.vn/mxh/bung-no-nguon-cung-can-ho-dong-bac-tp-hcm-tu-quy-ii-2026-gia-tren-60-trieu-m2.html
3. Tiền Phong - Giá tăng vọt 2026: https://tienphong.vn/ly-do-gia-can-ho-chung-cu-o-tphcm-tang-vot-nam-2026-post1813376.tpo
4. Nhân Dân - Nguồn cung Q1/2026: https://nhandan.vn/quy-i2026-nguon-cung-can-ho-tang-manh-tai-ha-noi-va-thanh-pho-ho-chi-minh-post954008.html
5. Nhân Dân - 50% nhu cầu cả nước: https://nhandan.vn/dau-2026-nhu-cau-tim-kiem-bat-dong-san-thanh-pho-ho-chi-minh-chiem-50-ca-nuoc-post945905.html
6. CafeF - Q1/2026 chu kỳ sàng lọc: https://cafef.vn/thi-truong-bat-dong-san-quy-i-2026-phuc-hoi-nguon-cung-buoc-vao-chu-ky-sang-loc-188260421080524436.chn
7. Báo Xây Dựng - Q2/2026 phân hóa sâu: https://batdongsan.baoxaydung.vn/bat-dong-san-quy-ii-2026-nhieu-trang-thai-phan-hoa-sau-dong-tien-ken-du-an-192260504170334646.htm
8. VOV - Kịch bản Q2/2026: https://vov.vn/kinh-te/thi-truong-bat-dong-san-kich-ban-nao-cho-quy-tiep-theo-cua-nam-2026-post1281924.vov
9. Báo Văn Hóa - Chung cư 2026 "nóng": https://baovanhoa.vn/kinh-te/thi-truong-bat-dong-san-2026-chung-cu-ha-noi-tphcm-tiep-tuc-nong-nho-go-vuong-phap-ly-226494.html
10. Lao Động - Dự báo 2026: https://laodong.vn/bat-dong-san/du-bao-bat-ngo-ve-thi-truong-chung-cu-ha-noi-va-tphcm-nam-2026-1637234.ldo
11. Nhà Đầu Tư - Giá tăng 3%/quý: https://nhadautu.vn/gia-can-ho-tphcm-tang-3-sau-moi-quy-d104210.html
12. Nhân Dân - Dự báo nguồn cung 2026: https://nhandan.vn/nam-2026-du-bao-nguon-cung-moi-tiep-tuc-tang-o-ha-noi-va-thanh-pho-ho-chi-minh-post936081.html
"""


async def main():
    print(f"=== Thêm nguồn tin ngày {TODAY} vào NotebookLM ===\n")

    async with await NotebookLMClient.from_storage() as client:
        # Notebook 1: IKI Village
        print(f">>> Notebook 1: IKI Village & An Khải Hưng ({NOTEBOOK_IKI})")
        title_iki = f"[{TODAY}] IKI Village & An Khải Hưng - Tổng hợp tin tức"
        src1 = await client.sources.add_text(NOTEBOOK_IKI, IKI_TEXT, title=title_iki)
        print(f"    ✓ Đã thêm text source: {src1.id} - '{src1.title}'")

        # Notebook 2: BĐS TP.HCM
        print(f"\n>>> Notebook 2: BĐS TP.HCM ({NOTEBOOK_BDS})")
        title_bds = f"[{TODAY}] Thị trường chung cư TP.HCM - Cập nhật Q2/2026"
        src2 = await client.sources.add_text(NOTEBOOK_BDS, BDS_TEXT, title=title_bds)
        print(f"    ✓ Đã thêm text source: {src2.id} - '{src2.title}'")

        print("\n=== HOÀN THÀNH ===")
        print(f"Notebook 1: https://notebooklm.google.com/notebook/{NOTEBOOK_IKI}")
        print(f"Notebook 2: https://notebooklm.google.com/notebook/{NOTEBOOK_BDS}")


if __name__ == "__main__":
    asyncio.run(main())
