
import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

st.set_page_config(
    page_title="Quản lý điểm sinh viên",
    page_icon="📚",
    layout="wide"
)

st.title("📚 QUẢN LÝ ĐIỂM SINH VIÊN")
st.write("Ứng dụng quản lý điểm và thống kê kết quả học tập.")

data = {
    "Ho_ten": [
        "Đạt", "Tri", "Hằng", "Nhi", "Tiến",
        "My", "Vũ", "Nghĩa", "Nguyên", "Nhân"
    ],
    "Chuyen_can": [8, 9, 7, 10, 8, 6, 9, 7, 8, 10],
    "Giua_ky": [7, 8, 6, 9, 8, 7, 9, 6, 8, 9],
    "Cuoi_ky": [8, 9, 7, 10, 7, 6, 8, 7, 9, 10]
}

df = pd.DataFrame(data)

df["Tong_ket"] = (
    0.2 * df["Chuyen_can"]
    + 0.3 * df["Giua_ky"]
    + 0.5 * df["Cuoi_ky"]
).round(2)

def xep_loai(diem):
    if diem >= 8.5:
        return "Giỏi"
    elif diem >= 7:
        return "Khá"
    elif diem >= 5:
        return "Trung bình"
    else:
        return "Yếu"

df["Xep_loai"] = df["Tong_ket"].apply(xep_loai)

st.subheader("1. Bảng điểm sinh viên")

st.dataframe(
    df.rename(columns={
        "Ho_ten": "Họ tên",
        "Chuyen_can": "Chuyên cần",
        "Giua_ky": "Giữa kỳ",
        "Cuoi_ky": "Cuối kỳ",
        "Tong_ket": "Tổng kết",
        "Xep_loai": "Xếp loại"
    }),
    use_container_width=True
)

diem_tb = df["Tong_ket"].mean()
diem_max = df["Tong_ket"].max()
diem_min = df["Tong_ket"].min()
so_dat = len(df[df["Tong_ket"] >= 5])

st.subheader("2. Thống kê kết quả")

col1, col2, col3, col4 = st.columns(4)

col1.metric("Số sinh viên", len(df))
col2.metric("Điểm trung bình", round(diem_tb, 2))
col3.metric("Điểm cao nhất", diem_max)
col4.metric("Số sinh viên đạt", so_dat)

st.write(
    "Sinh viên có điểm cao nhất:",
    ", ".join(df[df["Tong_ket"] == diem_max]["Ho_ten"])
)

st.write(
    "Sinh viên có điểm thấp nhất:",
    ", ".join(df[df["Tong_ket"] == diem_min]["Ho_ten"])
)

st.subheader("3. Tra cứu điểm sinh viên")

ten_sv = st.selectbox(
    "Chọn sinh viên:",
    df["Ho_ten"]
)

sv = df[df["Ho_ten"] == ten_sv].iloc[0]

st.write("Họ tên:", sv["Ho_ten"])
st.write("Điểm chuyên cần:", sv["Chuyen_can"])
st.write("Điểm giữa kỳ:", sv["Giua_ky"])
st.write("Điểm cuối kỳ:", sv["Cuoi_ky"])
st.write("Điểm tổng kết:", sv["Tong_ket"])
st.write("Xếp loại:", sv["Xep_loai"])

st.subheader("4. Biểu đồ điểm tổng kết")

fig, ax = plt.subplots(figsize=(10, 5))

ax.bar(df["Ho_ten"], df["Tong_ket"])
ax.set_xlabel("Họ tên sinh viên")
ax.set_ylabel("Điểm tổng kết")
ax.set_title("Biểu đồ điểm tổng kết của sinh viên")
ax.set_ylim(0, 10)
ax.grid(axis="y", linestyle="--", alpha=0.5)

st.pyplot(fig)

st.write("---")
st.caption("Người thực hiện: Huỳnh Thành Nhân")
st.caption("MSSV: 052208001613")
