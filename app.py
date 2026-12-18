import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

# 1. CAU HINH TRANG WEB
st.set_page_config(page_title="Quan ly diem sinh vien", layout="wide")

# 2. TIEU DE
st.title("QUẢN LÝ ĐIỂM SINH VIÊN")

# 3. TAO DU LIEU
data = {
    "Ho_ten": ["An", "Bình", "Chi", "Dũng", "Hà",
               "Lan", "Minh", "Nam", "Phúc", "Trang"],
    "Chuyen_can": [9, 8, 10, 7, 9, 8, 7, 8, 9, 10],
    "Giua_ky": [8, 7, 9, 8, 8, 9, 8, 7, 9, 8],
    "Cuoi_ky": [9, 8, 9, 8, 8, 7, 9, 7, 8, 9]
}

df = pd.DataFrame(data)
df.index = range(1, len(df) + 1)

# 4. TINH DIEM TONG KET
df["Tong_ket"] = (
    df["Chuyen_can"] * 0.2
    + df["Giua_ky"] * 0.3
    + df["Cuoi_ky"] * 0.5
)

# 5. XEP LOAI SINH VIEN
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

# 6. HIEN THI BANG DIEM
st.subheader("Bảng điểm 10 sinh viên")
st.dataframe(df, use_container_width=True)

# 7. THONG KE
diem_tb = df["Tong_ket"].mean()
cao_nhat = df.loc[df["Tong_ket"].idxmax()]
thap_nhat = df.loc[df["Tong_ket"].idxmin()]
so_sinh_vien_dat = (df["Tong_ket"] >= 5).sum()

col1, col2, col3, col4 = st.columns(4)

col1.metric("Điểm trung bình", f"{diem_tb:.2f}")
col2.metric("Điểm cao nhất", f"{cao_nhat['Tong_ket']:.2f}")
col3.metric("Điểm thấp nhất", f"{thap_nhat['Tong_ket']:.2f}")
col4.metric("Số sinh viên đạt", f"{so_sinh_vien_dat}/10")

st.write("Sinh viên có điểm cao nhất:", cao_nhat["Ho_ten"])
st.write("Sinh viên có điểm thấp nhất:", thap_nhat["Ho_ten"])

# 8. CHON SINH VIEN
st.subheader("Tra cứu thông tin sinh viên")

ten = st.selectbox("Chọn sinh viên:", df["Ho_ten"])
sv = df[df["Ho_ten"] == ten].iloc[0]

st.write("Họ tên:", sv["Ho_ten"])
st.write("Điểm chuyên cần:", sv["Chuyen_can"])
st.write("Điểm giữa kỳ:", sv["Giua_ky"])
st.write("Điểm cuối kỳ:", sv["Cuoi_ky"])
st.write("Điểm tổng kết:", round(sv["Tong_ket"], 2))
st.write("Xếp loại:", sv["Xep_loai"])

# 9. VE BIEU DO
st.subheader("Biểu đồ điểm tổng kết")

fig, ax = plt.subplots(figsize=(10, 5))
ax.barh(df["Ho_ten"], df["Tong_ket"])
ax.set_xlabel("Điểm tổng kết")
ax.set_ylabel("Họ tên sinh viên")
ax.set_title("Điểm tổng kết của 10 sinh viên")
ax.set_xlim(0, 10)
plt.tight_layout()

st.pyplot(fig)
plt.close(fig)

# 10. THONG TIN NGUOI TAO
st.markdown("---")
st.caption("Người tạo: Lê Thị Ngọc Trâm | MSSV: 082308004962")
