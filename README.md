# To-Do List (PySide6)

Ứng dụng desktop To‑Do đơn giản viết bằng Python và PySide6.

## Yêu cầu
- Python 3.8+
- PySide6

## Cài đặt (Windows / PowerShell)
```powershell
python -m venv env
.\env\Scripts\Activate.ps1
pip install -r requirements.txt
```

## Chạy
```powershell
python main.py
```

## Xây dựng (PyInstaller)
Sử dụng `Makefile` hoặc chạy thủ công:
```powershell
pip install pyinstaller
pyinstaller --onefile --windowed main.spec
```

## Tính năng
- Thêm / sửa / xoá công việc
- Đánh dấu hoàn thành
- Xuất danh sách ra file JSON (UTF-8)

## Ghi chú
File xuất sẽ được lưu theo `tasks_YYYYMMDD_HHMMSS.json`.

## License
MIT
