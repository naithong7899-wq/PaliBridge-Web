import streamlit as st
import google.generativeai as genai
import os

# 1. ตั้งค่าหน้าเว็บ
st.set_page_config(page_title="PaliBridge", page_icon="📚")
st.title("PaliBridge: แปลและวิเคราะห์บาลี")
st.write("ระบบ AI ช่วยแปลภาษาบาลี พัฒนาด้วย Google Gemini")

# 2. รับ API Key จากระบบ (Secrets)
api_key = os.environ.get("GEMINI_API_KEY")

if not api_key:
    st.error("ไม่พบ API Key! กรุณาตั้งค่าใน Streamlit Secrets")
    st.stop()

# 3. ตั้งค่า AI
genai.configure(api_key=api_key)

# ตั้งค่า Model (เลือกตัวที่เร็วและถูก)
model = genai.GenerativeModel('gemini-1.5-flash')

# 4. หน้าจอใช้งาน
user_input = st.text_area("ใส่ประโยคภาษาบาลี หรือคำถามของคุณที่นี่:", height=150)

if st.button("ประมวลผล (Run)"):
    if user_input:
        with st.spinner('กำลังวิเคราะห์ข้อมูล...'):
            try:
                # ส่งข้อความให้ AI (คุณแก้คำสั่ง Prompt ตรงนี้ได้ในอนาคต)
                prompt = f"ช่วยวิเคราะห์และแปลภาษาบาลีต่อไปนี้: {user_input}"
                response = model.generate_content(prompt)
                
                st.success("เรียบร้อย!")
                st.markdown(response.text)
            except Exception as e:
                st.error(f"เกิดข้อผิดพลาด: {e}")
    else:
        st.warning("กรุณาใส่ข้อความก่อนครับ")