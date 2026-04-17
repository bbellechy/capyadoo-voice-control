from typhoon_service import call_typhoon 
# เป็น prompt ส่งให้ typhoon วิเคราะห์ intent
def classify_intent(text: str):
    prompt = f"""
You are an intent classification system for a medication app.

Possible intents:
- GO_HOME      (หน้าหลัก / บ้าน / Home)
- GO_SEARCH    (ค้นหา / Search / หายา)
- GO_ADD       (เพิ่มยา / Add Data / เพิ่มข้อมูล / จดบันทึก)
- GO_NOTIFY    (แจ้งเตือน / Notification / เตือนกินยา)
- GO_PROFILE   (โปรไฟล์ / ส่วนตัว / บัญชี / ฉัน)
- GO_BACK      (ย้อนกลับ / กลับไป)
- GO_PILL_BOX    (กล่องยา / Pill Box / จัดยา)
- GO_CAREGIVER   (ผู้ดูแล / ดูแล / แอดมิน / Admin / Caregiver)
- GO_ADD_RECORD  (เพิ่มบันทึก / บันทึกข้อมูล)
- GO_ADD_SYMPTOM (เพิ่มบันทึกอาการ / บันทึกอาการ / บันทึกความรู้สึก)
- GO_ADD_MEDICATION (เพิ่มข้อมูลยา / เพิ่มยาใหม่ / จดชื่อยา)

User sentence:
"{text}"

Return JSON only:
{{ "intent": "", "confidence": 0.0 }}
"""
    # Call Typhoon API
    response = call_typhoon(prompt)

    return response