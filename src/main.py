import csv
import os

# Tự xác định thư mục gốc dự án để chạy ở đâu cũng không lỗi đường dẫn
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA_PATH = os.path.join(BASE_DIR, "data", "sinhvien.csv")
REPORT_PATH = os.path.join(BASE_DIR, "result", "baocao.txt")


def diemtb(a, b):
    x = float(a)
    y = float(b)
    if not (0 <= x <= 10 and 0 <= y <= 10):
        raise ValueError("Điểm phải nằm trong khoảng từ 0 đến 10")
    return (x + y) / 2


def xeploai(a):
    c = float(a)
    if c >= 8.0:
        return "Giỏi"
    elif c >= 6.5:
        return "Khá"
    elif c >= 5.0:
        return "Trung bình"
    else:
        return "Yếu"


def docdulieu(duong_dan=DATA_PATH):
    data = []
    try:
        with open(duong_dan, "r", encoding="utf-8", newline="") as file:
            reader = csv.reader(file)
            for i, row in enumerate(reader, start=1):
                row = [cell.strip() for cell in row]
                if len(row) < 4:
                    continue

                try:
                    tb = diemtb(row[2], row[3])
                except ValueError:
                    continue

                loai = xeploai(tb)
                sv = {
                    "ma_sv": row[0],
                    "ho_ten": row[1],
                    "diem_python": float(row[2]),
                    "diem_csdl": float(row[3]),
                    "diem_tb": tb,
                    "xep_loai": loai,
                }
                data.append(sv)
    except FileNotFoundError:
        print(f"Lỗi: Không tìm thấy tệp dữ liệu tại '{duong_dan}'")
    return data


def main():
    danh_sach = docdulieu()
    if not danh_sach:
        print("Không có dữ liệu sinh viên hợp lệ.")
        return

    # Hiển thị thông tin từng sinh viên
    for sv in danh_sach:
        print(
            f"Mã SV: {sv['ma_sv']} | Họ tên: {sv['ho_ten']} | "
            f"Python: {sv['diem_python']} | CSDL: {sv['diem_csdl']} | "
            f"ĐTB: {sv['diem_tb']:.2f} | Xếp loại: {sv['xep_loai']}"
        )

    # Tìm sinh viên có điểm trung bình cao nhất
    max_tb = max(sv["diem_tb"] for sv in danh_sach)
    sv_cao_nhat = [sv for sv in danh_sach if sv["diem_tb"] == max_tb]

    print("\nSinh viên có điểm trung bình cao nhất:")
    for sv in sv_cao_nhat:
        print(f"- {sv['ma_sv']} - {sv['ho_ten']} (ĐTB: {sv['diem_tb']:.2f})")

    os.makedirs(os.path.dirname(REPORT_PATH), exist_ok=True)
    with open(REPORT_PATH, "w", encoding="utf-8") as f:
        f.write(f"Tổng số sinh viên: {len(danh_sach)}\n")
        f.write(f"Điểm trung bình cao nhất: {max_tb:.2f}\n")
        f.write("Sinh viên đạt kết quả cao nhất:\n")
        for sv in sv_cao_nhat:
            f.write(f"- {sv['ma_sv']} - {sv['ho_ten']} ({sv['diem_tb']:.2f} - {sv['xep_loai']})\n")

    print(f"\nĐã lưu báo cáo vào: {REPORT_PATH}")


if __name__ == "__main__":
    main()