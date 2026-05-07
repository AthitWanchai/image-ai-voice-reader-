# Image & Text to AI Speech Reader

โปรเจกต์สำหรับอ่านข้อความจากรูปภาพ หรือจากข้อความ/HTML โดยตรง ให้กลายเป็นเสียงพูดที่เป็นธรรมชาติโดยใช้ AI คุณภาพสูง

โปรเจกต์นี้ประกอบด้วย 2 ส่วนหลัก:
1. **Web Application (Next.js)**: สำหรับอัปโหลดรูปภาพเพื่อดึงข้อความ (OCR) และอ่านออกเสียงเบื้องต้นบนเบราว์เซอร์
2. **AI Reader (Python)**: สำหรับการอ่านออกเสียงคุณภาพสูง (Neural Voice) ที่นุ่มนวลเหมือนคนจริง พร้อมระบบควบคุมความเร็วแบบ Interactive

---

## 1. Web Application (Next.js + Tesseract.js)

แอปพลิเคชันเว็บที่ช่วยให้คุณแปลงรูปภาพที่มีข้อความ (รองรับไทย-อังกฤษ) ให้กลายเป็นข้อความที่แก้ไขได้และฟังเสียงได้ทันที

### ฟีเจอร์:
- **Image OCR**: ลากรูปภาพมาวางเพื่อดึงข้อความอัตโนมัติ
- **HTML Sanitization**: รองรับการวางโค้ด HTML โดยระบบจะกรองแท็กออกให้เหลือแต่เนื้อหา
- **Basic TTS**: อ่านออกเสียงโดยใช้ Web Speech API บนเบราว์เซอร์
- **Minimal UI**: ใช้งานง่าย สะอาดตาด้วย Tailwind CSS

### วิธีการใช้งาน:
1. ติดตั้ง Dependencies:
   ```bash
   npm install
   ```
2. รัน Developer Server:
   ```bash
   npm run dev
   ```
3. เข้าใช้งานผ่านเบราว์เซอร์ที่ [http://localhost:3000](http://localhost:3000)

---

## 2. AI Reader (Python + Edge-TTS)

สคริปต์ Python สำหรับการฟังนิยายหรือเนื้อหาขนาดยาวด้วยเสียง AI "คุณเปรมวดี" ที่มีความเป็นธรรมชาติสูงที่สุดในปัจจุบัน

### ฟีเจอร์:
- **High-Quality AI Voice**: ใช้ `th-TH-PremwadeeNeural` จาก Microsoft Edge
- **Interactive Controls**:
  - `P`: พักการเล่น (Pause) / เล่นต่อ (Resume)
  - `U`: เพิ่มความเร็ว (Speed Up)
  - `D`: ลดความเร็ว (Slow Down)
  - `S`: หยุดการเล่น (Stop)
- **HTML Support**: ล้างแท็ก HTML อัตโนมัติก่อนอ่าน

### วิธีการติดตั้ง:
คุณต้องมี Python ติดตั้งในเครื่อง และติดตั้ง Library ดังนี้:
```bash
pip install edge-tts pygame
```

### วิธีการใช้งาน:
- **อ่านจากไฟล์**:
  ```bash
  python ai_reader.py story.txt
  ```
- **อ่านจากการวางข้อความ (Clipboard)**:
  ```bash
  python ai_reader.py
  # จากนั้นวางเนื้อหาแล้วกด Enter 2 ครั้ง
  ```

---

## โครงสร้างโปรเจกต์
- `ai_reader.py`: สคริปต์หลักของระบบเสียง AI
- `src/app/page.tsx`: โค้ดหลักของหน้าเว็บ
- `story.txt`: ไฟล์ตัวอย่างเนื้อหาที่ต้องการให้อ่าน
- `tailwind.config.ts`: การตั้งค่า Styles ของเว็บ

---

## ผู้พัฒนา
สร้างโดย Gemini CLI 🤖
