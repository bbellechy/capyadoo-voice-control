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

User sentence:
"{text}"

Return JSON only:
{{ "intent": "", "confidence": 0.0 }}
"""
    # Call Typhoon API
    response = call_typhoon(prompt)

    return response