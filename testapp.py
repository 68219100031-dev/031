import streamlit as st
from datetime import datetime

# ตั้งค่าหน้าเว็บ
st.set_page_config(
    page_title="ระบบจองคิวล้างรถและเคลือบแก้ว",
    page_icon="🚗"
)

# กำหนดราคาบริการ
services = {
    "ล้างรถ-ดูดฝุ่น (Standard)": 250,
    "ล้างรถ + เคลือบสี (Premium)": 500,
    "เคลือบแก้วเซรามิก (Glass Coating)": 3500
}

# แสดงหัวข้อเว็บไซต์
st.title("🚗 ระบบจองคิวล้างรถและเคลือบแก้ว")
st.write("ยินดีต้อนรับสู่บริการดูแลรถยนต์มืออาชีพ จองคิวล่วงหน้าง่าย ๆ ได้ที่นี่")

st.divider()

# แสดงข้อมูลบริการและราคา
st.subheader("💵 รายการบริการของเรา")
col1, col2, col3 = st.columns(3)
with col1:
    st.info("Standard")
    st.markdown("**ล้างรถ-ดูดฝุ่น**")
    st.write("250 บาท")

with col2:
    st.info("Premium")
    st.markdown("**ล้างรถ + เคลือบสี**")
    st.write("500 บาท")

with col3:
    st.info("Glass Coating")
    st.markdown("**เคลือบแก้วเซรามิก**")
    st.write("3,500 บาท")

st.divider()

# แบบฟอร์มการจอง
st.subheader("📝 แบบฟอร์มการจองคิว")

name = st.text_input("ชื่อ-นามสกุล ผู้จอง")
phone = st.text_input("เบอร์โทรศัพท์ติดต่อ")
car_model = st.text_input("ยี่ห้อ / รุ่นรถยนต์ (เช่น Toyota Yaris, Honda Civic)")

service_selected = st.selectbox(
    "เลือกบริการที่ต้องการ",
    list(services.keys())
)

# เลือกวันและเวลา
booking_date = st.date_input("เลือกวันที่ต้องการเข้ารับบริการ", min_value=datetime.today())
booking_time = st.selectbox(
    "เลือกช่วงเวลาที่สะดวก",
    ["09:00 - 11:00 น.", "11:00 - 13:00 น.", "13:00 - 15:00 น.", "15:00 - 17:00 น."]
)

# คำนวณราคาสุทธิ
price = services[service_selected]

st.write("**บริการที่เลือก:** ", service_selected)
st.subheader(f"ยอดสุทธิที่ต้องชำระ: {price:,} บาท")

st.divider()

# ปุ่มยืนยันการจอง
if st.button("ยืนยันการจองคิวบริการ"):
    if not name.strip():
        st.error("กรุณากรอกชื่อผู้จอง")
    elif not phone.strip():
        st.error("กรุณากรอกเบอร์โทรศัพท์")
    elif not car_model.strip():
        st.error("กรุณากรอกข้อมูลรุ่นรถยนต์")
    else:
        st.success("🎉 จองคิวเรียบร้อยแล้ว!")

        st.subheader("📋 รายละเอียดการจองคิวสำเร็จ")
        st.write(f"**ชื่อผู้จอง:** {name}")
        st.write(f"**เบอร์โทรศัพท์:** {phone}")
        st.write(f"**รุ่นรถยนต์:** {car_model}")
        st.write(f"**บริการที่เลือก:** {service_selected}")
        st.write(f"**วันที่จอง:** {booking_date.strftime('%Y-%m-%d')}")
        st.write(f"**ช่วงเวลา:** {booking_time}")
        st.success(f"ยอดสุทธิที่ต้องชำระหน้าร้าน: {price:,} บาท")

st.caption("ระบบจองคิวล้างรถและเคลือบแก้ว - ให้บริการด้วยใจ")
