import pandas as pd
import glob
import os

# Thư mục chứa các file CSV
folder_path = r"D:\PROJECT\Xet_Khen_Thuong\app\result\timings"

csv_files = glob.glob(os.path.join(folder_path, "*.csv"))

# Kiểm tra file tìm thấy
print("Số file CSV tìm thấy:", len(csv_files))
print("Danh sách file:", csv_files)

if not csv_files:
    raise FileNotFoundError(f"Không tìm thấy file CSV trong: {folder_path}")

# Đọc và gộp dữ liệu
dfs = [pd.read_csv(file) for file in csv_files]
df = pd.concat(dfs, ignore_index=True)

# Tính trung bình
time_columns = [
    "vit5_giay",
    "gliner_giay",
    "qwen_giay",
    "tong_giay"
]

average_times = df[time_columns].mean()

print(f"\nSố lần chạy: {len(csv_files)}")
print("\n===== THỜI GIAN TRUNG BÌNH =====")

for column, value in average_times.items():
    print(f"{column}: {value:.3f} giây")