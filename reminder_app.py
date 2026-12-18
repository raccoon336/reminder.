import streamlit as st
from datetime import time

# ตั้งค่าหน้าเว็บ
st.set_page_config(
    page_title="ผู้ช่วยเตือนกิจวัตรประจำวัน",
    page_icon="⏰"
)

# แสดงหัวข้อหลักของแอปพลิเคชัน
st.title("⏰ ผู้ช่วยเตือนกิจวัตรประจำวัน")
st.write("ระบบบันทึกและแจ้งเตือนกิจกรรมประจำวันของคุณ")

st.divider()

# ฟอร์มตั้งค่าการแจ้งเตือนกิจวัตร
st.subheader("ตั้งค่าการแจ้งเตือน")

# 1. เลือกตั้งชื่อสิ่งที่จะทำ
todo_name = st.text_input("1. ชื่อสิ่งที่จะทำ", placeholder="เช่น ออกกำลังกาย, อ่านหนังสือ")

# 2. กำหนดเวลาที่จะเริ่มทำ ตอนกี่โมง
start_time = st.time_input("2. เวลาที่จะเริ่มทำ", time(9, 0))

# 3. กำหนดว่าจะใช้เวลากี่ วินาที นาที ชั่วโมง
st.write("3. กำหนดเวลาที่ใช้")
col_duration_val, col_duration_unit = st.columns(2)
with col_duration_val:
    duration_value = st.number_input("จำนวนเวลาที่ใช้", min_value=1, value=30, step=1)
with col_duration_unit:
    duration_unit = st.selectbox("หน่วยเวลาที่ใช้", ["วินาที", "นาที", "ชั่วโมง"])

# 4. เขียนระบุรายละเอียดของสิ่งที่จะทำในช่วงนั้น (ตัวเลือกตั้งหรือไม่ตั้งก็ได้)
todo_details = st.text_area("4. รายละเอียดของสิ่งที่จะทำ (ระบุหรือไม่ก็ได้)", placeholder="รายละเอียดเพิ่มเติม...")

# 5. ระบุความถี่ของการแจ้งเตือนกี่ครั้ง เช่น ทุกๆ 5 วิ 5 นาที 5 ชั่วโมง
st.write("5. ความถี่ของการแจ้งเตือน")
col_freq_val, col_freq_unit = st.columns(2)
with col_freq_val:
    freq_value = st.number_input("แจ้งเตือนทุกๆ", min_value=1, value=5, step=1)
with col_freq_unit:
    freq_unit = st.selectbox("หน่วยความถี่", ["วินาที", "นาที", "ชั่วโมง"])

# 6. ระบุว่าจะทำซ้ำกี่วัน 1 วัน 1 สัปดาห์ 1 ปี หรือตลอดไป
repeat_option = st.selectbox(
    "6. การทำซ้ำของกิจกรรม",
    ["1 วัน", "1 สัปดาห์", "1 ปี", "ตลอดไป"]
)

st.divider()

# ปุ่มบันทึกและยืนยันการตั้งค่า
if st.button("บันทึกการแจ้งเตือน"):
    if not todo_name.strip():
        st.error("กรุณากรอกชื่อสิ่งที่จะทำ")
    else: 
        st.success("บันทึกการตั้งค่าตัวช่วยเตือนความจำสำเร็จ!")
        
        # แสดงสรุปข้อมูลการแจ้งเตือน
        st.subheader("📋 สรุปการตั้งค่าการแจ้งเตือน")
        st.write(f"**ชื่อกิจกรรม:** {todo_name}")
        st.write(f"**เวลาเริ่มทำ:** {start_time.strftime('%H:%M น.')}")
        st.write(f"**ระยะเวลาที่ใช้:** {duration_value} {duration_unit}")
        
        if todo_details.strip():
            st.write(f"**รายละเอียดเพิ่มเติม:** {todo_details}")
        else:
            st.write("**รายละเอียดเพิ่มเติม:** ไม่ระบุ")
            
        st.write(f"**ความถี่การเตือน:** ทุก ๆ {freq_value} {freq_unit}")
        st.write(f"**การทำซ้ำ:** {repeat_option}")

st.caption("ผู้ช่วยเตือนกิจวัตรประจำวัน - Daily Routine Reminder")
