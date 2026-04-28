#!/bin/bash
# Chạy cập nhật hàng ngày cho NotebookLM
# Yêu cầu: đã xác thực với `notebooklm login`

set -e
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
cd "$SCRIPT_DIR/.."

# Kiểm tra auth
if ! notebooklm list &>/dev/null; then
    echo "Chưa xác thực. Chạy: notebooklm login"
    exit 1
fi

python scripts/daily_update.py
