# Quorum-Based Key-Value Store: Voting Rules

## Thông tin sinh viên

- Họ và tên: Nguyễn Trung Hiếu
- MSSV: N23DCCN088

## Mục tiêu

Kiểm tra các bất đẳng thức quorum của Gifford: `NR + NW > N` bảo đảm giao nhau giữa quorum đọc/ghi và `NW > N/2` bảo đảm hai quorum ghi giao nhau. Chương trình cũng báo khả năng đọc/ghi khi replica gặp sự cố.

## Công nghệ

- Python 3.10 trở lên
- Thư viện chuẩn Python

## Cài đặt

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

## Chạy

```powershell
python quorum.py
```

## Kiểm thử

```powershell
python -m pytest -q
```
