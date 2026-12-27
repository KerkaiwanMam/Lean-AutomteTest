# 01 · Tips & Tricks

> เตรียมเครื่อง เตรียม workspace และเรียนรู้วิธีใช้ check ก่อนเริ่มบทแรก

**โมดูล:** 1 · Introduction · **เวลา:** ~30 นาที · **บทก่อนหน้า:** [00 · Welcome](00-welcome.md) · **บทถัดไป:** [02 · Assertions & exit codes](02-assertions.md)

## ภาพรวม

**วัตถุประสงค์:**

- เปิด ShopLab และ (ตั้งแต่บท 07) chromedriver ได้เอง
- สร้าง workspace ที่ check อัตโนมัติหาเจอ
- อ่านผลของ `tools/vhw_check.py` เป็น

**จบบทนี้คุณจะมี:** terminal 3 หน้าต่างพร้อมทำงาน และโฟลเดอร์ `vhw-workspace/` ว่าง ๆ

## 1. ตรวจเครื่อง

```powershell
python --version     # ต้อง 3.11 ขึ้นไป (เฉลยทดสอบบน 3.13)
node --version       # ต้อง 22.13 ขึ้นไป สำหรับ ShopLab
```

> 💡 ทั้งคอร์ส **ห้ามติดตั้ง package เพิ่ม** — ใช้ได้เฉพาะ standard library (`urllib`, `json`, `sqlite3`, `importlib`, `inspect`, `xml.etree`, ...) ถ้าพบตัวเองพิมพ์ `pip install` แปลว่าออกนอกเส้นทางแล้ว

## 2. จัด terminal 3 หน้าต่าง

| Terminal | ใช้ทำอะไร | คำสั่ง (รันที่ root ของ repo) |
|---|---|---|
| **T1 · ShopLab** | ระบบที่เราทดสอบ เปิดค้างไว้ตลอด | `npm --prefix practice-app start` |
| **T2 · chromedriver** | เริ่มใช้ตั้งแต่บท 07 | `chromedriver --port=9515` |
| **T3 · workspace** | เขียนโค้ด รัน test รัน check | `cd vhw-workspace` |

ShopLab พร้อมเมื่อเปิด <http://localhost:3000/api/health> แล้วเห็น `"status":"ok"`

## 3. สร้าง workspace

```powershell
mkdir vhw-workspace
cd vhw-workspace
mkdir hardway, tests
New-Item hardway/__init__.py
```

`hardway/__init__.py` ว่างไว้ก่อนได้ — ไฟล์นี้ทำให้ Python มองโฟลเดอร์ `hardway` เป็น package ที่ `import hardway.xxx` ได้

> 💡 `vhw-workspace/` อยู่ใน `.gitignore` ของ repo เพราะเป็นงานส่วนตัวของผู้เรียน ถ้าอยากเก็บประวัติงาน ให้ `git init` แยกในโฟลเดอร์นี้เอง

## 4. วิธีใช้ check

ทุกขั้นในบทเรียนจบด้วยบรรทัดแบบนี้:

> ✅ **Check:** &lt;ชื่อ check เช่น *first_check.py exits 0 against a healthy ShopLab*&gt;

ชื่อ check ในบทเรียนตรงกับบรรทัดที่ checker พิมพ์ทุกตัวอักษร รันจาก T3 (ในโฟลเดอร์ `vhw-workspace`):

```powershell
python ../tools/vhw_check.py 02      # check ทุกข้อของบท 02
python ../tools/vhw_check.py list    # ดูรายชื่อ check ทุกบท
python ../tools/vhw_check.py all     # ความคืบหน้าทั้งคอร์ส
```

ผลลัพธ์มี 2 แบบ:

```
Lesson 02 — Assertions and exit codes
  [ OK ] ShopLab answers at BASE_URL  (0.1s)
  [WAIT] first_check.py exits 0 against a healthy ShopLab
         first_check.py not found in C:\...\vhw-workspace
```

`[WAIT]` ไม่ใช่ "ผิด" — แปลว่า "ยังไม่ถึง" บรรทัดเยื้องข้างล่างบอกว่า checker เห็นอะไร ทำต่อแล้วรันใหม่ได้เรื่อย ๆ

> ⚠️ checker **รันโค้ดของคุณจริง** ใน subprocess (cwd = `vhw-workspace`) และบางบท (05, 06, 09, 11) จะ **เปิด Bug Mode ของ ShopLab ชั่วคราว แล้ว reset ShopLab (ข้อมูล seed + config) คืน** อย่ารัน check พร้อมกับ test ชุดอื่นที่ใช้ ShopLab ตัวเดียวกัน

ตัวแปรสภาพแวดล้อมที่ checker ส่งให้โค้ดของคุณ:

| ตัวแปร | ค่าเริ่มต้น | ใช้ในบท |
|---|---|---|
| `BASE_URL` | `http://localhost:3000` | 02 ขึ้นไป |
| `SHOPLAB_DB` | `practice-app/data/shoplab.db` (path เต็ม) | 06 |
| `DRIVER_URL` | `http://localhost:9515` | 07 ขึ้นไป |

โค้ดของคุณควรอ่านค่าจาก `os.environ.get("BASE_URL", "http://localhost:3000")` เสมอ — ห้าม hard-code URL ไว้ที่เดียวโดยไม่มีทางเปลี่ยน (บท 02 จะเห็นว่าทำไม)

## 5. chromedriver (ทำตอนนี้ หรือรอถึงบท 07 ก็ได้)

chromedriver ต้องเป็น **major version เดียวกับ Chrome** ในเครื่อง ไม่อย่างนั้นสร้าง session ไม่ได้ วิธีที่ง่ายที่สุดในเครื่องที่มี Selenium อยู่แล้ว (เครื่องคอร์สนี้มี เพราะใช้ใน Robot Workbook 3.5) คือให้ Selenium Manager หาไฟล์ที่ตรงรุ่นมาให้:

```powershell
python -c "import selenium, os; print(os.path.join(os.path.dirname(selenium.__file__), 'webdriver', 'common', 'windows', 'selenium-manager.exe'))"
# รันไฟล์ที่ได้ด้วย:  <path>\selenium-manager.exe --browser chrome
# บรรทัด "Driver path: ...chromedriver.exe" คือไฟล์ที่ต้องใช้
```

ถ้าไม่มี Selenium ให้ดาวน์โหลด chromedriver รุ่นที่ตรงกับ Chrome จากหน้า Chrome for Testing (REF-155) เอง

> 💡 Selenium Manager ไม่ได้เป็นส่วนหนึ่งของเฟรมเวิร์กที่เราสร้าง — เราใช้มันแค่ **หาไฟล์** chromedriver เท่านั้น (REF-154) การคุยกับ chromedriver ทั้งหมดเราจะเขียนเองในบท 07

<details>
<summary>💡 Hint: สร้าง session ไม่ได้ ขึ้น "session not created: This version of ChromeDriver only supports Chrome version …"</summary>

chromedriver กับ Chrome คนละ major version (เช่น driver 158 กับ Chrome 159) Chrome อัปเดตตัวเองบ่อย ให้รัน Selenium Manager ใหม่เพื่อเอา driver รุ่นล่าสุด แล้วเปิด T2 ใหม่ด้วยไฟล์นั้น
</details>

## 6. ข้อแนะนำในการเรียน

- **อ่าน error ให้จบก่อนแก้** บรรทัดสุดท้ายของ traceback มักบอกทุกอย่าง
- **รัน check บ่อย ๆ** ไม่ต้องรอทำครบทั้งบท
- **ทดลองนอกบทเรียน** เช่น เปลี่ยน assertion ให้ผิดโดยตั้งใจ แล้วดูว่าเฟรมเวิร์กของคุณรายงานอย่างไร
- **อย่าเปิดเฉลยก่อนติดจริง** เฉลยอยู่ที่ `tests/very-hard-way/solution/` — ถ้าเปิด ให้ปิดแล้วเขียนเองจากความเข้าใจ

## สรุป

- T1 ShopLab, T2 chromedriver (บท 07+), T3 workspace
- `python ../tools/vhw_check.py <บท>` — `[WAIT]` คือยังไม่เสร็จ ไม่ใช่ล้มเหลว
- โค้ดอ่าน `BASE_URL`, `SHOPLAB_DB`, `DRIVER_URL` จาก environment
- ใช้ standard library เท่านั้น

## อ้างอิง

- REF-154 — Selenium Manager (ดาวน์โหลด driver ที่ตรงกับ browser)
- REF-155 — Chrome for Testing (แหล่งดาวน์โหลด chromedriver)

---

[← 00 · Welcome](00-welcome.md) · [02 · Assertions & exit codes →](02-assertions.md)
