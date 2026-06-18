# Daily Updates for NotebookLM

Thư mục này chứa các bản tóm tắt thông tin được thu thập tự động hàng ngày và script để thêm vào NotebookLM.

## Cấu trúc file

- `YYYY-MM-DD-iki-village-an-khai-hung.txt` - Tóm tắt thông tin IKI Village & An Khai Hung
- `YYYY-MM-DD-bdstphcm.txt` - Tóm tắt thị trường BĐS TPHCM
- `add-sources-YYYY-MM-DD.sh` - Script thêm sources vào notebook

## Notebooks được cập nhật

1. **IKI Village & An Khai Hung**: `fedff7a0-887a-485c-bb52-7f7174c9c429`
2. **Thị trường BĐS TP.HCM**: `c12f14d9-2ae4-41d5-bdcc-38843b4d0498`

## Hướng dẫn sử dụng

### 1. Xác thực (chỉ cần làm một lần)

**Cách 1: Đăng nhập qua browser (máy local)**
```bash
notebooklm login
```

**Cách 2: Sử dụng biến môi trường (CI/CD, remote)**
```bash
# Lấy storage_state.json từ máy local sau khi đăng nhập:
cat ~/.notebooklm/profiles/default/storage_state.json
# Sau đó đặt biến môi trường trong Claude Code Remote Settings:
export NOTEBOOKLM_AUTH_JSON='<nội dung file storage_state.json>'
```

### 2. Chạy script thêm sources

```bash
bash scripts/daily-updates/add-sources-YYYY-MM-DD.sh
```

## Lưu ý bảo mật

- File `storage_state.json` chứa cookie phiên Google — không commit vào git
- Sử dụng biến môi trường `NOTEBOOKLM_AUTH_JSON` cho tác vụ tự động
- Cookie có thể hết hạn — cần đăng nhập lại nếu gặp lỗi xác thực
