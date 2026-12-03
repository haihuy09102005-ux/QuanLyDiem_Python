# QuanLyDiem_Python

Ứng dụng dòng lệnh viết bằng Python 3 giúp đọc danh sách sinh viên từ tệp CSV, tính điểm trung bình, xếp loại học lực, tìm sinh viên có điểm cao nhất và xuất báo cáo thống kê.

## Yêu cầu môi trường
- Hệ điều hành: Ubuntu/Linux (hoặc WSL2)
- Python 3.x

## Tác giả
- Họ tên: Nguyễn Ngọc Hải
- Mã sinh viên: 2400660
- Lớp: CNTT k48

# QuanLyDiem_Python

Ứng dụng dòng lệnh viết bằng Python 3 giúp đọc dữ liệu sinh viên từ tệp CSV, tính điểm trung bình hai môn Python và Cơ sở dữ liệu, xếp loại học lực, tìm sinh viên đạt điểm trung bình cao nhất và xuất báo cáo thống kê.

## Yêu cầu môi trường
- Hệ điều hành: Linux / Ubuntu (máy thật, máy ảo hoặc WSL2)
- Ngôn ngữ: Python 3

## Cấu trúc thư mục dự án

QuanLyDiem_Python/
├── data/
│   └── sinhvien.csv      # Dữ liệu sinh viên và điểm
├── src/
│   └── main.py           # Mã nguồn chương trình chính
├── tests/
│   └── test_main.py      # Kiểm thử đơn vị (unittest)
├── result/
│   └── baocao.txt        # Báo cáo thống kê kết quả
├── README.md             # Mô tả và hướng dẫn sử dụng
├── LICENSE               # Giấy phép mã nguồn mở (MIT)
└── .gitignore            # Các tệp Git bỏ qua
```

## Hướng dẫn chạy chương trình và kiểm thử
Chạy từ thư mục gốc `QuanLyDiem_Python/`:

1. Chạy chương trình chính (tự động xuất báo cáo vào `result/baocao.txt`):bash
python3 src/main.py

2. Chạy kiểm thử đơn vị:

python3 -m unittest discover -s tests

## Định dạng dữ liệu đầu vào và ví dụ kết quả

### Dữ liệu đầu vào (`data/sinhvien.csv`)
Dòng tiêu đề gồm 4 cột: `ma_sv,ho_ten,diem_python,diem_cSDL` (điểm từ 0 đến 10).csv

ma_sv,ho_ten,diem_python,diem_cSDL
SV01,Nguyen Van An,8.0,7.5
SV02,Tran Thi Binh,9.0,8.5
```

### Ví dụ kết quả (`result/baocao.txt`)
BÁO CÁO THỐNG KÊ ĐIỂM HỌC TẬP
========================================
Tổng số sinh viên hợp lệ: 5
Điểm trung bình cao nhất: 8.75
Sinh viên đạt kết quả cao nhất:
SV02 | Tran Thi Binh | ĐTB: 8.75 (Giỏi)